# Entregable 4 · Fine-tuning del Agente de Decisiones (QLoRA)

Afinamos con QLoRA el modelo del **Agente de Decisiones** del sistema del Entregable 3 (Ministral 3 3B Instruct 2512). Tasks y Auditor siguen con el modelo base. El objetivo es la falla diagnosticada desde el D1: perder las cadenas de revisión (decisiones `superseded` y `rejected`).

| Recurso | Enlace |
|---|---|
| Documento técnico (PDF, una página) | [`Deliverable_4.pdf`](../Deliverable_4.pdf) · fuente LaTeX en [`paper/D4.tex`](./paper/D4.tex) |
| Video (≤ 3 min) | <https://youtu.be/XqQdi6iUQaA> |
| Adapter publicado (Hugging Face) | <https://huggingface.co/Educoy/ministral-3-3b-actas-decisiones> |
| Notebook de Colab (entrenamiento, exportación y evaluación) | [`notebooks/D4_Colab.ipynb`](./notebooks/D4_Colab.ipynb) |
| Script de entrenamiento | [`train/train_decisions_lora.py`](./train/train_decisions_lora.py) · configuración en [`train/config.json`](./train/config.json) |
| Datos de entrenamiento y script que los reconstruye | [`data/`](./data/) · [`src/ft_data/`](./src/ft_data/) |
| Revisión manual de una muestra | [`data/review/`](./data/review/) (31 decisiones de 5 reuniones de entrenamiento) |
| Prompts versionados (un archivo por agente y versión) | [`../deliverable3/prompts/`](../deliverable3/prompts/) · Decisions usa `decisions.v3.md` |
| Resultados (50 corridas de test) | [`runs/results/test/summary.json`](./runs/results/test/summary.json) |
| Trazas de cada reunión y condición | [`runs/traces/test/`](./runs/traces/test/) |
| Caso de falla | [`runs/traces/test/ft/M09.jsonl`](./runs/traces/test/ft/M09.jsonl) |
| Corrida del video (M01, base y afinado) | Corrida en vivo en Colab (T4) el 30-nov-2026 con el GGUF reconstruido (sha256 idéntico al evaluado): decision F1 0,667 (base) y 0,933 (QLoRA), iguales a [`runs/results/test/summary.json`](./runs/results/test/summary.json) |
| Visor de trazas usado en el video | [`scripts/show_trace.py`](./scripts/show_trace.py) |

## Resultados (test M01–M10, mismo evaluador)

| Sistema | Pesos de Decisions | Decision F1 | Estricto | Task F1 | Superseded correctas |
|---|---|---|---|---|---|
| Prompt directo (control) | base | 0.565 | 0.478 | 0.766 | 0/11 |
| D2 · JSON restringido + herramientas | base | 0.630 | 0.611 | 0.766 | 3/11 |
| D3 · Sistema de agentes (prompt v2) | base | 0.532 | 0.440 | 0.779 | 3/11 |
| D4 · Sistema de agentes (prompt v3) | base | 0.617 | 0.542 | 0.793 | 4/11 |
| **D4 · Sistema de agentes (prompt v3)** | **QLoRA** | **0.729** | 0.559 | 0.768 | **9/11** |

Las dos filas D4 comparten prompt, grafo, Tasks, Auditor y decodificación (temperatura 0, semilla 42): solo cambian los pesos de Decisions.

## Reproducir lo que muestra el video

1. Abre [`notebooks/D4_Colab.ipynb`](./notebooks/D4_Colab.ipynb) en Colab con GPU T4. En la celda 1, cambia `PERSIST_DIR` a `'/content/d4_runs'` (sin Drive).
2. Ejecuta las celdas 1, 2 y 3 (Ollama, modelo base y código).
3. Descarga el adapter publicado en la carpeta que espera el notebook:
   ```python
   from huggingface_hub import snapshot_download
   import shutil
   p = snapshot_download('Educoy/ministral-3-3b-actas-decisiones')
   shutil.copytree(f'{p}/adapter', '/content/d4_runs/train/adapter', dirs_exist_ok=True)
   for f in ('log_history.json', 'train_meta.json'):
       shutil.copy(f'{p}/evidence/{f}', '/content/d4_runs/train/')
   ```
4. Ejecuta la celda 5 (detecta el adapter y no reentrena). Antes de la celda 7, si Colab trae `torchao` antiguo, quítalo con `!pip uninstall -y torchao` (PEFT 0.21 rechaza `torchao` < 0.16). Luego ejecuta la celda 7: fusiona, cuantiza a Q4_K_M el modelo de lenguaje, copia los metadatos y la torre de visión del GGUF base de Ollama sin cambios, y crea `ministral-3-decisions-ft`. El GGUF resultante tiene sha256 `da5033efa36664714376c87b24c55d8c0eec29b25665b87ae105681d6483f1f6` y digest de Ollama `bff8e971ba8f`: son los mismos pesos que produjeron los resultados (`runs/export/export_meta.json`). Lo verificamos reconstruyéndolo así en Colab el 30-nov-2026.
5. Corre la misma reunión (M01) con el agente base y con el afinado:
   ```bash
   cd ../deliverable3 && python -u scripts/run_experiment.py --data "../GenAI Constrained+Tool use/Fine Tuning.zip" \
     --split test --demo --conditions prompt_only,ft --out /content/d4_video/results --traces /content/d4_video/traces --cache /content/d4_video/cache
   ```
6. Muestra los mensajes entre agentes y compara las actas:
   ```bash
   python scripts/show_trace.py trace prompt_only   # agente base
   python scripts/show_trace.py trace ft            # agente afinado
   python scripts/show_trace.py compare             # actas finales y F1 de la reunión
   ```

Con temperatura 0 y semilla 42, la corrida reproduce las trazas evaluadas en `runs/traces/test/`.
