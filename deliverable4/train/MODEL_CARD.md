---
license: apache-2.0
base_model: mistralai/Ministral-3-3B-Instruct-2512-BF16
language: [es]
tags: [lora, qlora, gguf, meeting-minutes, agents]
---

# Ministral 3B · Agente de Decisiones afinado (actas de reunión)

Este modelo es un adapter **QLoRA** sobre `mistralai/Ministral-3-3B-Instruct-2512-BF16` para el **Agente de Decisiones** de un sistema de tres agentes (LangGraph) que redacta actas verificables de reuniones en español. Es el Entregable 4 de *Inteligencia Artificial Generativa (580694)*.

El agente recibe la transcripción de una reunión y devuelve dos cosas: un `topic_plan` y las decisiones. Cada decisión tiene un estado (`final`, `superseded`, `rejected` o `pending`), una cadena de reemplazos y el turno que la respalda.

## Archivos

- `adapter/`: el adapter LoRA (PEFT).
- `gguf/{{GGUF}}`: el modelo fusionado y cuantizado a **q4_K_M** tal como lo sirve Ollama. **Estos son los pesos que produjeron los resultados reportados.** sha256 `{{GGUF_SHA}}`.
- `gguf/mmproj-base.gguf`: el proyector de visión de la base, sin cambios. Se incluye para que el modelo tenga la misma estructura que `ministral-3:3b-instruct-2512-q4_K_M` en Ollama.
- `gguf/Modelfile`: crea el modelo en Ollama con la misma plantilla de chat de la base:

  ```
  ollama create ministral-3-decisions-ft -f Modelfile
  ```

- `evidence/`: la configuración, las curvas de loss (`log_history.json`, `loss_curves.png`), las estadísticas del dataset y el chequeo de separación con test.

## Entrenamiento

| | |
|---|---|
| Método | QLoRA (nf4 con doble cuantización y cómputo fp16), r=16, α=32, dropout 0,05, sobre q/k/v/o/gate/up/down del modelo de lenguaje |
| Optimización | lr 2e-4 cosine, warmup 5 %, 3 épocas, batch 1 × acumulación 8, paged AdamW 8-bit, seed 42 |
| Datos | {{TRAIN_EXAMPLES}} trayectorias ReAct de entrenamiento y {{EVAL_EXAMPLES}} de evaluación (loss) |
| Hardware y tiempo | {{GPU}}, {{TRAIN_SECONDS}} s, {{STEPS}} pasos de optimización |

**Exportación.** El proceso tiene cuatro pasos:
1. Se fusiona el adapter con la base BF16.
2. Se convierte con `convert_hf_to_gguf.py` de llama.cpp; el commit queda registrado en `evidence/export_meta.json`.
3. Se copian los metadatos exactos del GGUF base de Ollama, tokenizador incluido.
4. Se cuantiza con `llama-quantize` a Q4_K_M.

Así, la base y el afinado difieren solo en los pesos.

**Datos.** Son reuniones sintéticas en diálogo natural, generadas por **Claude Opus 5.5** (`claude-opus-5-5`) con reglas de etiquetado fijas. El equipo revisó a mano una muestra declarada. Ninguna reunión de test ni de validation se usó para entrenar: comparten 0 % de 8-gramas (ver `evidence/separation.json`).

Cada ejemplo reproduce los mensajes que el agente ve en el sistema:
1. El prompt `decisions.v3`.
2. La transcripción.
3. La llamada a `find_revision_cues` y su observación real.
4. La respuesta final con las decisiones gold.

La loss se calcula solo sobre los turnos del asistente.

Código, datos y resultados: ver el repositorio del proyecto, en la carpeta `deliverable4/`.
