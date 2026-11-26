# Entregable 4 · Fine-tuning del Agente de Decisiones — Plan de implementación

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Afinar con QLoRA el modelo del Agente de Decisiones del sistema del D3 (Ministral 3B) contra la falla E1 (estados y cadenas de decisiones), publicar el adapter y el GGUF en Hugging Face y mostrar sobre M01–M10 qué logran los pesos nuevos que el prompting no logró.

**Architecture:** El grafo del D3 no cambia: solo el agente de Decisiones puede usar otro modelo de Ollama (`decisions_model`), otro prompt y quitar su few-shot. Los datos son trayectorias ReAct de 2 pasos (`find_revision_cues` → `finish`) construidas a partir de las 50 reuniones de train (con las etiquetas corregidas) y de ~100 reuniones sintéticas en diálogo natural generadas por Claude Opus 5.5. Se renderizan exactamente con la plantilla de chat de Ollama. El entrenamiento, la exportación a Ollama, la publicación en HF y la evaluación se hacen en un notebook de Colab con una T4, que maneja Claude desde Chrome.

**Tech Stack:** Python 3.11, LangGraph (D3), Ollama, transformers + peft + bitsandbytes (Colab), llama.cpp (fallback de GGUF), huggingface_hub, pytest, LaTeX (latexmk/MiKTeX).

**Spec:** `Deliverable 4/Deliverable_4.pdf` (enunciado) + `deliverable3/README.md` y `deliverable3/docs/spec.md` (sistema base).

## Global Constraints

- Entrega: **2026-11-30 23:59**.
- Modelo base: `mistralai/Ministral-3-3B-Instruct-2512-BF16` (los mismos pesos que `ministral-3:3b-instruct-2512-q4_K_M` de Ollama, antes de cuantizar). El afinado se sirve cuantizado en **q4_K_M**, igual que la base.
- Inferencia de todos los sistemas: `temperature 0`, `seed 42`, `num_ctx 12288`, `num_predict 2400` (`llm.PARAMS`).
- Test **M01–M10** se usa una sola vez, al final, con todo congelado. Validation (VA01–VA10) sirve de dev: loss de evaluación y chequeo previo. **Nunca se entrena con validation ni con test.**
- Los agentes de Tareas y Auditor, las herramientas, las barandas, el Finalizador y el evaluador del D2 no cambian.
- Tabla de resultados: **control** = prompt directo; **4 sistemas** = D2, Agentes D3 (`full`), Agentes + prompt nuevo sin afinar (`prompt_only`) y Agentes + Decisiones afinado (`ft`). `prompt_only` y `ft` usan el mismo prompt `decisions.v3`, así que su diferencia aísla el efecto de los pesos.
- Cada prompt es un archivo versionado en `deliverable3/prompts/` con su entrada en el CHANGELOG.
- Documento: PDF vertical de una página compilado con LaTeX y en inglés. README en español.
- Datos generados por un modelo más grande: se nombra el modelo (Claude Opus 5.5, `claude-opus-5-5`) y **el equipo** revisa a mano una muestra declarada. Claude prepara la muestra y la planilla, pero no la llena.
- Publicar en HF y hacer push a GitHub requiere la confirmación explícita del usuario en el momento de hacerlo.

## Review Focus

1. **La plantilla del entrenamiento no coincide con la de Ollama.** Si el texto entrenado no es idéntico al que arma Ollama, los pesos se adaptan a otro formato. Test: `render_ollama` reproduce la plantilla (system, user y assistant con `</s>` salvo en el último). En Colab, el conteo de tokens propio tiene que coincidir con el `prompt_eval_count` de Ollama (Task 6).
2. **El orden de las claves del JSON objetivo distinto del esquema.** La gramática de llama.cpp genera en el orden del esquema: `thought, action, tool_calls, topic_plan, decisions` y `id, topic, statement, state, condition, supersedes, evidence_id`. Test en Task 4.
3. **Ejemplos que exceden `MAX_LEN`.** Se descartan y se reporta cuántos; nunca se trunca el objetivo. Test en Task 4.
4. **Contaminación con test.** Se exige que los meeting_id sean disjuntos y que ninguna reunión de entrenamiento comparta más del 5 % de sus 8-gramas con una de test. Test en Task 4. Los generadores sintéticos son subagentes nuevos que nunca ven test.
5. **Modo revisión no entrenado.** Cuando el Auditor devuelve ítems, el modelo afinado recibe un formato que no vio. El JSON restringido garantiza la forma; se mide en validation cuántos eventos `invalid_json` o revisiones vacías aparecen (Task 7) y se reporta.

---

### Task 1: Modelo, prompt y few-shot por agente en el grafo

**Files:**
- Modify: `deliverable3/src/minutes_agents/agents/base.py` (`RunConfig`)
- Modify: `deliverable3/src/minutes_agents/agents/decisions.py` (`build`)
- Modify: `deliverable3/src/minutes_agents/graph.py` (`build_graph`, `run_meeting`)
- Modify: `deliverable3/src/minutes_agents/experiment.py` (`CONDITIONS`, `run_experiment`)
- Modify: `deliverable3/scripts/run_experiment.py` (preflight del modelo afinado, `--ft-model`)
- Create: `deliverable3/configs/prompt_only.json`, `deliverable3/configs/ft.json`
- Test: `deliverable3/tests/test_d4_routing.py`

**Interfaces:**
- Produces: `RunConfig.decisions_model: str | None = None`, `RunConfig.decisions_prompt: str = 'decisions.v2'`, `RunConfig.decisions_fewshot: bool = True`.
- Produces: `run_meeting(tr, llm, cfg, trace_path, decisions_llm: LLM | None = None) -> dict`. Solo el nodo de Decisiones (incluida su revisión) usa `decisions_llm`.
- Produces: `run_experiment(..., llm_for_model: Callable[[str], LLM] | None = None)`. Si `cfg.decisions_model` está definido, `decisions_llm = llm_for_model(cfg.decisions_model)`.
- Configs: `prompt_only = {"name":"prompt_only","decisions_prompt":"decisions.v3","decisions_fewshot":false}` y `ft = {"name":"ft","decisions_prompt":"decisions.v3","decisions_fewshot":false,"decisions_model":"ministral-3-decisions-ft"}`.

- [ ] **Step 1:** Escribir `test_d4_routing.py` con `FakeLLM` (`tests/fakes.py`):
  - `test_decisions_uses_its_own_llm`: con `ft`, las llamadas de Decisiones van al fake B y las de Tareas y Auditor al fake A.
  - `test_default_config_unchanged`: `full` hace las mismas llamadas que antes y `decisions_llm=None`.
  - `test_ft_prompt_and_no_fewshot`: el system de Decisiones empieza con el texto de `decisions.v3` y no contiene `EJEMPLO DE REFERENCIA`.
  - `test_conditions_include_d4`: `CONDITIONS` contiene `'prompt_only'` y `'ft'`.
- [ ] **Step 2:** `cd deliverable3 && python -m pytest tests/test_d4_routing.py -q` → FAIL.
- [ ] **Step 3:** Implementar. `decisions.build(cfg)` carga `cfg.decisions_prompt` y pone `fewshot=None` si `not cfg.decisions_fewshot`. El script agrega `--ft-model` (por defecto `ministral-3-decisions-ft`) y hace `preflight` de ese modelo solo si se piden `ft`.
- [ ] **Step 4:** `python -m pytest -q` → los 168 tests previos más los nuevos en PASS.
- [ ] **Step 5:** Commit `feat(d4): per-agent model/prompt routing for the Decisions agent`.

### Task 2: Prompt `decisions.v3` (la mejor versión solo con prompting)

**Files:**
- Create: `deliverable3/prompts/decisions.v3.md`
- Modify: `deliverable3/prompts/CHANGELOG.md`

Cambios respecto de v2, dirigidos a las causas medidas en el D3 (enunciados cortos y pendientes y condicionales perdidos) y sin few-shot:
- `statement` pasa a ser una frase completa de 6 a 20 palabras, con verbo y objeto, tal como se dijo.
- La condición ("si…", "después de…") va siempre en `condition`, sin descartar el ítem.
- Un tema se cierra como `pending` cuando el último turno lo deja abierto ("queda pendiente", "lo vemos después").
- Frontera con tareas: "queda fijada/acordada X" es una decisión, aunque después alguien haga X.
- Frases vagas ("vemos lo otro") no son decisiones.
- Una sola cadena por tema.

- [ ] **Step 1:** Escribir el prompt y la entrada del CHANGELOG (`decisions.v3`, motivo y evidencia del D3).
- [ ] **Step 2:** `python -m pytest tests/test_d4_routing.py -q` → PASS (`test_ft_prompt_and_no_fewshot` lo carga).
- [ ] **Step 3:** Commit `feat(d4): decisions.v3 prompt (prompting-only ceiling)`.

### Task 3: Reuniones sintéticas en diálogo natural

**Files:**
- Create: `deliverable4/data/synthetic/generation_brief.md` (instrucciones exactas que recibe cada generador)
- Create: `deliverable4/data/synthetic/domains.txt` (100 dominios disjuntos de los 10 títulos de test y validation)
- Create: `deliverable4/data/synthetic/raw/SY001_transcript.json … SY100_rubric.json`
- Create: `deliverable4/src/ft_data/validate.py`
- Test: `deliverable4/tests/test_validate.py`

**Interfaces:**
- Formato idéntico al del dataset del curso: transcript `{meeting_id, meeting_date, title, participants, utterances[{id,timestamp,speaker,text}]}` y rúbrica `{meeting_id, evaluation_notes, decisions[...], tasks[...], topic_plan[{topic, evidence_ids}]}`. `topic_plan` es un campo extra solo para entrenamiento.
- Produces: `validate_meeting(tr: dict, rub: dict) -> list[str]` (lista de errores; vacía = válida).

Reglas del brief (convención de test): 30 a 46 turnos; hablantes `Speaker 0X` que se nombran entre sí, con 1 o 2 personas ausentes mencionadas; 4 a 7 decisiones por reunión y al menos la mitad no `final`, mezclando cadenas de 2 o 3 propuestas, rechazos explícitos, pendientes con o sin condición y decisiones condicionales; 1 frase vaga que no es decisión; 1 turno "queda fijado" seguido de una tarea; una `superseded` cita el turno donde se propuso; `final`, `rejected` y `pending` citan el turno que fija el estado; `statement` de 6 a 20 palabras. Cada generador es un subagente nuevo (sin contexto de esta conversación ni de test) que produce 10 reuniones de sus dominios asignados.

- [ ] **Step 1:** Escribir `test_validate.py`: rúbrica válida → `[]`; evidencia inexistente; `supersedes` que apunta a otro tema; cadena sin `final` ni `pending` al final; statement de menos de 6 palabras; superseded que cita el mismo turno que su sucesora. Cada caso → un error con el id.
- [ ] **Step 2:** `cd deliverable4 && python -m pytest tests/test_validate.py -q` → FAIL. Implementar `validate.py` → PASS.
- [ ] **Step 3:** Escribir el brief y los dominios. Lanzar 10 subagentes generadores (10 reuniones cada uno).
- [ ] **Step 4:** `python -m ft_data.validate raw/` → 0 errores. Las reuniones inválidas se regeneran o se descartan, y el número final se reporta.
- [ ] **Step 5:** Commit `data(d4): synthetic natural-dialogue meetings (Claude Opus 5.5)`.

### Task 4: Constructor del dataset de trayectorias y chequeo de separación

**Files:**
- Create: `deliverable4/src/ft_data/fix_train.py` (convención de test sobre las rúbricas de train)
- Create: `deliverable4/data/train_fixes/statement_rewrites.json` (statements de train reescritos en estilo test, generados por Claude Opus 5.5)
- Create: `deliverable4/src/ft_data/build.py`, `deliverable4/src/ft_data/render.py`, `deliverable4/src/ft_data/separation.py`
- Create: `deliverable4/data/build/train.jsonl`, `deliverable4/data/build/eval.jsonl`, `deliverable4/data/build/stats.json`, `deliverable4/data/build/separation.json`
- Test: `deliverable4/tests/test_build.py`, `deliverable4/tests/test_render.py`, `deliverable4/tests/test_separation.py`

**Interfaces:**
- Produces: `fix_rubric(tr, rub, rewrites) -> rub`. Una `superseded` pasa a citar el primer turno que menciona su statement original; se aplican los statements reescritos; se agrega `topic_plan` derivado.
- Produces: `trajectory(tr, rub, system_text) -> list[dict]` con los mensajes `system`, `user` (= `user_message(tr)`), `assistant` (paso 1: `call_tools [find_revision_cues]`, `topic_plan=[]`, `decisions=[]`), `user` (`OBSERVACIONES:` + salida real de `tools.find_revision_cues`) y `assistant` (paso 2: `finish`, `tool_calls=[]`, `topic_plan`, `decisions` gold). El `thought` es una frase determinística armada desde el plan.
- Produces: `render_ollama(messages) -> list[tuple[str, bool]]`. Segmentos de texto y si entran en la loss (solo los `assistant`). Replica la plantilla de `ollama show --modelfile ministral-3:3b`.
- Produces: `separation_report(train_trs, test_trs, n=8) -> dict` con `max_ngram_overlap` y `shared_ids`.

- [ ] **Step 1:** Tests:
  - `test_key_order`: el JSON del paso 2 sigue el orden de `step_schema` (`thought, action, tool_calls, topic_plan, decisions`) y cada decisión sigue `id…evidence_id`.
  - `test_step2_valid_against_schema`: valida con `Draft202012Validator(step_schema(...allow_tools=False))`.
  - `test_render_matches_template`: `[SYSTEM_PROMPT]s[/SYSTEM_PROMPT][INST]u[/INST]a1</s>[INST]o[/INST]a2`. Solo `a1</s>` y `a2</s>` (EOS al final) llevan la loss.
  - `test_fix_superseded_cites_proposal`: con TR01, `taller presencial` → `u03`.
  - `test_overlong_dropped`: un ejemplo de más de `MAX_LEN=6144` tokens se descarta y se cuenta en `stats.json`.
  - `test_separation_flags_copy`: una reunión copiada de test da `overlap > 0.05`.
- [ ] **Step 2:** `python -m pytest tests -q` → FAIL. Implementar → PASS.
- [ ] **Step 3:** Generar `statement_rewrites.json` para las decisiones de las 50 reuniones de train (Claude). Correr `python -m ft_data.build --zip "../GenAI Constrained+Tool use/Fine Tuning.zip" --synthetic data/synthetic/raw --out data/build`. Train = 50 de train + sintéticas; eval = las 10 de validation, sin reescritura de statements, solo para la loss de evaluación.
- [ ] **Step 4:** Verificar `separation.json`: `shared_ids = []` y `max_ngram_overlap ≤ 0.05` frente a test.
- [ ] **Step 5:** Commit `feat(d4): trajectory dataset builder + separation check`.

### Task 5: Muestra para la revisión manual del equipo

**Files:**
- Create: `deliverable4/src/ft_data/review_sample.py`
- Create: `deliverable4/data/review/sample.md`, `deliverable4/data/review/checklist.csv` (columnas `meeting_id, decision_id, statement_ok, state_ok, evidence_ok, notes`)

- [ ] **Step 1:** Elegir con `seed=42` 20 reuniones sintéticas y 10 de train corregidas, y renderizar cada transcripción con sus decisiones gold al lado.
- [ ] **Step 2:** Commit `data(d4): hand-check sample for the team`. Se le avisa al usuario que el equipo debe llenar la planilla; la tasa de acierto va al PDF.

### Task 6: Notebook de entrenamiento en Colab (QLoRA), exportación y publicación

**Files:**
- Create: `deliverable4/train/train_decisions_lora.py`
- Create: `deliverable4/train/export_ollama.sh`, `deliverable4/train/Modelfile.template`
- Create: `deliverable4/notebooks/D4_Colab.ipynb` (celdas: entorno → datos → chequeo de tokens contra Ollama → entrenamiento → curvas → exportación → HF → evaluación)
- Create: `deliverable4/train/config.json` (hiperparámetros)

**Configuración** (en `config.json`; el PDF la reporta tal cual):
- QLoRA nf4 con doble cuantización y cómputo fp16 (la T4 no soporta bf16).
- LoRA r=16, α=32, dropout 0,05, sobre `q,k,v,o,gate,up,down` del modelo de lenguaje (la torre de visión queda congelada).
- lr 2e-4 cosine, warmup 5 %, 3 épocas, batch 1, acumulación 8, `MAX_LEN 6144`, gradient checkpointing, seed 42.
- Loss solo en los turnos `assistant`.
- Se registra la loss de train por paso y la de eval (validation) por época en `runs/train/log_history.json`.

**Exportación:**
1. Fusionar LoRA con la base BF16 y guardar safetensors.
2. `ollama create ministral-3-decisions-ft -q q4_K_M` con un Modelfile que copia TEMPLATE y PARSER de la base y fija `temperature 0`.
3. Fallback si Ollama no importa esa arquitectura: `convert_hf_to_gguf.py` + `llama-quantize Q4_K_M` de llama.cpp.

**Publicación en HF** (repo `<usuario>/ministral-3-3b-actas-decisiones`): el adapter LoRA, el GGUF q4_K_M que produce los resultados, el Modelfile, `config.json`, `log_history.json` y una model card con datos, separación y resultados.

- [ ] **Step 1:** Prueba local del script con `--dry-run` (tokeniza y arma batches, sin GPU) → imprime el número de ejemplos y de tokens.
- [ ] **Step 2:** Push de la rama (con confirmación del usuario) y apertura del notebook en Colab desde Chrome con GPU T4.
- [ ] **Step 3:** Celda de chequeo: para 3 ejemplos de eval, los tokens del prompt según el tokenizador propio deben coincidir (±2) con el `prompt_eval_count` de Ollama base. Si no coinciden, se corrige `render_ollama` antes de entrenar.
- [ ] **Step 4:** Entrenar y guardar el adapter, `log_history.json`, el tiempo total y la GPU.
- [ ] **Step 5:** Exportar y crear el modelo en Ollama. Smoke: un paso de Decisiones sobre VA01 devuelve JSON válido.
- [ ] **Step 6:** Subir a HF (con confirmación del usuario y su token como secreto `HF_TOKEN` en Colab). Verificar que el link abra sin sesión.
- [ ] **Step 7:** Commit `feat(d4): QLoRA training notebook, export and HF publish`, junto con los logs descargados.

### Task 7: Chequeo en validation (antes de tocar test)

- [ ] **Step 1:** En Colab, `run_experiment.py --split validation --conditions prompt_only,ft`. Resultado en `deliverable4/runs/validation/`.
- [ ] **Step 2:** Reportar el F1 de decisiones, el F1 estricto, los `invalid_json` y las revisiones vacías de `ft`. No se itera sobre test. Si `ft` rompe el formato en validation, se corrige el renderizado o los datos y se re-entrena; esto queda declarado.

### Task 8: Evaluación final en test (una sola vez)

- [ ] **Step 1:** En Colab, misma sesión y misma versión de Ollama: `--split test --conditions baseline,d2,full,prompt_only,ft` → `deliverable4/runs/test/{results,traces}`. Anotar el commit y los digests de ambos modelos.
- [ ] **Step 2:** Commit `results(d4): test run M01–M10, 4 systems + control`.

### Task 9: Caso de falla, figuras, documento de una página, README y video

**Files:**
- Create: `deliverable4/scripts/make_figures.py` (curvas de loss, barras por métrica para los 5 sistemas, grafo con el agente afinado marcado)
- Create: `deliverable4/paper/D4.tex`, `deliverable4/scripts/build_paper.py` (falla si hay más de 1 página)
- Create: `deliverable4/README.md`, `deliverable4/docs/video_script.md`
- Copy: la traza del caso de falla a `deliverable4/runs/test/traces/ft/<Mxx>.jsonl` (ya queda ahí al correr)

- [ ] **Step 1:** Caso de falla, con el criterio fijado antes de mirar: la reunión con peor F1 estricto de `ft`. Explicarlo desde la traza.
- [ ] **Step 2:** Generar las figuras y compilar `D4.tex` (grafo, datos, configuración con curvas de loss, tabla de los 5 y caso de falla) → `python scripts/build_paper.py` → 1 página.
- [ ] **Step 3:** Escribir el README de reproducción (Colab DEMO = M09 con base y con afinado sobre el mismo input; FULL = la tabla) y el guion del video (≤ 3 min: M09, `full` frente a `ft`, mensajes entre agentes visibles).
- [ ] **Step 4:** Commit `docs(d4): paper, README, video script` y push (con confirmación).
