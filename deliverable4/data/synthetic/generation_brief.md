# Instrucciones para generar reuniones sintéticas (Entregable 4)

Generador: **Claude Opus 5.5** (`claude-opus-5-5`), un subagente nuevo por cada lote de 10 reuniones. Cada generador recibe solo este documento, su lista de IDs y temas y el validador. No ve el dataset del curso ni ninguna reunión de test.

## Qué se produce

Cada reunión son **dos archivos JSON en UTF-8** dentro de `deliverable4/data/synthetic/raw/`:

- `SYnnn_transcript.json`
- `SYnnn_rubric.json`

### Transcripción

```json
{
  "meeting_id": "SY001",
  "meeting_date": "2026-05-12",
  "title": "<título corto de la reunión>",
  "participants": ["Speaker 01", "Speaker 02", "Speaker 03", "Speaker 04"],
  "utterances": [
    {"id": "u01", "timestamp": "00:00:05", "speaker": "Speaker 01", "text": "..."}
  ]
}
```

- Entre **30 y 46 turnos**, con IDs `u01, u02, …` consecutivos y timestamps crecientes.
- Participan entre 3 y 5 hablantes, siempre llamados `Speaker 0X`. Las personas ausentes (1 o 2 por reunión) se nombran por su nombre de pila ("Lucía", "don Patricio") y **nunca hablan**.
- `meeting_date` es una fecha entre 2026-03-01 y 2026-12-15.

### Rúbrica gold

```json
{
  "meeting_id": "SY001",
  "evaluation_notes": ["una o dos notas sobre las trampas de la reunión"],
  "decisions": [
    {"id": "d01", "topic": "...", "statement": "...", "state": "superseded",
     "condition": null, "supersedes": null, "evidence_id": "u07"}
  ],
  "tasks": [
    {"id": "t01", "description": "...", "assignee": "Speaker 02", "deadline": "2026-05-14",
     "condition": null, "state": "final", "evidence_id": "u12"}
  ],
  "topic_plan": [
    {"topic": "...", "evidence_ids": ["u05", "u07", "u18", "u19"]}
  ]
}
```

Las claves van **exactamente en ese orden**.

## Cómo debe sonar la reunión

Diálogo natural en español de Chile, de oficina. Incluye muletillas, frases a medias, interrupciones, alguien que llega tarde o se desconecta, comentarios fuera de tema y temas que se entrelazan y se retoman 10 a 20 turnos después. **No** uses frases de plantilla como "La primera propuesta es X" ni "Esto reemplaza la propuesta inicial de X" en todas las reuniones: varía la forma de proponer, objetar, reemplazar, descartar y dejar pendiente. A veces el cambio es implícito ("mejor movámoslo al jueves", "ya, vamos con lo de Pedro entonces").

## Decisiones: reglas de etiquetado (obligatorias)

**Cantidad y distribución.** Cada reunión tiene entre **4 y 7 decisiones** y **al menos la mitad no son `final`**. En el lote de 10 reuniones, apunta a algo como 45 % `final`, 20 % `superseded`, 20 % `rejected` y 15 % `pending`. Incluye además:
- 3 cadenas de 3 propuestas (A → B → C);
- 3 decisiones con condición;
- 2 `pending` con condición.

**Estados:**
- `final`: hay un acuerdo explícito que no se revierte después.
- `superseded`: una opción propuesta (o incluso acordada) que después se **reemplaza** por otra del mismo tema. Se registran ambas: la anterior como `superseded` y la nueva con `supersedes` = id de la anterior. En una cadena A → B → C: A es `superseded` con `supersedes = null`, B es `superseded` con `supersedes = A` y C es `final` (o `pending`) con `supersedes = B`.
- `rejected`: una propuesta **descartada explícitamente** ("lo descartamos", "eso no va", "queda rechazado"). Si después se acuerda otra opción del mismo tema, esa nueva es `final` con `supersedes = null`, porque una rechazada no se reemplaza.
- `pending`: el tema queda abierto sin cierre ("lo vemos la próxima semana", "queda pendiente hasta tener la cotización"). Si se dice de qué depende, va en `condition`.

**`evidence_id`:**
- `final`, `rejected` y `pending` citan el turno que **fija** el estado (el que aprueba, descarta o deja pendiente).
- `superseded` cita el turno donde se **propuso** esa opción, nunca el turno que la reemplaza.

**Campos de texto:**
- `statement`: frase completa de **6 a 20 palabras**, en infinitivo y con los detalles concretos (qué, cuándo, cuánto). Ejemplo: "Realizar la capacitación de manera presencial el jueves 14 en la sala grande".
- `topic`: frase nominal corta, **idéntica** en todas las decisiones del mismo tema.
- `condition`: la condición dicha ("Si el presupuesto lo permite", "Después de recibir la cotización"), o `null`.

**Trampas obligatorias en cada reunión** (anótalas en `evaluation_notes`):
- Una frase **vaga** que no es decisión ("después vemos lo otro", "habría que ver"). No se registra.
- Un turno del tipo "**queda fijado/acordado** X" que es una decisión `final`, seguido de alguien que se compromete a hacer algo relacionado. Ese compromiso es una tarea, pero la decisión se mantiene.
- Un compromiso repetido en dos turnos (alguien lo dice y otro lo resume), que es una sola tarea.
- Un "por ahora no cerremos esto" que más tarde se cierra con un acuerdo. El estado es el del último turno.

## Tareas

Entre 2 y 5 por reunión, todas con `state = "final"`.
- `assignee`: el `Speaker 0X` que se compromete. Nunca una persona ausente.
- `deadline`: fecha ISO calculada desde `meeting_date` ("mañana", "el viernes"); con hora si se dice (`2026-05-13T17:00`); `null` si no se dice.
- `condition` si la hay.

## `topic_plan`

Un elemento por tema de decisión, con **todos** los turnos que tratan ese tema en orden cronológico. La `evidence_id` de cada decisión del tema tiene que estar en la lista.

## Verificación antes de terminar

Desde `deliverable4/`:

```
../deliverable3/.venv/Scripts/python.exe -m ft_data.validate data/synthetic/raw
```

Ejecuta el comando con `PYTHONPATH=src`. Corrige hasta que tus reuniones aparezcan sin errores. Además relee cada rúbrica contra su transcripción: cada `evidence_id` tiene que decir de verdad lo que la decisión afirma.
