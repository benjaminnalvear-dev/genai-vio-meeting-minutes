# Muestra para revisión manual

Para cada decisión, marca en `checklist.csv` con 1 (correcto) o 0 (incorrecto): `statement_ok` (dice lo que se decidió), `state_ok` (estado y `supersedes` correctos) y `evidence_ok` (el turno citado respalda la decisión). Si falta una decisión, escríbelo en `notes`.

## SY014 · Planificación de la auditoría interna (2026-06-15)

### Transcripción

- `u01` Speaker 01: ...entonces eso, que don Patricio pidió que la auditoría interna parta este mes sí o sí. ¿Se escucha bien?
- `u02` Speaker 03: Sí, fuerte y claro.
- `u03` Speaker 04: Sí. Falta alguien, ¿no?
- `u04` Speaker 01: Viene en camino, me escribió. Partamos igual. Lo primero es el alcance.
- `u05` Speaker 03: Mi idea era auditar todos los procesos contables del 2025, el año completo, de punta a cabo.
- `u06` Speaker 04: Es harto. Somos tres personas y media, con la Soledad con licencia.
- `u07` Speaker 01: Sí, y además el cierre de junio nos va a comer una semana entera.
- `u08` Speaker 01: Por ahora no cerremos el alcance hasta ver cuántas horas reales tenemos. Sigamos con lo otro.
- `u09` Speaker 02: Hola, perdón, me pilló el taco. ¿En qué van?
- `u10` Speaker 04: En el alcance, pero quedó en pausa. Íbamos a ver si pedimos apoyo externo.
- `u11` Speaker 02: Ah, yo había cotizado con una consultora, nos cobraba como doce millones por el acompañamiento.
- `u12` Speaker 01: Doce millones no hay. Eso queda rechazado, lo hacemos con gente de la casa.
- `u13` Speaker 02: Ya, me lo imaginaba, pero había que preguntar.
- `u14` Speaker 03: Otra cosa, el tema de las facturas. ¿Cuántas revisamos?
- `u15` Speaker 04: Yo revisaría todas las facturas de proveedores del semestre, el cien por ciento, para que no se nos escape nada.
- `u16` Speaker 03: Son como cuatro mil facturas, es imposible en estos plazos. Descartado, no da.
- `u17` Speaker 02: Lo normal en auditoría es una muestra. Un quince por ciento aleatorio, y si salen hallazgos ampliamos.
- `u18` Speaker 01: Me parece. Vamos con la muestra aleatoria del quince por ciento.
- `u19` Speaker 03: Yo saco la muestra del ERP, la tengo para el miércoles.
- `u20` Speaker 04: Ya, y volviendo al alcance, mirando las horas: con lo que tenemos da para dos procesos, no más.
- `u21` Speaker 01: Entonces cerremos: cuentas por pagar y conciliaciones bancarias, segundo semestre 2025. Eso es lo que auditamos.
- `u22` Speaker 02: Bien, son los dos procesos donde hubo más observaciones del auditor externo.
- `u23` Speaker 04: Habría que ver si don Patricio quiere meter también lo de inventario...
- `u24` Speaker 01: Mm, puede ser, ya veremos. ¿Y para cuándo el informe?
- `u25` Speaker 02: Don Patricio lo quiere antes del directorio de agosto.
- `u26` Speaker 01: Ya, queda fijado: el informe final se entrega a la gerencia el 31 de julio.
- `u27` Speaker 02: Yo armo el cronograma semanal con los hitos hasta esa fecha. Lo mando el viernes.
- `u28` Speaker 03: Para las conciliaciones vamos a necesitar los extractos bancarios del semestre completo.
- `u29` Speaker 04: Yo se los pido a la Soledad mañana, ella los tiene descargados aunque esté con licencia.
- `u30` Speaker 01: Ok, o sea mañana tú le pides los extractos a la Soledad.
- `u31` Speaker 04: Eso, mañana temprano.
- `u32` Speaker 01: Ya, listo. Gracias, nos vemos el lunes.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Alcance de la auditoría | Auditar todos los procesos contables del año 2025 completo | superseded |  |  | u05 |
| d02 | Alcance de la auditoría | Auditar solo cuentas por pagar y conciliaciones bancarias del segundo semestre de 2025 | final |  | d01 | u21 |
| d03 | Apoyo de consultora externa | Contratar una consultora externa por doce millones para apoyar la auditoría | rejected |  |  | u12 |
| d04 | Revisión de facturas | Revisar el cien por ciento de las facturas de proveedores del semestre | rejected |  |  | u16 |
| d05 | Revisión de facturas | Revisar una muestra aleatoria del quince por ciento de las facturas | final |  |  | u18 |
| d06 | Entrega del informe de auditoría | Entregar el informe final de auditoría a la gerencia el 31 de julio | final |  |  | u26 |

## SY015 · Plan de redes del restaurante (2026-07-09)

### Transcripción

- `u01` Speaker 01: Ya, buenas. Gracias por quedarse después del servicio. La idea es ordenar las redes, que desde que se fue la Coni están medio abandonadas.
- `u02` Speaker 03: Medio no, totalmente. La última publicación es de mayo.
- `u03` Speaker 05: Yo vengo con el delantal puesto, aviso, a las once tengo que cerrar cocina.
- `u04` Speaker 01: Rápido entonces. Primero, cada cuánto publicamos.
- `u05` Speaker 02: Lo que funciona hoy es la constancia, más que nada.
- `u06` Speaker 02: Yo propongo publicar todos los días en el feed, de lunes a domingo, para recuperar alcance rápido.
- `u07` Speaker 04: ¿Todos los días? Yo diseño sola, no doy abasto con siete piezas a la semana más la carta.
- `u08` Speaker 05: Y yo no puedo estar emplatando para foto todos los días en pleno servicio.
- `u09` Speaker 03: Habría que ver lo de las fotos de la carta también, que están viejísimas, pero después vemos.
- `u10` Speaker 01: Sí, sí. ¿Entonces qué hacemos con la frecuencia?
- `u11` Speaker 02: Ok, entiendo. Lo que importa igual es que el algoritmo vea actividad.
- `u12` Speaker 04: ¿Y las historias? Esas son más fáciles, una foto con el celular y listo.
- `u13` Speaker 02: Claro, las historias pueden ser diarias y el feed más espaciado.
- `u14` Speaker 01: Ya, mejor tres publicaciones a la semana en el feed, bien hechas, e historias todos los días. Así quedamos.
- `u15` Speaker 04: Eso sí lo puedo sostener.
- `u16` Speaker 02: Yo preparo el calendario editorial de agosto con las tres publicaciones semanales. Lo tengo el miércoles.
- `u17` Speaker 05: O sea, el calendario de agosto lo tienes tú para el miércoles 15, ¿cierto? Para saber qué platos preparo para las fotos.
- `u18` Speaker 02: Exacto, el miércoles.
- `u19` Speaker 03: Oigan, me escribió una influencer, de esas de comida, tiene como quinientos mil seguidores. Cobra un millón ochocientos por un reel.
- `u20` Speaker 01: No, un millón ochocientos por un video es una locura para nosotros. Eso no va, descartado.
- `u21` Speaker 05: Además esas influencers vienen una vez y nunca más.
- `u22` Speaker 01: Lo importante: en agosto cumplimos diez años. Hay que hacer algo.
- `u23` Speaker 05: ¿Un menú de aniversario? Puedo armar algo con platos de la carta original.
- `u24` Speaker 03: Yo haría algo más simple para redes. Un dos por uno en pisco sour los jueves de agosto, eso se comparte harto.
- `u25` Speaker 01: Me encanta. Ya, queda acordado: dos por uno en pisco sour todos los jueves de agosto.
- `u26` Speaker 04: Yo diseño las gráficas de la promo, el post y las historias. Te las muestro el lunes.
- `u27` Speaker 05: Oye, ¿y llegó el pedido de limones? Porque con dos por uno vamos a necesitar el doble.
- `u28` Speaker 03: Llegó hoy, están en la cámara.
- `u29` Speaker 02: Otra cosa importante: publicidad pagada. Sin pagar algo en Meta, el alcance orgánico es mínimo.
- `u30` Speaker 03: ¿Cuánto estamos hablando?
- `u31` Speaker 02: Entre doscientos y quinientos mil al mes, depende de lo que queramos lograr.
- `u32` Speaker 01: Por ahora no cerremos esto, que tengo que mirar el flujo de caja de julio antes de comprometer plata.
- `u33` Speaker 04: ¿Y TikTok? Todos los restaurantes están ahí ahora.
- `u34` Speaker 02: TikTok es video, video, video. Necesitamos a alguien que grabe y edite, y yo no alcanzo.
- `u35` Speaker 01: Ya, lo de TikTok queda pendiente hasta que tengamos a alguien que se haga cargo de grabar los videos.
- `u36` Speaker 03: Oye, revisé recién el flujo en el celular: julio viene bien por las vacaciones de invierno.
- `u37` Speaker 01: Ya, entonces sí: trescientos mil mensuales en Meta, partiendo en agosto con la promo.
- `u38` Speaker 03: Yo configuro la campaña en Meta Ads, tengo acceso a la cuenta. La dejo lista el viernes 17.
- `u39` Speaker 05: Ya, me voy a cerrar cocina. Buenas noches.
- `u40` Speaker 01: Buenas noches, gracias a todos.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Frecuencia de publicaciones en Instagram | Publicar en el feed de Instagram todos los días de la semana | superseded |  |  | u06 |
| d02 | Frecuencia de publicaciones en Instagram | Publicar tres veces por semana en el feed y subir historias todos los días | final |  | d01 | u14 |
| d03 | Contratación de influencers | Contratar a una influencer de quinientos mil seguidores por un millón ochocientos por reel | rejected |  |  | u20 |
| d04 | Promoción de aniversario | Ofrecer dos por uno en pisco sour todos los jueves de agosto | final |  |  | u25 |
| d05 | Presupuesto de publicidad pagada | Invertir trescientos mil pesos mensuales en publicidad en Meta desde agosto | final |  |  | u37 |
| d06 | Cuenta de TikTok | Abrir una cuenta de TikTok del restaurante con contenido en video | pending | Cuando haya una persona a cargo de grabar los videos |  | u35 |

## SY022 · Diseño del curso en línea de primeros auxilios (2026-04-07)

### Transcripción

- `u01` Speaker 01: Hola, hola. ¿Estamos todos? Javiera no alcanza, anda en terreno en Rancagua.
- `u02` Speaker 02: Estamos los tres nomás. Don Hernán dijo que le mandáramos el resumen después.
- `u03` Speaker 03: Ya, dale. ¿Partimos con el curso de primeros auxilios?
- `u04` Speaker 01: Sí. La idea es que esté arriba antes de mayo, para que todos los supervisores lo hagan.
- `u05` Speaker 02: Lo primero es dónde lo montamos. Tenemos el Moodle, que está medio abandonado, o podríamos usar la plataforma de la OTEC.
- `u06` Speaker 03: La de la OTEC es más bonita, pero cobra por usuario, y no es barata.
- `u07` Speaker 01: Ya, por ahora no cerremos esto de la plataforma, que necesito saber cuántas licencias nos quedan en Moodle.
- `u08` Speaker 02: Ok. Entonces hablemos del contenido mientras tanto.
- `u09` Speaker 03: Yo armé un índice preliminar: RCP, atragantamiento, heridas, quemaduras y traslado de lesionados.
- `u10` Speaker 02: Mi idea era hacerlo en cuatro módulos de una hora cada uno, con video y un quiz al final de cada uno.
- `u11` Speaker 01: Una hora es harto pa' estar mirando una pantalla, ah.
- `u12` Speaker 03: Sí, la gente se aburre a los veinte minutos, te lo digo por experiencia con el curso de ley Karin.
- `u13` Speaker 02: ¿Y la evaluación final? Yo pensaba en un examen presencial en la sala de capacitación, pa' ver la práctica de RCP con el muñeco.
- `u14` Speaker 01: No, no, eso no va. La gracia es que sea cien por ciento online, si no los de regiones no lo pueden hacer.
- `u15` Speaker 03: Concuerdo. La práctica la pueden hacer después con la mutual, por fuera del curso.
- `u16` Speaker 02: Ya, ok, me convencieron. Lo saco del diseño.
- `u17` Speaker 01: Oye, ¿vieron el correo de los estacionamientos? Ahora hay que inscribir la patente en una planilla.
- `u18` Speaker 03: Sí, un show. Pero volviendo a la duración: mejor dejémoslo en tres módulos de cuarenta minutos, juntando heridas con quemaduras.
- `u19` Speaker 01: Me parece. Queda acordado entonces: tres módulos de cuarenta minutos cada uno.
- `u20` Speaker 03: Yo me encargo de grabar los videos del primer módulo, el de RCP, para el viernes 17.
- `u21` Speaker 02: Buena. Y los subtítulos... habría que ver el tema de los subtítulos, por accesibilidad.
- `u22` Speaker 01: Sí, sí, algo se verá con eso.
- `u23` Speaker 02: Ah, me llegó recién la respuesta de TI: nos quedan como doscientas licencias en Moodle.
- `u24` Speaker 01: Ah, entonces listo, lo montamos en el Moodle institucional. No tiene sentido pagarle a la OTEC.
- `u25` Speaker 02: Yo hablo con TI para que nos habiliten el curso en Moodle, a más tardar el jueves.
- `u26` Speaker 03: Ok, entonces tú ves con TI la habilitación del Moodle para el jueves.
- `u27` Speaker 01: ¿Y el certificado? Porque los supervisores van a preguntar si sirve pa' algo.
- `u28` Speaker 03: Podríamos entregar certificado con código SENCE a los que aprueben. Pero eso lo maneja Javiera.
- `u29` Speaker 01: Claro. Eso lo dejamos para la próxima semana, hoy no lo vamos a resolver.
- `u30` Speaker 02: Ya. Yo te mando el guion del módulo de RCP mañana para que lo revises antes de grabar.
- `u31` Speaker 03: Perfecto, así lo grabo con calma.
- `u32` Speaker 01: Bien. ¿Algo más? ¿No? Ya, cerramos acá entonces.
- `u33` Speaker 02: Chao, gracias.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Plataforma del curso | Montar el curso de primeros auxilios en el Moodle institucional | final |  |  | u24 |
| d02 | Estructura de módulos del curso | Estructurar el curso en cuatro módulos de una hora con video y quiz | superseded |  |  | u10 |
| d03 | Estructura de módulos del curso | Estructurar el curso en tres módulos de cuarenta minutos cada uno | final |  | d02 | u19 |
| d04 | Evaluación final del curso | Realizar un examen presencial de RCP en la sala de capacitación | rejected |  |  | u14 |
| d05 | Certificación del curso | Entregar certificado con código SENCE a quienes aprueben el curso | pending |  |  | u29 |

## SY023 · Selección del software de recursos humanos (2026-05-20)

### Transcripción

- `u01` Speaker 01: Buenas tardes a todos. Rodrigo se excusó, está en la reunión de directorio, así que partimos sin él.
- `u02` Speaker 02: Hola. ¿Esperamos un poquito? Falta alguien de TI.
- `u03` Speaker 05: Aquí estoy, perdón, venía saliendo de otra reunión.
- `u04` Speaker 01: Ya, perfecto. Tema único: el software de recursos humanos. Llevamos tres demos y hay que ir aterrizando.
- `u05` Speaker 03: Los tres cumplían lo básico: remuneraciones, vacaciones, licencias. La diferencia está en el precio y en el control de asistencia.
- `u06` Speaker 02: Yo me inclino por GestaPro. Es el que tiene la interfaz más amigable y el soporte es acá en Santiago.
- `u07` Speaker 04: GestaPro es amigable, sí, pero la integración con el reloj control es pésima, lo vimos en la demo.
- `u08` Speaker 05: Oigan, una pregunta: ¿y por qué no lo desarrollamos nosotros? En TI tenemos dos desarrolladores que podrían...
- `u09` Speaker 03: ¿Dos personas haciendo un sistema de remuneraciones completo? Con todas las leyes que cambian cada año...
- `u10` Speaker 01: No, eso lo descartamos de plano. No tenemos equipo para mantener algo así con los cambios legales.
- `u11` Speaker 05: Ya, era por preguntar nomás, jaja.
- `u12` Speaker 04: Volviendo a GestaPro, lo del reloj control es serio, tenemos cuatro sucursales con marcaje.
- `u13` Speaker 02: Ya, es justo. No había pensado en las sucursales.
- `u14` Speaker 03: Talentia sí integra con los relojes que tenemos, eso lo probaron en vivo.
- `u15` Speaker 02: Entonces cambiemos a Talentia, que integra con los relojes y además trae portal del trabajador.
- `u16` Speaker 01: Me tinca. ¿Cuánto salía?
- `u17` Speaker 03: Como cuarenta UF mensuales para trescientos trabajadores.
- `u18` Speaker 05: Uff.
- `u19` Speaker 04: ¿Y cuándo empezaríamos? Porque el cierre de remuneraciones de julio siempre es complicado.
- `u20` Speaker 01: Por ahora no cerremos la fecha de inicio, primero hay que tener claro el proveedor y quién lleva esto.
- `u21` Speaker 02: Se me congeló la pantalla un segundo... ya, volví.
- `u22` Speaker 04: Lo que sí necesitamos es que alguien lidere el proyecto, porque si no se nos va a diluir.
- `u23` Speaker 03: Yo pensaría en remuneraciones, porque son los que más lo van a usar.
- `u24` Speaker 05: O TI, que es lo que hacemos siempre con los sistemas nuevos.
- `u25` Speaker 02: TI apoya, pero el dueño del proceso es remuneraciones, eso hay que tenerlo claro.
- `u26` Speaker 05: Ya, es verdad, nosotros no tenemos idea de cómo se calcula una gratificación.
- `u27` Speaker 04: Yo estoy de acuerdo con eso.
- `u28` Speaker 01: Queda fijado: el proyecto lo lidera el área de remuneraciones, y TI queda como apoyo técnico.
- `u29` Speaker 04: Ya, yo armo la carta Gantt de la implementación y se la mando a todos el viernes 29.
- `u30` Speaker 03: Otro tema: la migración. ¿Pasamos todo el histórico? Tenemos datos desde el 2009.
- `u31` Speaker 05: Todo el histórico es una locura, hay registros en formatos muy distintos.
- `u32` Speaker 02: Legalmente necesitamos al menos cinco años para fiscalizaciones, ¿o no?
- `u33` Speaker 03: Sí, cinco años de liquidaciones.
- `u34` Speaker 01: Ya, entonces migramos solo los últimos cinco años de remuneraciones. Lo anterior queda en el sistema antiguo en modo consulta.
- `u35` Speaker 04: Habría que ver qué pasa con los finiquitos antiguos, eso sí...
- `u36` Speaker 03: Yo voy depurando la base de fichas de trabajadores antes de la migración, que hay mucho duplicado.
- `u37` Speaker 05: Oigan, una cosa: anoche me llamó el ejecutivo de NómiNet. Ofrecen lo mismo que Talentia, con integración de relojes, pero a veintiocho UF.
- `u38` Speaker 01: ¿En serio? Ya... entonces Talentia queda en suspenso. Si NómiNet manda la cotización formal con el módulo de asistencia incluido, nos vamos con ellos; mientras tanto esto queda pendiente.
- `u39` Speaker 02: Yo le pido la cotización formal el lunes a primera hora.
- `u40` Speaker 05: Ok, entonces el lunes tú le pides la cotización formal a NómiNet.
- `u41` Speaker 04: Y lo de la fecha, ahora que tenemos líder: yo propongo marcha blanca el lunes 3 de agosto, después del cierre de julio.
- `u42` Speaker 01: Sí, de acuerdo, marcha blanca el lunes 3 de agosto, sea cual sea el proveedor.
- `u43` Speaker 03: Perfecto.
- `u44` Speaker 01: Ya, buenísimo. Gracias a todos, les llega el acta.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Software de recursos humanos | Contratar GestaPro como software de recursos humanos de la empresa | superseded |  |  | u06 |
| d02 | Software de recursos humanos | Contratar Talentia por su integración con los relojes control y su portal del trabajador | superseded |  | d01 | u15 |
| d03 | Software de recursos humanos | Contratar NómiNet a veintiocho UF mensuales con integración de relojes control | pending | Hasta recibir la cotización formal de NómiNet con el módulo de asistencia incluido | d02 | u38 |
| d04 | Desarrollo propio del sistema | Desarrollar un sistema de recursos humanos propio con el equipo de TI | rejected |  |  | u10 |
| d05 | Liderazgo del proyecto | Asignar el liderazgo del proyecto al área de remuneraciones con TI como apoyo técnico | final |  |  | u28 |
| d06 | Migración de datos históricos | Migrar solo los últimos cinco años de remuneraciones y dejar lo anterior en consulta | final |  |  | u34 |
| d07 | Fecha de marcha blanca | Iniciar la marcha blanca del nuevo software el lunes 3 de agosto | final |  |  | u42 |

## SY024 · Organización del torneo deportivo interno (2026-06-03)

### Transcripción

- `u01` Speaker 01: Ya, partamos, que tengo otra reunión a las once. Camila avisó que no viene, está con el niño enfermo.
- `u02` Speaker 03: Y don Ricardo está en Concepción, pero dijo que lo que decidamos le parece bien.
- `u03` Speaker 02: Buena. Bueno, el torneo, que la gente ya está preguntando por los pasillos.
- `u04` Speaker 04: Sí, en producción me paran a cada rato pa' preguntarme cuándo es.
- `u05` Speaker 01: Primero, ¿qué disciplinas? En la encuesta salió futbolito lejos, después vóleibol y ping-pong.
- `u06` Speaker 03: El ping-pong es complicado, son puros partidos individuales y se alarga mucho.
- `u07` Speaker 02: ¿Y cuándo sería? Yo pensaba en algún sábado de junio.
- `u08` Speaker 01: Por ahora no cerremos la fecha, que depende de la cancha que consigamos. Sigamos con las disciplinas.
- `u09` Speaker 04: Ya. Yo haría futbolito y vóleibol mixto, así participan más mujeres.
- `u10` Speaker 02: Me gusta lo del vóleibol mixto. El ping-pong lo podemos hacer otro día en el casino.
- `u11` Speaker 03: Sí, de acuerdo.
- `u12` Speaker 01: Ya, queda fijado: el torneo es de futbolito y vóleibol mixto.
- `u13` Speaker 04: Yo armo el formulario de inscripción por equipos y lo tengo listo el lunes.
- `u14` Speaker 03: Ojo que los equipos de vóleibol tienen que tener mínimo dos mujeres en cancha.
- `u15` Speaker 04: Sí, lo pongo como regla en el mismo formulario.
- `u16` Speaker 02: Para la cancha, yo había pensado en arrendar las del complejo municipal, que son baratas y quedan cerca.
- `u17` Speaker 03: Las municipales están bien, pero no tienen camarines decentes.
- `u18` Speaker 01: Mmm. ¿Y los premios? Alguien del sindicato propuso premios en plata pa' los ganadores.
- `u19` Speaker 01: Pero no, plata no, que después se arma pelea y tiene temas tributarios. Lo descartamos; trofeos y medallas nomás.
- `u20` Speaker 02: Yo cotizo medallas y trofeos esta semana, el viernes les mando las opciones.
- `u21` Speaker 01: Ya, entonces tú cotizas medallas y trofeos y nos mandas las opciones el viernes.
- `u22` Speaker 04: Volviendo a la cancha... la mutual tiene un club en Peñalolén con pasto sintético y camarines, y por convenio sale casi lo mismo.
- `u23` Speaker 03: ¿En serio? Eso es mucho mejor que lo municipal.
- `u24` Speaker 01: Ya, mejor vamos con el club de la mutual entonces, siempre que nos mantengan la tarifa de convenio. Si no, lo conversamos de nuevo.
- `u25` Speaker 03: Yo llamo mañana a la mutual para confirmar la tarifa y la disponibilidad.
- `u26` Speaker 02: Oye, ¿supieron que cambiaron la máquina del café? La nueva es horrible.
- `u27` Speaker 04: Jaja, sí, sabe a agua de calcetín.
- `u28` Speaker 03: Ya, ya. ¿Y entonces la fecha? Si el club está disponible...
- `u29` Speaker 02: En el sitio del club sale que el sábado 27 de junio está libre todo el día.
- `u30` Speaker 01: Perfecto, vamos con el sábado 27 de junio, desde las nueve de la mañana. Acordado.
- `u31` Speaker 04: Habría que ver lo de la locomoción, porque Peñalolén queda lejos para algunos...
- `u32` Speaker 01: Sí, algo se puede hacer con eso.
- `u33` Speaker 02: ¿Y los familiares? Varios quieren llevar a los hijos o a la pareja a jugar.
- `u34` Speaker 03: Eso complica los seguros, porque el de la mutual cubre solo a trabajadores.
- `u35` Speaker 01: Claro. Lo de los familiares lo dejamos abierto, lo vemos la próxima semana con más calma.
- `u36` Speaker 04: Ok.
- `u37` Speaker 02: Yo creo que con esto tenemos para partir.
- `u38` Speaker 03: Sí, quedó harto avanzado.
- `u39` Speaker 01: Bien. Gracias, nos vemos la próxima semana.
- `u40` Speaker 04: Chao.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Disciplinas del torneo | Realizar el torneo con futbolito y vóleibol mixto como disciplinas | final |  |  | u12 |
| d02 | Sede del torneo | Arrendar las canchas del complejo deportivo municipal para el torneo | superseded |  |  | u16 |
| d03 | Sede del torneo | Usar las canchas del club de la mutual en Peñalolén para el torneo | final | Si la mutual mantiene la tarifa de convenio | d02 | u24 |
| d04 | Premios del torneo | Entregar premios en dinero a los equipos ganadores del torneo | rejected |  |  | u19 |
| d05 | Fecha del torneo | Realizar el torneo el sábado 27 de junio desde las nueve de la mañana | final |  |  | u30 |
| d06 | Participación de familiares | Permitir que familiares de los trabajadores se inscriban y jueguen en el torneo | pending |  |  | u35 |

## SY025 · Tiempo de despacho del centro de distribución (2026-07-14)

### Transcripción

- `u01` Speaker 01: Ya, ¿está grabando? Ok. Matías no viene, está de vacaciones hasta el lunes. Partamos igual.
- `u02` Speaker 02: Partamos. Te comparto los números de junio: el tiempo promedio de despacho subió a cinco horas cuarenta.
- `u03` Speaker 01: Uf. ¿Y la meta no era cuatro?
- `u04` Speaker 02: Cuatro horas, sí. Y el mayor problema es que entran pedidos hasta las cinco de la tarde y se pretende despacharlos el mismo día.
- `u05` Speaker 03: Hola, perdón, estaba en el andén con un camión atrasado. ¿En qué van?
- `u06` Speaker 01: En el corte de pedidos. Yo creo que hay que adelantarlo, pero por ahora no cerremos esto, primero hablemos del picking, que es lo que más nos atrasa.
- `u07` Speaker 03: Ya, el picking. Hoy se hace todo por pedido, uno por uno, y los operarios recorren la nave entera por cada uno.
- `u08` Speaker 02: Con picking por olas agrupamos pedidos y se reduce harto el recorrido. En el CD de Quilicura bajaron como treinta por ciento.
- `u09` Speaker 01: ¿Cada cuánto serían las olas?
- `u10` Speaker 02: Yo diría cada dos horas, partiendo en la nave norte, que es la más ordenada.
- `u11` Speaker 03: La nave sur todavía tiene ubicaciones mal rotuladas, así que de acuerdo con partir por la norte.
- `u12` Speaker 01: ¿Y desde cuándo?
- `u13` Speaker 02: El lunes 20, si alcanzo a configurar el sistema.
- `u14` Speaker 01: Ya, queda fijado: picking por olas cada dos horas en la nave norte, partiendo el lunes 20.
- `u15` Speaker 02: Yo configuro las olas en el WMS esta semana, a más tardar el viernes.
- `u16` Speaker 03: Avísame cuando esté, pa' explicarle a los operarios del turno tarde.
- `u17` Speaker 02: Sí, obvio.
- `u18` Speaker 03: Otra cosa que se ha hablado es meter un tercer turno de noche pa' despachar lo que queda atrasado.
- `u19` Speaker 02: Eso es carísimo, y además el municipio no deja que salgan camiones después de las diez.
- `u20` Speaker 01: No, el tercer turno queda descartado. No da ni por costo ni por la restricción municipal.
- `u21` Speaker 03: Ya, era una idea que andaba dando vueltas nomás.
- `u22` Speaker 02: Por cierto, ¿alguien vio el partido de anoche?
- `u23` Speaker 03: No me hables, perdimos en el último minuto.
- `u24` Speaker 01: Jaja, ya, concentración. Volvamos al corte de pedidos.
- `u25` Speaker 03: Yo creo que a las dos de la tarde es razonable. Lo que entra después sale al día siguiente temprano.
- `u26` Speaker 01: De acuerdo, corte a las 14:00, pero solo si comercial les avisa a los clientes con una semana de anticipación. Sin aviso no lo movemos.
- `u27` Speaker 02: Me parece justo, si no nos van a llover reclamos.
- `u28` Speaker 01: Y necesitamos ver si todo esto funciona. Alguien tiene que ir midiendo.
- `u29` Speaker 03: Yo mando el KPI de despacho todas las semanas, los lunes, partiendo el 20.
- `u30` Speaker 02: Ya, entonces quedamos en que tú mandas el indicador semanal los lunes desde el 20.
- `u31` Speaker 03: Habría que ver también cómo andan los andenes, que hay uno con la rampla mala...
- `u32` Speaker 02: Por último, la grúa horquilla. Con una sola no damos abasto en la zona de carga en las horas peak.
- `u33` Speaker 01: Lo de la segunda grúa queda pendiente, lo vemos en el comité de inversiones de agosto.
- `u34` Speaker 03: Ok, de acuerdo.
- `u35` Speaker 02: Listo, eso sería.
- `u36` Speaker 01: Gracias, chiquillos.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Picking por olas | Implementar picking por olas cada dos horas en la nave norte desde el lunes 20 | final |  |  | u14 |
| d02 | Tercer turno de despacho | Contratar un tercer turno nocturno para despachar los pedidos atrasados | rejected |  |  | u20 |
| d03 | Horario de corte de pedidos | Adelantar a las 14:00 el corte de pedidos para despacho del mismo día | final | Si comercial avisa a los clientes con una semana de anticipación |  | u26 |
| d04 | Segunda grúa horquilla | Comprar una segunda grúa horquilla para la zona de carga | pending |  |  | u33 |

## SY028 · Actualización del reglamento interno de orden y seguridad (2026-10-06)

### Transcripción

- `u01` Speaker 01: Buenas. Don Manuel no se pudo conectar y Francisca está en la inducción de los nuevos, así que somos tres nomás.
- `u02` Speaker 03: Ok. Traje el borrador del reglamento con los cambios marcados en amarillo.
- `u03` Speaker 02: Genial. Lo más polémico es lo de los celulares, partamos por ahí.
- `u04` Speaker 03: Lo que está hoy es muy vago, dice 'uso moderado'. Y hemos tenido dos casi accidentes con gente mirando el teléfono en la grúa.
- `u05` Speaker 02: Algunos supervisores piden prohibirlos derechamente dentro de la planta.
- `u06` Speaker 01: ¿Prohibirlos del todo? ¿Y si a alguien lo llaman del colegio del hijo?
- `u07` Speaker 03: Además no lo vamos a poder fiscalizar, la gente los va a esconder igual.
- `u08` Speaker 01: No, la prohibición total no va. Queda descartada.
- `u09` Speaker 02: Ya, ¿y qué ponemos entonces?
- `u10` Speaker 03: Que se puedan usar solo en las zonas de descanso, el casino y las oficinas. En la línea y en bodega, no.
- `u11` Speaker 02: Me parece bien, es lo que hacen en la planta de Lampa.
- `u12` Speaker 01: Ya, queda fijado así: celulares solo en zonas de descanso y oficinas.
- `u13` Speaker 02: Yo hago la señalética de las zonas donde se puede usar el celular, para el viernes.
- `u14` Speaker 03: ¿Y cuándo lo publicamos? Recursos humanos quería que fuera este mes.
- `u15` Speaker 01: Por ahora no cerremos la fecha, primero tiene que pasar por el comité paritario y no sé cuándo sesionan.
- `u16` Speaker 02: Ok. Lo otro es el tema de las sanciones.
- `u17` Speaker 03: Hay una propuesta de la gerencia de operaciones de descontar multas del sueldo al que no use los EPP.
- `u18` Speaker 02: Eso no se puede hacer así nomás, el Código del Trabajo pone límites a las multas.
- `u19` Speaker 01: Eso ni pensarlo, lo descartamos. Nos meteríamos en un problema con la Dirección del Trabajo.
- `u20` Speaker 03: De acuerdo.
- `u21` Speaker 02: Y lo de las cámaras en los pasillos de bodega... habría que ver qué opina el abogado.
- `u22` Speaker 01: Sí, algún día lo veremos.
- `u23` Speaker 03: Yo le envío el borrador al comité paritario el jueves, para que lo revisen antes de su sesión.
- `u24` Speaker 01: Ya, tú mandas el borrador al comité el jueves.
- `u25` Speaker 02: Ah, la secretaria del comité me acaba de responder: la sesión es el martes 20.
- `u26` Speaker 03: Entonces podríamos publicar a principios de noviembre.
- `u27` Speaker 01: Ya, lo cerramos: se publica el lunes 2 de noviembre, siempre que el comité lo apruebe en la sesión del 20.
- `u28` Speaker 02: Perfecto.
- `u29` Speaker 03: ¿Y Francisca se entera de todo esto?
- `u30` Speaker 01: Sí, ella va a ver el acta. Eso sería.
- `u31` Speaker 02: Gracias, buen día.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Uso de celulares en planta | Prohibir completamente el uso de celulares dentro de la planta | rejected |  |  | u08 |
| d02 | Uso de celulares en planta | Permitir el uso de celulares solo en zonas de descanso, casino y oficinas | final |  |  | u12 |
| d03 | Sanciones por incumplimiento | Descontar multas del sueldo a quienes no usen los elementos de protección personal | rejected |  |  | u19 |
| d04 | Fecha de publicación del reglamento | Publicar el reglamento interno actualizado el lunes 2 de noviembre | final | Si el comité paritario lo aprueba en su sesión del 20 de octubre |  | u27 |

## SY037 · Plan de respaldo y recuperación ante desastres (2026-09-03)

### Transcripción

- `u01` Speaker 01: Ya, son las tres, partamos. Gonzalo está donde el proveedor y Carla de vacaciones, así que decidimos nosotros y después les contamos.
- `u02` Speaker 03: ¿Vieron lo de la municipalidad a la que le encriptaron todo? Estuvieron una semana sin sistema.
- `u03` Speaker 04: Sí, por eso mismo estamos aquí, jaja.
- `u04` Speaker 01: Exacto. Hoy tenemos que definir el plan de respaldo. Ahora respaldamos cuando alguien se acuerda, que es casi nunca.
- `u05` Speaker 02: Yo propongo comprar un NAS para la sala de servidores, con respaldo diario automático del ERP, el correo y las carpetas compartidas. Sale como dos millones.
- `u06` Speaker 04: Es barato, pero si se quema la oficina o entra un ransomware, se va el NAS con todo adentro.
- `u07` Speaker 03: Eso. El respaldo tiene que estar fuera de aquí.
- `u08` Speaker 02: Mmm, puede ser. Pero la nube se paga mensual y finanzas odia los gastos mensuales.
- `u09` Speaker 01: Por ahora no cerremos esto. Gonzalo justo está con el proveedor, a lo mejor nos trae el precio de la nube.
- `u10` Speaker 03: Ya. Mientras, lo del sitio alterno. Hay empresas que arriendan una sala con equipos listos en Santiago, por si acá se cae todo.
- `u11` Speaker 04: ¿Cuánto cuesta eso?
- `u12` Speaker 03: Como un millón y medio mensual.
- `u13` Speaker 02: ¡Un millón y medio al mes! Si somos una empresa de cuarenta personas.
- `u14` Speaker 01: No, eso no tiene sentido para nosotros. El sitio alterno físico queda rechazado.
- `u15` Speaker 04: Bien. ¿Y cuánto tiempo guardamos los respaldos? Porque si nos infectan y nos damos cuenta a las tres semanas...
- `u16` Speaker 03: Treinta días es lo típico, pero yo iría por noventa.
- `u17` Speaker 02: Noventa ocupa más espacio, pero se puede.
- `u18` Speaker 01: Queda fijado entonces: los respaldos se retienen por noventa días.
- `u19` Speaker 04: Yo configuro la política de retención en el software de respaldo; lo tengo listo para el martes.
- `u20` Speaker 02: ¿Alguien escucha un eco? Me escucho a mí mismo...
- `u21` Speaker 03: Es tu micrófono, apaga el parlante del notebook.
- `u22` Speaker 02: Ahí, ¿mejor?
- `u23` Speaker 01: Mejor. Oigan, me acaba de escribir Gonzalo desde el proveedor: la nube sale ciento ochenta mil al mes para nuestro volumen, y además ofrecen una cinta semanal que se guarda en su bodega.
- `u24` Speaker 04: Ciento ochenta mil no es nada al lado del sitio alterno.
- `u25` Speaker 02: Ya, con ese precio mejor hagámoslo en la nube. Me convenció.
- `u26` Speaker 01: Perfecto, vamos con respaldo diario en la nube y una copia semanal en cinta en la bodega del proveedor.
- `u27` Speaker 03: Y hay que probar que los respaldos sirvan. Propongo un simulacro de recuperación cada tres meses.
- `u28` Speaker 02: Para eso el proveedor tiene que darnos un ambiente de pruebas; si no, restauramos encima de producción y quedó la escoba.
- `u29` Speaker 01: Ya: hacemos el simulacro trimestral, siempre que el proveedor nos habilite el ambiente de pruebas.
- `u30` Speaker 03: Yo le escribo al proveedor para pedir el ambiente de pruebas, mañana a primera hora.
- `u31` Speaker 04: Ya, tú le pides mañana el ambiente de pruebas al proveedor. Anotado.
- `u32` Speaker 02: ¿Y el tiempo máximo de recuperación del ERP? Contabilidad quiere que sean cuatro horas.
- `u33` Speaker 04: Cuatro horas con cinta es imposible. Con la nube, quizás.
- `u34` Speaker 01: Lo vemos la próxima semana, hoy no alcanzamos a cerrarlo.
- `u35` Speaker 03: Y lo de los notebooks de los vendedores... después vemos lo otro.
- `u36` Speaker 01: Sí. Gracias a todos.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Destino de los respaldos | Comprar un NAS local para respaldo diario del ERP, correo y carpetas compartidas | superseded |  |  | u05 |
| d02 | Destino de los respaldos | Respaldar diariamente en la nube y guardar una copia semanal en cinta en el proveedor | final |  | d01 | u26 |
| d03 | Sitio alterno | Arrendar un sitio alterno físico en Santiago por un millón y medio mensual | rejected |  |  | u14 |
| d04 | Retención de respaldos | Retener todos los respaldos durante noventa días antes de eliminarlos | final |  |  | u18 |
| d05 | Simulacros de recuperación | Realizar un simulacro de recuperación de respaldos cada tres meses | final | Siempre que el proveedor habilite el ambiente de pruebas |  | u29 |
| d06 | Tiempo de recuperación del ERP | Fijar en cuatro horas el tiempo máximo de recuperación del ERP | pending |  |  | u34 |

## SY038 · Programa de beneficios para el personal (2026-10-07)

### Transcripción

- `u01` Speaker 01: Hola, hola. Somos poquitos hoy: don Patricio está en Concepción y Valentina con su hijo enfermo.
- `u02` Speaker 02: Mejor, así terminamos rápido, jaja.
- `u03` Speaker 03: Ya, ¿qué tenemos? Yo traje los resultados de la encuesta de beneficios.
- `u04` Speaker 01: Cuéntanos.
- `u05` Speaker 03: Lo más pedido, lejos, es el seguro complementario de salud. Después tiempo libre, y en tercer lugar algo para el transporte.
- `u06` Speaker 02: Era obvio lo del seguro, con lo que cobran las isapres.
- `u07` Speaker 01: ¿Y el gimnasio? El año pasado se habló de un convenio.
- `u08` Speaker 03: Solo un doce por ciento lo marcó. Y el convenio con la cadena SportLife sale como cuatro millones al año.
- `u09` Speaker 02: Entonces no. Gimnasio descartado; la gente no lo pide y es caro.
- `u10` Speaker 01: De acuerdo. Vamos al seguro.
- `u11` Speaker 02: Yo propongo que la empresa pague el cincuenta por ciento de la prima y el trabajador el otro cincuenta.
- `u12` Speaker 03: Con cincuenta, a los de sueldos más bajos igual les sale caro, como veinte lucas al mes.
- `u13` Speaker 01: Por ahora no cerremos esto, tengo que ver con finanzas cuánto margen hay. Pasemos a lo del tiempo libre.
- `u14` Speaker 03: Lo que más pidieron fue la tarde libre el día del cumpleaños.
- `u15` Speaker 01: Eso es fácil y no cuesta casi nada. Queda acordado: cada trabajador tiene libre la tarde de su cumpleaños, desde las dos.
- `u16` Speaker 02: Yo redacto el comunicado para que salga en el diario mural y por correo el lunes.
- `u17` Speaker 03: Bacán. ¿Alguien quiere café? Voy a la cocina.
- `u18` Speaker 01: Tráeme uno, porfa, sin azúcar.
- `u19` Speaker 02: Para mí no, gracias.
- `u20` Speaker 03: Ya, volví. ¿En qué íbamos?
- `u21` Speaker 01: Te esperábamos. Le escribí a finanzas por lo del seguro y ya me contestaron: alcanza para que la empresa pague el setenta por ciento.
- `u22` Speaker 02: ¿Setenta? Ah, eso cambia todo.
- `u23` Speaker 03: Con setenta al trabajador le quedan como ocho lucas. Eso sí lo toma la gente.
- `u24` Speaker 02: ¿Y desde cuándo partiría?
- `u25` Speaker 01: Desde enero, para que alcancemos a licitar la aseguradora.
- `u26` Speaker 03: Me parece bien.
- `u27` Speaker 01: Ya, vamos con lo del setenta, entonces: la empresa paga el setenta por ciento de la prima desde enero.
- `u28` Speaker 03: Yo armo las bases de la licitación de aseguradoras y se las mando a ustedes el viernes 16.
- `u29` Speaker 02: Perfecto, entonces las bases de la licitación las tienes tú para el viernes 16.
- `u30` Speaker 03: Sí, el 16.
- `u31` Speaker 02: ¿Y el bono de movilización? Igual salió tercero en la encuesta.
- `u32` Speaker 01: Eso lo vemos en la reunión de noviembre. Hoy no alcanzamos.
- `u33` Speaker 03: Ya. Y lo de las gift cards de Navidad, habría que ver.
- `u34` Speaker 01: Sí, sí. Gracias, chiquillos.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Convenio con gimnasio | Firmar un convenio con la cadena SportLife por unos cuatro millones anuales | rejected |  |  | u09 |
| d02 | Tarde libre de cumpleaños | Dar a cada trabajador la tarde libre de su cumpleaños desde las dos | final |  |  | u15 |
| d03 | Seguro complementario de salud | Financiar desde la empresa el cincuenta por ciento de la prima del seguro complementario | superseded |  |  | u11 |
| d04 | Seguro complementario de salud | Financiar desde la empresa el setenta por ciento de la prima del seguro desde enero | final |  | d03 | u27 |
| d05 | Bono de movilización | Otorgar un bono de movilización a los trabajadores de la empresa | pending |  |  | u32 |

## SY039 · Revisión de precios de la tienda en línea (2026-11-04)

### Transcripción

- `u01` Speaker 02: ¿Partimos? Ignacio no viene, está en la feria en Lima, y la señora Marta dijo que confía en lo que decidamos.
- `u02` Speaker 01: Ya. Revisión de precios. Les mandé la planilla anoche, ¿la alcanzaron a ver?
- `u03` Speaker 03: Sí, la vi en el metro. Lo que más me preocupa es el despacho; el carrito abandonado está en sesenta por ciento.
- `u04` Speaker 04: La gente llega al pago, ve lo que cuesta el despacho y se va.
- `u05` Speaker 01: Hoy el despacho gratis es sobre cincuenta mil.
- `u06` Speaker 03: Que es altísimo, si el ticket promedio es de treinta y cuatro. Yo lo bajaría a treinta mil.
- `u07` Speaker 02: ¿Y cuánto nos cuesta eso? Cada despacho a regiones nos sale como cuatro mil quinientos.
- `u08` Speaker 01: Uf, no tengo el número a mano. Por ahora no cerremos esto, que tengo que correrlo con los datos de logística.
- `u09` Speaker 04: Ya. Mientras, electrónica. La competencia está bajando todo.
- `u10` Speaker 02: Podríamos bajar un diez por ciento toda la categoría electrónica, para no perder tráfico.
- `u11` Speaker 01: Un diez parejo nos deja con margen negativo en los audífonos y en los parlantes.
- `u12` Speaker 03: Sí, no. Bajar diez en toda electrónica, eso no va. Lo descartamos.
- `u13` Speaker 04: Ok, pero entonces hay que hacer algo potente para el Cyber.
- `u14` Speaker 01: Para el Cyber yo pondría el descuento fuerte en la línea hogar, que tiene mejor margen. Veinticinco por ciento.
- `u15` Speaker 02: ¿Veinticinco en toda la línea hogar? ¿Ropa de cama, cocina, todo?
- `u16` Speaker 01: Todo, menos los electrodomésticos.
- `u17` Speaker 03: Me parece. Queda fijado: para el Cyber, veinticinco por ciento en la línea hogar, sin electrodomésticos.
- `u18` Speaker 04: Yo cargo los descuentos en la plataforma y dejo las fichas listas el viernes 20 en la tarde.
- `u19` Speaker 02: Perfecto. Oye, ¿alguien supo algo del sistema de facturación? Ayer se cayó dos veces.
- `u20` Speaker 04: Dijeron que era un tema del proveedor, que ya está arreglado.
- `u21` Speaker 01: Bueno, ya corrí el número del despacho. Con treinta mil, el despacho se nos come casi todo el margen. Con cuarenta mil quedamos bien y entra igual un cuarenta por ciento de los pedidos.
- `u22` Speaker 03: Ya, vamos con cuarenta mil, entonces. Despacho gratis sobre cuarenta mil desde el lunes.
- `u23` Speaker 02: De acuerdo.
- `u24` Speaker 04: Yo cambio el banner del despacho gratis en la página el lunes temprano.
- `u25` Speaker 01: Ya, entonces tú cambias el banner el lunes temprano.
- `u26` Speaker 04: Sí.
- `u27` Speaker 02: Otra: los pagos con tarjeta de crédito nos cobran casi tres por ciento de comisión. ¿Y si se la traspasamos al cliente?
- `u28` Speaker 03: No, por ningún motivo. La gente odia eso y nos funan en redes al tiro. Queda rechazado.
- `u29` Speaker 01: Totalmente.
- `u30` Speaker 04: Perdón que interrumpa, me está llamando la bodega... ya, listo, colgué.
- `u31` Speaker 02: Jaja, tranquilo.
- `u32` Speaker 01: Lo último: varios clientes de Perú y Argentina preguntan si podemos mostrar precios en dólares.
- `u33` Speaker 04: Eso implica integrar otra pasarela de pagos, no es llegar y hacerlo.
- `u34` Speaker 02: Y está todo el tema tributario de vender afuera.
- `u35` Speaker 01: Ya, lo dejamos para después del Cyber. No es para hoy.
- `u36` Speaker 03: Y lo de los cupones para clientes frecuentes... después vemos lo otro.
- `u37` Speaker 02: Sí. Bueno, gracias a todos.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Umbral de despacho gratis | Bajar el umbral de despacho gratis de cincuenta mil a treinta mil pesos | superseded |  |  | u06 |
| d02 | Umbral de despacho gratis | Ofrecer despacho gratis en compras sobre cuarenta mil pesos desde el lunes | final |  | d01 | u22 |
| d03 | Precios de electrónica | Bajar un diez por ciento el precio de toda la categoría electrónica | rejected |  |  | u12 |
| d04 | Descuento del Cyber | Aplicar en el Cyber un veinticinco por ciento en la línea hogar, sin electrodomésticos | final |  |  | u17 |
| d05 | Comisión por pago con tarjeta | Traspasar al cliente la comisión de casi tres por ciento del pago con tarjeta | rejected |  |  | u28 |
| d06 | Precios en dólares | Mostrar precios en dólares para los clientes de Perú y Argentina | pending |  |  | u35 |

## SY040 · Organización del congreso científico de abril (2026-12-02)

### Transcripción

- `u01` Speaker 01: Buenas tardes. Empecemos, aunque falta gente. La doctora Riquelme está en Europa y Matías me avisó que no puede.
- `u02` Speaker 02: Buenas tardes. ¿Partimos por la sede? Es lo que más urge, los lugares se llenan.
- `u03` Speaker 01: Sí. El congreso es del 14 al 16 de abril y esperamos unos cuatrocientos asistentes.
- `u04` Speaker 03: Cuatrocientos es harto. Necesitamos un auditorio grande y al menos seis salas para las sesiones paralelas.
- `u05` Speaker 04: Yo coticé en el Hotel Centro: tiene salón para quinientos y las salas, todo junto. Treinta y dos millones los tres días. Mi propuesta es hacerlo ahí.
- `u06` Speaker 02: ¿Treinta y dos? Eso es casi la mitad del presupuesto.
- `u07` Speaker 03: Pero tiene la ventaja de que los de afuera se alojan en el mismo lugar.
- `u08` Speaker 01: Mmm. Por ahora no cerremos esto, que la universidad podría prestarnos el campus. Lo retomamos.
- `u09` Speaker 03: Ya. ¿Y la inscripción? Necesitamos fijarla para abrir la página.
- `u10` Speaker 05: Hola, perdón el atraso, venía de una defensa de tesis. ¿Qué me perdí?
- `u11` Speaker 01: Lo de la sede quedó abierto, y ahora estamos con la inscripción.
- `u12` Speaker 02: Yo había pensado ciento veinte mil para profesionales y cuarenta mil para estudiantes.
- `u13` Speaker 05: Me parece razonable, el congreso de Valdivia del año pasado cobró parecido.
- `u14` Speaker 01: Ya, queda acordado: ciento veinte mil la inscripción de profesionales y cuarenta mil la de estudiantes.
- `u15` Speaker 05: Yo configuro el formulario de inscripción con el pago en línea; lo dejo funcionando el martes 8.
- `u16` Speaker 04: Oye, ¿alguien sabe si el estacionamiento de la facultad sigue cerrado por la obra?
- `u17` Speaker 03: Hasta marzo, dijeron.
- `u18` Speaker 02: Hablando de la universidad: me acaba de confirmar la vicerrectoría por correo. Nos prestan el campus central, el aula magna y ocho salas; solo pagamos aseo y seguridad, unos seis millones.
- `u19` Speaker 01: ¡Eso es otra cosa! Listo, el congreso se hace en el campus central; olvidémonos del hotel.
- `u20` Speaker 04: De acuerdo. Igual a los extranjeros les podríamos conseguir un convenio de alojamiento con el hotel.
- `u21` Speaker 05: Eso habría que verlo más adelante.
- `u22` Speaker 03: Otra cosa que nos han pedido: hacerlo híbrido, con transmisión para los que no pueden viajar.
- `u23` Speaker 02: La transmisión profesional con seis salas paralelas es carísima, como diez millones, y después la gente ni se conecta.
- `u24` Speaker 01: Sí, coincido. Lo del formato híbrido, lo descartamos.
- `u25` Speaker 03: Ok, es una lástima, pero entiendo.
- `u26` Speaker 04: Ahora, el llamado a resúmenes. Si queremos el programa listo en marzo, el plazo tiene que ser temprano.
- `u27` Speaker 03: Yo propondría cerrar la recepción de resúmenes el 15 de enero.
- `u28` Speaker 05: El 15 de enero está bien para revisar, pero mucha gente está de vacaciones en enero...
- `u29` Speaker 02: Y el sistema de envío lo abrimos recién la próxima semana. Es muy poco tiempo.
- `u30` Speaker 03: Chiquillos, me tengo que ir a buscar a mi hija al colegio. Lo que decidan con los resúmenes, me parece bien.
- `u31` Speaker 01: Ya, anda tranquila.
- `u32` Speaker 04: ¿Y el 31 de enero? Nos da dos semanas más y la evaluación la hacemos en febrero.
- `u33` Speaker 05: El comité científico puede evaluar en febrero, sí.
- `u34` Speaker 01: Ya, mejor el 31 de enero. Movámoslo ahí.
- `u35` Speaker 04: Yo publico el llamado con la fecha nueva en la página y en las redes de la sociedad el lunes 7.
- `u36` Speaker 02: O sea, tú publicas el lunes 7 el llamado con el 31 de enero.
- `u37` Speaker 04: Exacto, el lunes.
- `u38` Speaker 05: Lo que no hemos visto es el conferencista internacional. La doctora Riquelme tenía contacto con un investigador de Barcelona.
- `u39` Speaker 02: Pero no sabemos si viene, ni cuánto nos sale en pasajes.
- `u40` Speaker 01: Eso queda pendiente para la próxima reunión. No lo podemos cerrar hoy.
- `u41` Speaker 05: Ya.
- `u42` Speaker 01: Bueno, gracias a todos. Nos vemos en dos semanas.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Sede del congreso | Realizar el congreso en el Hotel Centro por treinta y dos millones los tres días | superseded |  |  | u05 |
| d02 | Sede del congreso | Realizar el congreso en el campus central de la universidad, pagando unos seis millones | final |  | d01 | u19 |
| d03 | Cuota de inscripción | Cobrar ciento veinte mil pesos a profesionales y cuarenta mil a estudiantes por la inscripción | final |  |  | u14 |
| d04 | Formato híbrido | Realizar el congreso en formato híbrido con transmisión de las seis salas paralelas | rejected |  |  | u24 |
| d05 | Plazo de recepción de resúmenes | Cerrar la recepción de resúmenes el 15 de enero | superseded |  |  | u27 |
| d06 | Plazo de recepción de resúmenes | Cerrar la recepción de resúmenes el 31 de enero y evaluarlos en febrero | final |  | d05 | u34 |
| d07 | Conferencista internacional | Invitar como conferencista internacional al investigador de Barcelona contactado por la doctora Riquelme | pending |  |  | u40 |

## SY052 · Video corporativo: largo, grabación y música (2026-04-07)

### Transcripción

- `u01` Speaker 01: Hola, hola. ¿Me ven? Tengo la cámara medio pegada.
- `u02` Speaker 02: Te vemos, sí. Camila mandó saludos, está en el directorio toda la mañana.
- `u03` Speaker 03: Ya, partamos que tengo otra reunión a las once.
- `u04` Speaker 01: Ok. El video corporativo. La productora nos pidió definir el largo y yo pensaba en algo de tres minutos, para contar la historia completa de la empresa.
- `u05` Speaker 03: Tres minutos... ¿y para qué lo vamos a usar principalmente?
- `u06` Speaker 01: Para la web y para las ferias.
- `u07` Speaker 02: En las ferias nadie se queda tres minutos mirando una pantalla, te lo digo por experiencia.
- `u08` Speaker 03: Y en LinkedIn menos.
- `u09` Speaker 02: Yo lo dejaría en noventa segundos. Corto, al hueso.
- `u10` Speaker 01: Ya, puede ser. Noventa segundos entonces, en principio.
- `u11` Speaker 03: Ahora, lo del narrador. Tomás, de la productora, sugirió contratar un actor profesional que salga hablando en cámara.
- `u12` Speaker 02: ¿Y cuánto cobra un actor?
- `u13` Speaker 03: Como un millón doscientos por jornada.
- `u14` Speaker 01: No, eso no va. Prefiero que salga gente real de la empresa, es mucho más creíble. Descartado el actor.
- `u15` Speaker 02: Totalmente. Además los chiquillos de planta se motivan con eso.
- `u16` Speaker 03: ¿Y cuándo grabamos? La productora tiene libre el martes 21 y el jueves 23.
- `u17` Speaker 02: El 23 hay auditoría en planta, ni loco.
- `u18` Speaker 01: Entonces queda acordado: grabamos el martes 21 de abril en la planta de Quilicura, jornada completa.
- `u19` Speaker 02: Yo coordino con la jefatura de planta para que nos presten la línea dos ese día, y les aviso a los trabajadores que van a salir. Lo dejo listo antes del viernes.
- `u20` Speaker 03: ¿Y la música? Tomás tiene un compositor que hace temas originales, que...
- `u21` Speaker 01: Uf, por ahora no cerremos esto, no tengo idea de cuánto sale un compositor.
- `u22` Speaker 03: Ya, le pregunto.
- `u23` Speaker 02: Una cosa, eh, que el logo nuevo salga al final, no al principio.
- `u24` Speaker 01: Sí, sí, eso es detalle de edición. Después lo vemos con calma.
- `u25` Speaker 03: Oye, volviendo a lo del largo. Estuve mirando el guion borrador y en noventa segundos no caben los testimonios de los tres trabajadores.
- `u26` Speaker 02: Mm, es verdad, quedan muy cortados.
- `u27` Speaker 01: ¿Y si lo dejamos en dos minutos? Ni tres ni noventa segundos.
- `u28` Speaker 03: Dos minutos me parece bien. Dos minutos y listo, y aparte sacamos un corte de treinta segundos para redes.
- `u29` Speaker 02: De acuerdo.
- `u30` Speaker 03: Ah, y Tomás me acaba de responder por WhatsApp: el compositor cobra dos millones. Mucho.
- `u31` Speaker 01: Entonces cerremos la música: usamos un tema de banco con licencia, que sale como cien lucas.
- `u32` Speaker 02: Bien. Yo busco tres opciones en el banco de música y se las mando a ustedes el jueves.
- `u33` Speaker 03: Ya, entonces Speaker 02 manda las tres opciones de música el jueves. Yo le confirmo hoy mismo a Tomás el largo y la fecha.
- `u34` Speaker 01: Perfecto, gracias. Me tengo que ir, chao.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Duración del video | Producir un video corporativo de tres minutos con la historia completa de la empresa | superseded |  |  | u04 |
| d02 | Duración del video | Reducir el video corporativo a noventa segundos | superseded |  | d01 | u09 |
| d03 | Duración del video | Producir un video de dos minutos y un corte de treinta segundos para redes | final |  | d02 | u28 |
| d04 | Narrador del video | Contratar un actor profesional como narrador en cámara por un millón doscientos | rejected |  |  | u14 |
| d05 | Fecha y lugar de grabación | Grabar el video el martes 21 de abril en la planta de Quilicura, jornada completa | final |  |  | u18 |
| d06 | Música del video | Usar un tema de banco de música con licencia de unos cien mil pesos | final |  |  | u31 |

## SY055 · Planificación del viaje de estudios de tercero medio (2026-08-13)

### Transcripción

- `u01` Speaker 01: Buenas tardes a todos, gracias por conectarse tan tarde.
- `u02` Speaker 02: Hola, profe.
- `u03` Speaker 03: Buenas.
- `u04` Speaker 01: La profesora Inés se excusó, tiene reunión de apoderados en el otro curso. Y Matías, del centro de padres, dijo que se conectaba después, pero no creo.
- `u05` Speaker 04: Ya. Partamos por el destino, que es lo que más preguntan los chiquillos.
- `u06` Speaker 05: Los alumnos votaron por San Pedro de Atacama, por lejos.
- `u07` Speaker 02: San Pedro es precioso, pero el pasaje en avión para cuarenta personas... no sé.
- `u08` Speaker 04: Y la altura. Tenemos dos alumnos con problemas respiratorios.
- `u09` Speaker 01: Sí, eso es lo que más me preocupa. Yo creo que San Pedro no.
- `u10` Speaker 03: Es una lástima, pero estoy de acuerdo. San Pedro queda descartado.
- `u11` Speaker 05: Los chiquillos se van a enojar.
- `u12` Speaker 02: Les explicamos lo de la salud, lo van a entender.
- `u13` Speaker 04: La segunda opción en la votación era Valdivia.
- `u14` Speaker 03: Valdivia es buena: la selva valdiviana, los fuertes, la cervecería... bueno, la cervecería no.
- `u15` Speaker 01: Ya, entonces queda fijado: el viaje de estudios es a Valdivia, del 26 al 30 de octubre.
- `u16` Speaker 02: Yo cotizo el alojamiento, hay un hostal en Niebla que trabaja con colegios. Les mando las cotizaciones el lunes.
- `u17` Speaker 05: Ya, entonces Speaker 02 manda las cotizaciones de alojamiento el lunes.
- `u18` Speaker 04: ¿Y cómo nos vamos? Son como ochocientos kilómetros.
- `u19` Speaker 03: Bus nocturno. Salimos el domingo a las diez de la noche y llegamos temprano, así no perdemos un día.
- `u20` Speaker 01: Puede ser. Pero por ahora no cerremos esto, quiero ver qué dice la dirección sobre viajar de noche.
- `u21` Speaker 05: Ok.
- `u22` Speaker 02: Otro tema: el seguro de viaje. El año pasado un alumno se fracturó y el seguro escolar no cubrió todo.
- `u23` Speaker 04: Hay que contratar uno complementario.
- `u24` Speaker 03: ¿Cuánto sale?
- `u25` Speaker 02: No tengo idea, habría que preguntar a varias aseguradoras.
- `u26` Speaker 01: Lo del seguro lo dejamos para la próxima reunión, queda pendiente.
- `u27` Speaker 05: Yo puedo averiguar con la corredora de mi hermano para traer precios.
- `u28` Speaker 04: Ya. Y las actividades. Los alumnos pidieron rafting en el río San Pedro.
- `u29` Speaker 03: Rafting con menores de edad... no sé si el colegio lo autoriza.
- `u30` Speaker 01: No, eso no va. El reglamento prohíbe actividades de riesgo, no hay nada que discutir. El rafting queda fuera.
- `u31` Speaker 05: Podríamos hacer kayak en la costanera, que es tranquilo.
- `u32` Speaker 02: Habría que ver eso con calma.
- `u33` Speaker 04: ¿Y guía? Para el recorrido por los fuertes de Niebla y Corral conviene un guía local.
- `u34` Speaker 03: Sale como trescientos mil por día. Si vamos pocos, no se justifica.
- `u35` Speaker 01: Hagamos esto: si se inscriben al menos treinta alumnos, contratamos el guía local para los dos días de recorrido.
- `u36` Speaker 04: Me parece, de acuerdo: con treinta o más inscritos va el guía.
- `u37` Speaker 05: Oigan, Matías me acaba de escribir, dice que no alcanza a conectarse.
- `u38` Speaker 01: Ya, le mandamos el acta. Volviendo al bus: le pregunté a la directora por chat mientras hablábamos, y dice que viajar de noche con alumnos no lo autoriza.
- `u39` Speaker 02: Uy. Entonces de día.
- `u40` Speaker 03: Salimos el lunes 26 a las siete de la mañana y llegamos a Valdivia como a las cuatro de la tarde.
- `u41` Speaker 01: Ya, vamos con eso: bus de día, salida el lunes 26 a las siete.
- `u42` Speaker 04: Yo hablo con la empresa de buses para cambiar la cotización a horario de día, mañana mismo.
- `u43` Speaker 05: Y yo hago el formulario de inscripción para los apoderados, lo mando el martes.
- `u44` Speaker 01: Perfecto. Gracias a todos, buenas noches.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Destino del viaje | Realizar el viaje de estudios a San Pedro de Atacama | rejected |  |  | u10 |
| d02 | Destino del viaje | Realizar el viaje de estudios a Valdivia del 26 al 30 de octubre | final |  |  | u15 |
| d03 | Transporte a Valdivia | Viajar en bus nocturno saliendo el domingo a las diez de la noche | superseded |  |  | u19 |
| d04 | Transporte a Valdivia | Viajar en bus diurno con salida el lunes 26 de octubre a las siete | final |  | d03 | u41 |
| d05 | Contratación de guía local | Contratar un guía local para los dos días de recorrido por los fuertes | final | Si se inscriben al menos treinta alumnos |  | u36 |
| d06 | Seguro de viaje | Contratar un seguro de viaje complementario al seguro escolar | pending |  |  | u26 |
| d07 | Actividades del viaje | Incluir una actividad de rafting en el río San Pedro | rejected |  |  | u30 |

## SY056 · Reemplazo de la climatización de oficinas (2026-09-02)

### Transcripción

- `u01` Speaker 01: Buenos días. Somos pocos hoy, Paola está con licencia.
- `u02` Speaker 02: Buenos días.
- `u03` Speaker 03: Hola. ¿Empezamos con la clima? Porque el verano pasado fue un infierno en el tercer piso.
- `u04` Speaker 01: Sí. Tenemos dos alternativas: equipos split individuales por oficina, o un sistema VRF central.
- `u05` Speaker 02: Los split son más baratos de entrada, como cuarenta millones contra setenta del VRF.
- `u06` Speaker 03: Pero son veintidós equipos, veintidós condensadoras colgando de la fachada. Y el consumo es mucho mayor.
- `u07` Speaker 01: Y la mantención de veintidós equipos... no sé.
- `u08` Speaker 02: Ya, pero el ahorro inicial es harto.
- `u09` Speaker 01: Por ahora no cerremos esto, quiero ver primero el estudio de consumo que mandó la consultora.
- `u10` Speaker 03: Ok. Otro tema: cuándo se instala.
- `u11` Speaker 02: Yo diría la primera quincena de enero. Hay menos gente por las vacaciones.
- `u12` Speaker 01: Sí, enero tiene sentido.
- `u13` Speaker 03: Eh, ¿y dónde irían las condensadoras del VRF, si es que vamos con VRF?
- `u14` Speaker 02: En la azotea, pero la azotea es del condominio, hay que pedir permiso a la administración.
- `u15` Speaker 01: Ya, eso queda pendiente hasta que la administración del edificio apruebe el uso de la azotea.
- `u16` Speaker 03: Yo redacto la carta a la administración y la mando el viernes.
- `u17` Speaker 02: Buena. Speaker 03 manda la carta el viernes.
- `u18` Speaker 01: Mientras, ya abrí el estudio de consumo. Miren: el VRF gasta casi un cuarenta por ciento menos de energía al año.
- `u19` Speaker 03: Con eso los treinta millones de diferencia se recuperan en, ¿qué?, cinco o seis años.
- `u20` Speaker 02: Ya, me convencieron. Los split no tienen sentido.
- `u21` Speaker 01: Entonces los split quedan descartados.
- `u22` Speaker 03: Sí.
- `u23` Speaker 01: Y queda acordado: vamos con el sistema VRF central para los tres pisos.
- `u24` Speaker 02: Yo les pido a los tres instaladores que actualicen sus ofertas solo para VRF, para el 16 de septiembre.
- `u25` Speaker 03: Ojo con el instalador de Rancagua, que el año pasado nos dejó botados.
- `u26` Speaker 02: Sí, sí, lo tengo presente.
- `u27` Speaker 01: Habría que ver también lo de los ductos del segundo piso, pero después vemos lo otro.
- `u28` Speaker 03: Ahora, sobre enero... me acordé de que en enero es el cierre contable y finanzas trabaja el mes entero acá, Paola y todo su equipo.
- `u29` Speaker 02: Uy, verdad. Con ruido de taladro no van a poder trabajar.
- `u30` Speaker 01: Mejor movámoslo a febrero, que esa área se va completa de vacaciones.
- `u31` Speaker 03: Febrero, ya. ¿Las dos primeras semanas?
- `u32` Speaker 01: Sí, la instalación del 1 al 14 de febrero entonces. Listo.
- `u33` Speaker 02: Perfecto, yo se lo aviso a Paola por correo hoy.
- `u34` Speaker 01: Gracias, chao.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Tipo de sistema de climatización | Instalar un sistema de climatización VRF central para los tres pisos de oficinas | final |  |  | u23 |
| d02 | Tipo de sistema de climatización | Instalar equipos split individuales en cada una de las veintidós oficinas | rejected |  |  | u21 |
| d03 | Fecha de instalación | Realizar la instalación del sistema durante la primera quincena de enero | superseded |  |  | u11 |
| d04 | Fecha de instalación | Realizar la instalación del sistema entre el 1 y el 14 de febrero | final |  | d03 | u32 |
| d05 | Ubicación de las condensadoras | Ubicar las condensadoras del sistema VRF en la azotea del edificio | pending | Hasta que la administración del edificio apruebe el uso de la azotea |  | u15 |

## SY062 · Plan de mantenimiento preventivo de maquinaria (2026-04-08)

### Transcripción

- `u01` Speaker 01: Buenos días. Don Patricio no va a estar, anda en la feria de Chillán, así que me pidió que viéramos nosotros el plan de mantención.
- `u02` Speaker 02: Ya, buenos días. ¿Y Rigoberto? Él es el que sabe de los motores.
- `u03` Speaker 03: Rigoberto está con licencia hasta fin de mes, se lesionó la muñeca.
- `u04` Speaker 01: Uf. Bueno, hay que avanzar igual, porque la temporada de cosecha se nos viene encima y el año pasado se nos paró el tractor rojo dos veces.
- `u05` Speaker 02: Tres veces, fueron tres. Una en plena vendimia.
- `u06` Speaker 03: Por eso yo propongo hacer la revisión completa de los tractores cada 250 horas de uso, cambio de aceite, filtros, todo.
- `u07` Speaker 02: Mm, no sé si 250 es mucho. Me suena que el fabricante pide menos.
- `u08` Speaker 01: Por ahora no cerremos esto. Yo tengo el manual en la oficina, lo reviso y lo retomamos al final de la reunión.
- `u09` Speaker 03: Ya, bueno. Otra cosa que quería plantear: los filtros. Podríamos comprar genéricos en la ferretería del pueblo, salen como la mitad.
- `u10` Speaker 02: Eh, no, no, ojo con eso. El año pasado el vecino puso genéricos y se le dañó la bomba inyectora. Le salió carísimo.
- `u11` Speaker 01: Sí, yo tampoco me arriesgaría. Lo de los genéricos queda rechazado, no nos vamos a arriesgar con la bomba.
- `u12` Speaker 03: Ya, entendido. Igual valía la pena preguntar.
- `u13` Speaker 01: Ahora, la cosechadora. Esa es la que más me preocupa, porque nosotros no tenemos cómo revisarle el sistema hidráulico acá.
- `u14` Speaker 02: Está el taller de Talca, que hace mantención en terreno. Vienen con su camioneta y todo.
- `u15` Speaker 03: Pero ¿cuánto cobran? Porque si es muy caro conviene llevarla al concesionario aunque perdamos dos días.
- `u16` Speaker 01: No sabemos. Entonces lo de la cosechadora queda pendiente: lo decidimos cuando tengamos la cotización del taller de Talca.
- `u17` Speaker 03: Yo llamo mañana al taller de Talca y les pido la cotización por escrito.
- `u18` Speaker 01: Ya, perfecto, tú llamas mañana a Talca y pides la cotización. Anotado.
- `u19` Speaker 02: Oye, y habría que ver lo del techo del galpón algún día, que se llueve encima de la sembradora.
- `u20` Speaker 01: Sí, eso es otro tema, no lo veamos hoy.
- `u21` Speaker 03: Perdón, ¿me escuchan? Se me cortó la señal, estoy en el potrero de atrás.
- `u22` Speaker 02: Sí, ahora sí. Estábamos hablando del galpón, nada importante.
- `u23` Speaker 01: Ya, encontré el manual. Aquí dice clarito: servicio cada 200 horas para este modelo, no 250.
- `u24` Speaker 03: Ah, entonces yo estaba equivocado. Dejémoslo en 200 nomás.
- `u25` Speaker 01: Listo, revisión completa de los tractores cada 200 horas, como dice el fabricante. Eso lo dejamos así.
- `u26` Speaker 02: Bien. Y para el día a día, yo pensaba que deberíamos parar todo un rato a la semana para revisar niveles, presión de neumáticos, correas.
- `u27` Speaker 03: Los lunes a primera hora, antes de salir al campo, es cuando hay menos apuro.
- `u28` Speaker 01: Queda acordado entonces: todos los lunes a primera hora se detiene la maquinaria para la revisión de niveles.
- `u29` Speaker 02: Yo armo una planilla con el checklist para que la vayan llenando los operadores. La tengo para el viernes.
- `u30` Speaker 01: Ya. Y yo paso al concesionario a comprar los filtros originales, a más tardar el miércoles 15.
- `u31` Speaker 03: ¿Le avisamos a don Patricio o esperamos que vuelva?
- `u32` Speaker 01: Le mando un resumen por WhatsApp yo, no te preocupes.
- `u33` Speaker 02: Ya, entonces estamos. Me voy a ver las vaquillas.
- `u34` Speaker 01: Gracias, nos vemos.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Frecuencia de revisión de tractores | Hacer la revisión completa de los tractores cada 250 horas de uso | superseded |  |  | u06 |
| d02 | Frecuencia de revisión de tractores | Hacer la revisión completa de los tractores cada 200 horas según el manual del fabricante | final |  | d01 | u25 |
| d03 | Compra de filtros | Comprar filtros genéricos en la ferretería del pueblo para abaratar la mantención | rejected |  |  | u11 |
| d04 | Mantención de la cosechadora | Definir si la cosechadora se mantiene con el taller de Talca o en el concesionario | pending | Cuando se tenga la cotización del taller de Talca |  | u16 |
| d05 | Revisión semanal de niveles | Detener la maquinaria todos los lunes a primera hora para revisar niveles | final |  |  | u28 |

## SY065 · Plan de reforestación con la comunidad (2026-07-14)

### Transcripción

- `u01` Speaker 01: Buenas tardes. Gracias por conectarse. La señora Rosa, la presidenta de la junta de vecinos, no pudo, pero me mandó un audio con la opinión de la gente.
- `u02` Speaker 02: Buenísimo. ¿Y Joaquín, el de CONAF?
- `u03` Speaker 01: Tampoco, está en terreno en la cordillera. Así que somos nosotros cuatro.
- `u04` Speaker 03: Ya. Bueno, lo primero es qué vamos a plantar en el cerro, ¿no? Eso define todo lo demás.
- `u05` Speaker 04: Hay gente en la comunidad que quiere eucalipto, porque crece rápido y en cinco años ya se ve verde.
- `u06` Speaker 02: Ay, no. El eucalipto chupa toda el agua, en esa zona ya tienen problemas con los pozos.
- `u07` Speaker 03: Además el fondo con que estamos financiando el proyecto exige especies nativas. No nos van a pagar por eucalipto.
- `u08` Speaker 01: Ya, entonces el eucalipto lo descartamos de plano. Eso no va.
- `u09` Speaker 04: Ok, yo solo transmitía lo que dicen algunos vecinos.
- `u10` Speaker 02: Yo plantaría quillay y peumo. Son nativos, aguantan la sequía y son de esta zona.
- `u11` Speaker 03: Me gustan. Aunque el peumo necesita algo de sombra al principio.
- `u12` Speaker 01: Esperen, no lo cerremos todavía. Quiero escuchar bien el audio de la señora Rosa antes, porque la comunidad tiene que sentir el proyecto como suyo.
- `u13` Speaker 02: Me parece bien, sí.
- `u14` Speaker 04: Entonces veamos la jornada misma. ¿Cuándo la hacemos?
- `u15` Speaker 03: Tiene que ser en invierno, con la tierra húmeda. Fines de julio o principios de agosto a más tardar.
- `u16` Speaker 02: El sábado 1 de agosto es buena opción, no hay nada en la comuna ese día.
- `u17` Speaker 01: Queda fijado entonces: la jornada de plantación es el sábado 1 de agosto a las nueve, partiendo desde la sede de la junta de vecinos.
- `u18` Speaker 03: Yo coordino con la junta de vecinos para que nos presten palas y carretillas, eso lo dejo listo antes del lunes 27.
- `u19` Speaker 04: ¿Y cuántos árboles? Porque si vienen como cincuenta personas...
- `u20` Speaker 02: Con cincuenta personas, unos trescientos se hacen tranquilamente en una mañana. Seis por persona.
- `u21` Speaker 01: Ya, trescientos árboles para la primera jornada. De acuerdo, vamos con esa cantidad.
- `u22` Speaker 04: Yo le pido los trescientos plantines al vivero de CONAF, el viernes lo hago.
- `u23` Speaker 01: Perfecto, tú pides los plantines al vivero el viernes.
- `u24` Speaker 03: Ojo que hay que pedirlos cuando tengamos definidas las especies, eso sí.
- `u25` Speaker 02: Oigan, ¿y los letreros? Algo que diga quién plantó, el fondo, todo eso... habría que ver.
- `u26` Speaker 01: Sí, sí, en algún momento.
- `u27` Speaker 04: Ahora lo que me preocupa es el riego. El primer verano es el que mata a los arbolitos.
- `u28` Speaker 03: Podríamos contratar un camión aljibe que suba una vez por semana de diciembre a marzo.
- `u29` Speaker 02: Eso sale carísimo. Lo averigüé para otro proyecto: casi un millón y medio la temporada. No tenemos esa plata.
- `u30` Speaker 01: No, el camión aljibe queda descartado, se come la mitad del presupuesto.
- `u31` Speaker 04: ¿Me escuchan? Se me congeló la imagen un rato.
- `u32` Speaker 01: Sí, ahora sí. Mientras, escuché el audio de la señora Rosa. Dice que a la gente le gusta el quillay y el peumo, pero que también quieren litre, que hay mucho en el sector y es parte del paisaje.
- `u33` Speaker 02: El litre está bien, es nativo y aguanta harto. Ojo que da alergia a algunas personas al tocarlo.
- `u34` Speaker 01: Les avisamos a los voluntarios que usen guantes. Ya, cerramos: quillay, peumo y litre, que es lo que pide la comunidad.
- `u35` Speaker 03: Perfecto, así ya pueden pedirse los plantines.
- `u36` Speaker 04: Volviendo al riego, ¿entonces qué? ¿Goteo? ¿Que los vecinos rieguen con bidones?
- `u37` Speaker 01: No lo resolvamos hoy, que no sabemos lo suficiente. El riego lo vemos en la próxima reunión, idealmente con Joaquín.
- `u38` Speaker 01: Yo le escribo a Joaquín para invitarlo a la próxima.
- `u39` Speaker 02: Y yo hago el afiche de convocatoria para la jornada, lo tengo el lunes para que lo difunda la junta.
- `u40` Speaker 03: Buena. Oye, qué frío hace, ¿cierto? Estoy con tres chalecos.
- `u41` Speaker 04: Jaja, acá igual. Bueno, ¿algo más?
- `u42` Speaker 01: Creo que no. Gracias a todos, nos vemos en dos semanas.
- `u43` Speaker 02: Gracias, cuídense.
- `u44` Speaker 03: Chao.
- `u45` Speaker 04: Chao, chao.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Especies a plantar | Plantar eucalipto en el cerro por su crecimiento rápido | rejected |  |  | u08 |
| d02 | Especies a plantar | Plantar quillay y peumo como especies nativas resistentes a la sequía | superseded |  |  | u10 |
| d03 | Especies a plantar | Plantar quillay, peumo y litre según lo que pide la comunidad | final |  | d02 | u34 |
| d04 | Jornada de plantación | Realizar la jornada de plantación el sábado 1 de agosto a las nueve desde la sede vecinal | final |  |  | u17 |
| d05 | Cantidad de árboles | Plantar trescientos árboles en la primera jornada de reforestación | final |  |  | u21 |
| d06 | Riego del primer verano | Contratar un camión aljibe semanal de diciembre a marzo para regar los árboles | rejected |  |  | u30 |
| d07 | Riego del primer verano | Definir el sistema de riego de los árboles para el primer verano | pending |  |  | u37 |

## SY066 · Compra de insumos médicos de la clínica (2026-08-06)

### Transcripción

- `u01` Speaker 02: Hola, ¿empezamos? La doctora Inés no va a poder, está en pabellón toda la mañana.
- `u02` Speaker 01: Sí, me avisó. Y Felipe está haciendo el conteo en bodega, después le contamos. Tenemos harto que ver, así que rápido.
- `u03` Speaker 03: Ya. Lo más urgente son los guantes, nos quedan para dos semanas, si es que.
- `u04` Speaker 01: ¿Qué cotizaciones tenemos?
- `u05` Speaker 03: La de MedSur, que es con quien compramos siempre. Nitrilo talla M y L, la caja de cien a cinco mil doscientos. Yo iría con ellos de nuevo.
- `u06` Speaker 01: Ya, MedSur entonces, son confiables.
- `u07` Speaker 02: Ok. Lo otro son las mascarillas N95. Después de lo del invierno pasado yo quiero que tengamos una reserva.
- `u08` Speaker 03: ¿De cuánto? ¿Un mes, dos meses?
- `u09` Speaker 01: Eso dejémoslo abierto por ahora, no sé cuánto espacio tiene Felipe en bodega. Lo retomamos cuando me mande el conteo.
- `u10` Speaker 02: Ya. Entonces el monitor multiparámetro para la sala de procedimientos. Hay uno reacondicionado que sale a la mitad de precio.
- `u11` Speaker 03: ¿Con garantía?
- `u12` Speaker 02: Tres meses nomás, y sin servicio técnico acá en la región.
- `u13` Speaker 01: No, eso no va. Un monitor sin servicio técnico en una sala de procedimientos es un riesgo que no corremos. Descartado el reacondicionado.
- `u14` Speaker 03: Oigan, perdón, me acaba de llegar un correo de Distribuidora Andes. Me mandan los mismos guantes a cuatro mil cuatrocientos la caja, con despacho gratis.
- `u15` Speaker 01: ¿En serio? Eso es como quince por ciento menos. Cambiemos, vamos con Andes para los guantes.
- `u16` Speaker 02: ¿Y la calidad? ¿Tienen registro del ISP?
- `u17` Speaker 03: Sí, viene la resolución adjunta. Es la misma marca, solo distinto distribuidor.
- `u18` Speaker 02: Ah, entonces perfecto, sin problema.
- `u19` Speaker 03: Yo mando la orden de compra a Andes hoy antes de las cinco.
- `u20` Speaker 01: Ya, la orden a Andes sale hoy antes de las cinco y la mandas tú. Bien.
- `u21` Speaker 02: Otra cosa que quiero ordenar: estamos pidiendo insumos todos los días, de a poquito, y se nos va la plata en despachos.
- `u22` Speaker 03: Hagamos un pedido consolidado cada quince días. Los lunes, que es cuando revisamos la bodega.
- `u23` Speaker 01: Queda fijado: pedido consolidado de insumos cada quince días, los lunes. Salvo urgencias, obvio.
- `u24` Speaker 02: Yo hago el inventario completo de mascarillas y desechables el lunes, así partimos el primer pedido con números reales.
- `u25` Speaker 03: Y las batas desechables... habría que ver lo de las batas también, no sé cuántas quedan.
- `u26` Speaker 01: Me llegó el mensaje de Felipe: dice que en la bodega chica caben sin problema dos meses de N95.
- `u27` Speaker 01: Entonces cerramos lo de las mascarillas: reserva permanente de dos meses de N95. ¿De acuerdo?
- `u28` Speaker 02: De acuerdo, totalmente.
- `u29` Speaker 03: Y el autoclave. El que tenemos ya tiene doce años, falla una vez al mes. Hay que comprar uno nuevo, cuesta como ocho millones.
- `u30` Speaker 01: Estoy de acuerdo en que hay que cambiarlo, pero una compra así la tiene que aprobar el directorio. Queda pendiente hasta que aprueben el presupuesto de inversión.
- `u31` Speaker 01: Yo preparo la presentación del autoclave para la sesión del directorio del jueves 20.
- `u32` Speaker 02: Perfecto. Gracias, me voy a la ronda.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Proveedor de guantes | Comprar los guantes de nitrilo a MedSur a cinco mil doscientos la caja | superseded |  |  | u05 |
| d02 | Proveedor de guantes | Comprar los guantes de nitrilo a Distribuidora Andes a cuatro mil cuatrocientos la caja con despacho gratis | final |  | d01 | u15 |
| d03 | Monitor multiparámetro | Comprar un monitor multiparámetro reacondicionado para la sala de procedimientos | rejected |  |  | u13 |
| d04 | Frecuencia de pedidos | Hacer un pedido consolidado de insumos cada quince días, los lunes, salvo urgencias | final |  |  | u23 |
| d05 | Reserva de mascarillas | Mantener una reserva permanente de dos meses de mascarillas N95 en la bodega chica | final |  |  | u27 |
| d06 | Reemplazo del autoclave | Comprar un autoclave nuevo de cerca de ocho millones para reemplazar el actual | pending | Hasta que el directorio apruebe el presupuesto de inversión |  | u30 |

## SY075 · Política de uso de inteligencia artificial (2026-07-14)

### Transcripción

- `u01` Speaker 01: Bueno, partamos. Hoy la idea es dejar lista la primera versión de la política de inteligencia artificial para presentársela a don Mario.
- `u02` Speaker 02: Francisca no pudo venir, pero me dejó sus observaciones legales, las voy comentando.
- `u03` Speaker 03: Ok. Yo tengo una duda de partida: ¿la política aplica también a los contratistas?
- `u04` Speaker 01: Sí, a todos los que usen equipos de la empresa. Ya, primero lo grande: qué herramientas se pueden usar.
- `u05` Speaker 04: Mi postura, y la de informática, es prohibir todas las herramientas de IA externas hasta tener todo claro. Cero riesgo.
- `u06` Speaker 05: Pero eso es tapar el sol con un dedo. La gente ya las usa desde el celular.
- `u07` Speaker 03: Es verdad, en mi área todos usan algo para redactar correos.
- `u08` Speaker 05: Yo permitiría las versiones gratuitas, pero con la regla de no poner nada confidencial.
- `u09` Speaker 02: Francisca dice acá que las versiones gratuitas pueden usar lo que uno escribe para entrenar los modelos. Eso es un problema legal.
- `u10` Speaker 04: Exacto, por eso yo decía prohibir.
- `u11` Speaker 01: Esperen, déjenme contarles lo de la cotización antes.
- `u12` Speaker 03: Perdón, ¿se cortó Speaker 01?
- `u13` Speaker 01: No, no, aquí estoy. Les decía: nos cotizaron una licencia corporativa, con un contrato que garantiza que los datos no se usan para entrenar.
- `u14` Speaker 02: Eso le resuelve el problema a Francisca, me imagino.
- `u15` Speaker 05: Y es más realista que prohibir todo.
- `u16` Speaker 04: Ya, si los datos quedan protegidos por contrato, me sumo.
- `u17` Speaker 01: Entonces vamos con la licencia corporativa como única herramienta autorizada, y las gratuitas quedan fuera.
- `u18` Speaker 03: Bien. ¿Y sobre los datos de clientes qué ponemos?
- `u19` Speaker 02: Francisca es tajante: ningún dato personal de clientes en ninguna herramienta de IA, ni siquiera en la corporativa, por la ley de protección de datos.
- `u20` Speaker 05: Me parece razonable.
- `u21` Speaker 01: Ya, queda fijado: está prohibido ingresar datos personales de clientes en cualquier herramienta de IA.
- `u22` Speaker 02: Yo redacto ese artículo con la referencia a la ley y se lo mando a Francisca para revisión el viernes.
- `u23` Speaker 04: Ok. Ahora, la capacitación. ¿Es obligatoria antes de dar acceso?
- `u24` Speaker 03: Yo diría que sí, pero no sé cuánto dura ni quién la hace.
- `u25` Speaker 01: Por ahora no cerremos esto, primero veo si el proveedor de la licencia incluye capacitación.
- `u26` Speaker 05: Otra cosa que planteó un jefe de área: que cada uso de IA lo apruebe el jefe directo.
- `u27` Speaker 04: Eso es inviable. Serían cientos de aprobaciones diarias.
- `u28` Speaker 03: Y nadie lo cumpliría.
- `u29` Speaker 01: No, eso queda rechazado. Lo de la aprobación caso a caso no va.
- `u30` Speaker 02: Oigan, ¿alguien sabe si el estacionamiento sigue cerrado por la pintura?
- `u31` Speaker 05: Hasta el jueves, me dijeron.
- `u32` Speaker 03: ¿Y el uso de IA en selección de personal? Recursos humanos quería usarla para filtrar currículums.
- `u33` Speaker 02: Ahí Francisca tiene dudas por el riesgo de discriminación. Dice que necesita estudiarlo.
- `u34` Speaker 01: Ese tema lo dejamos para la próxima reunión, no alcanzamos a verlo bien hoy.
- `u35` Speaker 04: Habría que ver lo de los otros sistemas también, en algún momento.
- `u36` Speaker 01: Ah, me respondió el proveedor: la licencia incluye un curso de dos horas, online, sin costo.
- `u37` Speaker 05: Perfecto, entonces que sea obligatorio.
- `u38` Speaker 01: Sí, acordado: curso obligatorio de dos horas antes de activar la cuenta de cada persona.
- `u39` Speaker 04: Yo coordino con el proveedor las fechas del curso para la primera semana de agosto.
- `u40` Speaker 03: O sea, Speaker 04 cuadra con el proveedor las fechas del curso para la primera semana de agosto.
- `u41` Speaker 01: Eso. Yo armo el documento consolidado para don Mario. Gracias, buen día.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Herramientas de IA autorizadas | Prohibir el uso de todas las herramientas de IA generativa externas en la empresa | superseded |  |  | u05 |
| d02 | Herramientas de IA autorizadas | Permitir las versiones gratuitas de IA sin ingresar información confidencial | superseded |  | d01 | u08 |
| d03 | Herramientas de IA autorizadas | Autorizar solo la licencia corporativa de IA, cuyo contrato protege los datos, y excluir las gratuitas | final |  | d02 | u17 |
| d04 | Datos de clientes | Prohibir ingresar datos personales de clientes en cualquier herramienta de IA | final |  |  | u21 |
| d05 | Capacitación obligatoria | Exigir un curso online de dos horas antes de activar la cuenta de IA de cada persona | final |  |  | u38 |
| d06 | Aprobación de cada uso | Exigir aprobación del jefe directo para cada uso de herramientas de IA | rejected |  |  | u29 |
| d07 | IA en selección de personal | Usar IA para filtrar currículums en los procesos de selección de personal | pending |  |  | u34 |

## SY085 · Comité del festival gastronómico (2026-07-08)

### Transcripción

- `u01` Speaker 01: Ya, buenas tardes, empecemos que estamos justos de tiempo. Francisca no viene, tiene concejo, y don Lucho me dijo que confía en lo que decidamos.
- `u02` Speaker 03: Típico don Lucho. Buenas tardes.
- `u03` Speaker 02: Hola a todos. ¿Vieron el partido anoche? Qué manera de sufrir.
- `u04` Speaker 04: No me hables, me acosté a las dos de la mañana.
- `u05` Speaker 05: Hola, hola, perdón, recién me desocupo. ¿Ya partieron?
- `u06` Speaker 01: Recién. Mira, yo partiría con el lugar: la idea original era hacerlo en la Plaza de Armas, que es lo más céntrico.
- `u07` Speaker 03: La plaza es linda, pero no sé cuántos puestos caben. ¿Treinta?
- `u08` Speaker 01: Más o menos. Bueno, sigamos con la fecha mientras, que eso apura por los proveedores.
- `u09` Speaker 04: Yo propongo el fin de semana antes del dieciocho, el 12 y 13 de septiembre. La gente anda con ganas de salir.
- `u10` Speaker 01: Sí, todos de acuerdo, ¿no? Ya, queda fijado: el festival es el sábado 12 y domingo 13 de septiembre.
- `u11` Speaker 04: Entonces yo reservo los toldos con el proveedor para esas fechas. Lo llamo mañana sin falta, porque en septiembre se agotan.
- `u12` Speaker 05: Ojo que los toldos los reservamos nosotros, no don Lucho, ¿cierto?
- `u13` Speaker 04: Nosotros, sí.
- `u14` Speaker 02: ¿Y la entrada? ¿Cobramos o es liberada? Porque si cobramos tenemos que poner reja y boletería.
- `u15` Speaker 03: Por ahora no cerremos esto, depende mucho del lugar. En la plaza es imposible cobrar entrada.
- `u16` Speaker 02: Ya, justo. Lo dejamos para después.
- `u17` Speaker 05: Otra cosa: los locatarios preguntan si se va a poder vender cerveza artesanal y vino.
- `u18` Speaker 01: Francisca ya me dijo que el municipio no da permiso de alcohol en eventos con niños, y este es familiar.
- `u19` Speaker 03: Y nos complica con la seguridad también.
- `u20` Speaker 01: Entonces no, queda rechazada la venta de alcohol en el festival.
- `u21` Speaker 05: Ok, les aviso a los cerveceros. Se van a enojar, pero bueno.
- `u22` Speaker 04: Lo de la seguridad hay que conversarlo en algún momento, eso sí.
- `u23` Speaker 02: Sí. Yo hago la convocatoria para los locatarios, con las bases y el formulario. Sale el lunes.
- `u24` Speaker 03: Volviendo al lugar, estuve mirando y en la plaza no caben más de treinta puestos y no hay dónde estacionar. ¿Y la explanada del estadio?
- `u25` Speaker 05: La explanada tiene luz, baños cerca y caben como sesenta puestos. Y es cerrada, se puede controlar la entrada.
- `u26` Speaker 02: Además ahí no molestamos a los vecinos del centro, que siempre reclaman.
- `u27` Speaker 01: Ya, me convencieron. Mejor movámoslo a la explanada del estadio.
- `u28` Speaker 03: Buena. ¿Y el escenario para la música? Los grupos folclóricos ya están preguntando.
- `u29` Speaker 04: Arrendar uno sale como un millón y medio por los dos días. Francisca había dicho que el municipio tenía uno.
- `u30` Speaker 01: Eso queda pendiente hasta que Francisca confirme si el municipio nos presta el escenario. No arriendo nada antes.
- `u31` Speaker 05: Ok. Oigan, ¿y los baños? La explanada tiene, pero para tanta gente no alcanzan.
- `u32` Speaker 03: Yo cotizo los baños químicos. Para el viernes les tengo un par de cotizaciones.
- `u33` Speaker 02: Perfecto. Se me cortó un poco, ¿dijiste el viernes?
- `u34` Speaker 03: El viernes, sí.
- `u35` Speaker 05: Y retomando la entrada, ahora que es en la explanada sí se puede cobrar.
- `u36` Speaker 04: Algo simbólico, para cubrir los toldos. Dos lucas, y los niños gratis.
- `u37` Speaker 02: Dos mil está bien, nadie se va a quejar por eso.
- `u38` Speaker 01: Ya, cerramos eso: entrada de dos mil pesos para adultos y gratis para los menores de doce.
- `u39` Speaker 05: Entonces, para que quede claro: la convocatoria a locatarios la saca Speaker 02 el lunes, ¿cierto?
- `u40` Speaker 02: El lunes, sí, con la explanada como lugar.
- `u41` Speaker 03: Y que diga lo del alcohol, para que nadie postule con eso.
- `u42` Speaker 02: Sí, lo pongo en las bases.
- `u43` Speaker 04: ¿Nos juntamos de nuevo la otra semana?
- `u44` Speaker 01: Sí, coordinamos por el grupo. Gracias a todos.
- `u45` Speaker 05: Chao, gracias.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Lugar del festival | Realizar el festival gastronómico en la Plaza de Armas por ser lo más céntrico | superseded |  |  | u06 |
| d02 | Fecha del festival | Realizar el festival el sábado 12 y domingo 13 de septiembre | final |  |  | u10 |
| d03 | Venta de alcohol | Permitir la venta de cerveza artesanal y vino en el festival | rejected |  |  | u20 |
| d04 | Lugar del festival | Trasladar el festival gastronómico a la explanada del estadio | final |  | d01 | u27 |
| d05 | Escenario para música en vivo | Usar el escenario del municipio para la música en vivo en lugar de arrendar uno | pending | Hasta que Francisca confirme si el municipio presta el escenario |  | u30 |
| d06 | Precio de la entrada | Cobrar dos mil pesos de entrada a adultos y dejar gratis a menores de doce | final |  |  | u38 |

## SY089 · Rutas enológicas temporada de verano (2026-11-03)

### Transcripción

- `u01` Speaker 01: Hola, ¿cómo están? Catalina está guiando un grupo de brasileños en el valle, así que estamos los tres.
- `u02` Speaker 02: Hola. Sí, me mandó una foto, estaban en la bodega de barricas. Envidia.
- `u03` Speaker 03: Hola, hola. Yo estoy en el auto, así que si hay ruido es eso. Estacionado, eso sí.
- `u04` Speaker 01: Ya, tranquilo. La idea es dejar armada la ruta nueva para la temporada de verano: cuántas viñas, cómo movemos a la gente y qué más ofrecemos.
- `u05` Speaker 02: Las agencias están pidiendo cerrar programa antes de diciembre, para venderlo en enero.
- `u06` Speaker 01: Exacto, por eso el apuro.
- `u07` Speaker 03: ¿Partimos por las viñas? Es lo que más define todo.
- `u08` Speaker 02: Yo haría tres viñas en el día: la grande del inicio del valle, la orgánica y la familiar de arriba. Es lo que hacen los de la competencia.
- `u09` Speaker 01: Tres es harto, eh. Con las distancias, la gente termina corriendo y tomando a la rápida.
- `u10` Speaker 03: Por ahora no cerremos esto, quiero que veamos los tiempos de traslado reales. El año pasado nos pillamos con eso.
- `u11` Speaker 01: Ok, lo retomamos. Hablemos del transporte mientras.
- `u12` Speaker 02: Lo más cómodo es la van de don Arturo, de quince pasajeros, con chofer. El problema es que pidió doscientos mil por día.
- `u13` Speaker 03: Doscientos es mucho. El año pasado eran ciento cincuenta.
- `u14` Speaker 01: Igual es el único con permiso de turismo en la zona. Y la gente lo conoce, es simpático.
- `u15` Speaker 02: Sí, los turistas lo aman, les cuenta la historia del valle entero.
- `u16` Speaker 01: Ya. Queda fijado: el transporte lo hace la van de don Arturo, siempre que nos deje la tarifa en ciento cincuenta mil diarios.
- `u17` Speaker 01: Yo lo llamo el jueves para negociarle la tarifa, que esta semana anda en la vendimia de otro lado... bueno, en la poda, en realidad.
- `u18` Speaker 03: Jaja, en noviembre no hay vendimia, sí.
- `u19` Speaker 02: Oigan, una idea distinta: una versión en bicicleta, de viña en viña. A los extranjeros les encanta.
- `u20` Speaker 03: ¿Por la ruta principal? No tiene berma y pasan los camiones de la fruta a toda velocidad.
- `u21` Speaker 01: Y después de tres degustaciones, en bicicleta... no. Eso no va, lo de la bicicleta queda descartado.
- `u22` Speaker 02: Ya, fue un sueño bonito.
- `u23` Speaker 03: Lo del merchandising, las copas con logo y todo eso, después vemos.
- `u24` Speaker 01: Sí, no es prioridad. Volvamos a las viñas.
- `u25` Speaker 03: Hice la cuenta con el mapa. De la grande a la familiar de arriba son cincuenta minutos de camino de tierra. Con tres viñas el día no da.
- `u26` Speaker 03: Yo haría dos: la orgánica en la mañana y la familiar después, con almuerzo campestre ahí mismo. Más tranquilo, más experiencia.
- `u27` Speaker 02: Con almuerzo incluido se puede cobrar más, además. Me convence.
- `u28` Speaker 01: Ya, vamos con lo de Speaker 03 entonces: dos viñas, la orgánica y la familiar, con almuerzo campestre en la segunda.
- `u29` Speaker 02: Perfecto. Y para el guion de la visita, yo le pido a Catalina que lo arme, que ella conoce a los enólogos. Para el lunes se lo pido.
- `u30` Speaker 03: ¿Me repites? Pasó un camión justo.
- `u31` Speaker 01: Que Speaker 02 le pide a Catalina el guion de la visita para el lunes.
- `u32` Speaker 03: Ah, ya. Buenísimo.
- `u33` Speaker 02: Otra cosa: el hotel boutique de la plaza nos ofreció armar un paquete con alojamiento, para los que vienen de Santiago.
- `u34` Speaker 01: Interesante, pero no sé si queremos meternos en alojamiento esta temporada. Es otra operación.
- `u35` Speaker 03: Podríamos partir con pocos cupos, para probar.
- `u36` Speaker 01: Lo del hotel dejémoslo abierto, no hay apuro. No lo decidamos hoy.
- `u37` Speaker 02: Ok. ¿Y la página web? Hay que subir la ruta nueva antes de que las agencias pregunten.
- `u38` Speaker 03: Yo armo la ficha de la ruta para la web, con fotos y el itinerario. Para el viernes.
- `u39` Speaker 01: Buena. Pon las fotos que sacó Catalina el año pasado en la viña familiar, son las mejores.
- `u40` Speaker 03: Dale, se las pido.
- `u41` Speaker 02: Me están llamando de una agencia justo. ¿Terminamos?
- `u42` Speaker 01: Sí, terminamos. Contesta nomás.
- `u43` Speaker 03: Chao, buena semana.
- `u44` Speaker 01: Chao, gracias a los dos.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Viñas de la ruta | Visitar tres viñas en el día: la grande, la orgánica y la familiar | superseded |  |  | u08 |
| d02 | Transporte de los turistas | Contratar la van con chofer de don Arturo para el transporte de la ruta | final | Si don Arturo deja la tarifa en ciento cincuenta mil pesos diarios |  | u16 |
| d03 | Ruta en bicicleta | Ofrecer una versión de la ruta en bicicleta de viña en viña | rejected |  |  | u21 |
| d04 | Viñas de la ruta | Visitar dos viñas, la orgánica y la familiar, con almuerzo campestre en la segunda | final |  | d01 | u28 |
| d05 | Paquete con alojamiento | Armar un paquete con alojamiento junto al hotel boutique de la plaza | pending |  |  | u36 |

## SY090 · Preparación del retiro estratégico 2027 (2026-12-02)

### Transcripción

- `u01` Speaker 01: Buenos días. Sebastián me pidió que organizáramos el retiro sin él, está de viaje con el directorio hasta el lunes. Y Pilar sigue con licencia.
- `u02` Speaker 03: Buenos días. ¿Cómo sigue Pilar?
- `u03` Speaker 01: Mejor, vuelve la otra semana parece.
- `u04` Speaker 02: Qué bueno. Ya, ¿qué tenemos que definir?
- `u05` Speaker 01: Fecha, lugar, quiénes van y el formato. Sebastián quiere que sea en enero, antes de que la gente se vaya de vacaciones.
- `u06` Speaker 04: Para el lugar, yo había pensado en un hotel en Viña del Mar. Tiene salones, está cerca y en enero hay playa.
- `u07` Speaker 02: En enero Viña está lleno de turistas, va a estar carísimo. Pero bueno, es una opción.
- `u08` Speaker 03: ¿Y la fecha? Yo pensaba la segunda semana de enero.
- `u09` Speaker 02: Por ahora no cerremos esto de la fecha. Tengo que cruzarla con el cierre contable, no vaya a ser que choque.
- `u10` Speaker 01: Ya, lo retomamos. Mientras, formato. ¿Traemos un facilitador externo? Sebastián mencionó una consultora.
- `u11` Speaker 04: Pedí precio la vez pasada: cuatro millones y medio por dos días. Y la última vez la evaluación fue malísima.
- `u12` Speaker 03: Sí, la gente encontró que eran puras dinámicas sin contenido.
- `u13` Speaker 01: Ya, entonces no. Queda rechazado lo del facilitador externo.
- `u14` Speaker 02: Lo de la agenda de contenidos, habría que ver, igual.
- `u15` Speaker 04: Sí, en algún momento. ¿Y quiénes van? ¿Solo gerentes o también las jefaturas intermedias?
- `u16` Speaker 03: Yo incluiría a las jefaturas. Son las que después bajan el plan a los equipos.
- `u17` Speaker 01: Eso lo vemos la próxima semana, hoy no lo vamos a resolver.
- `u18` Speaker 02: Ya, revisé el calendario contable. El cierre es el día ocho, así que el 14 y 15 no chocan con nada.
- `u19` Speaker 03: Jueves 14 y viernes 15. Me sirve.
- `u20` Speaker 01: Perfecto. Queda fijado: el retiro es el jueves 14 y viernes 15 de enero.
- `u21` Speaker 02: Ya, yo mando la invitación al calendario de todos los gerentes. Hoy mismo, antes de que se llenen las agendas.
- `u22` Speaker 04: Volviendo al lugar, estuve pensando lo de Viña. Si es un retiro, mejor algo sin distracciones.
- `u23` Speaker 03: Hay unas cabañas en el Cajón del Maipo con sala de reuniones. Fuimos con el equipo de ventas, es tranquilo y está a una hora y media.
- `u24` Speaker 02: Y sale como la mitad que un hotel en Viña en enero.
- `u25` Speaker 01: Ya, cambiemos a las cabañas del Cajón del Maipo, entonces. Me gusta más.
- `u26` Speaker 04: Ok, sin problema, retiro mi hotel.
- `u27` Speaker 03: Yo cotizo las cabañas y el bus de traslado desde la oficina. El viernes les tengo los números.
- `u28` Speaker 02: Perdón, se me congeló. ¿Quedó lo de las cabañas?
- `u29` Speaker 04: Sí, quedó. Y Speaker 03 trae la cotización de las cabañas y del bus el viernes.
- `u30` Speaker 03: Eso, el viernes.
- `u31` Speaker 02: ¿Y alguna actividad de integración? Tipo canopy o una caminata, algo para el segundo día.
- `u32` Speaker 04: El canopy del Cajón es entretenido, como treinta lucas por persona.
- `u33` Speaker 01: Eso queda pendiente hasta saber cuánto presupuesto nos queda después de pagar las cabañas. No me quiero pasar.
- `u34` Speaker 03: Lógico, primero los números.
- `u35` Speaker 01: Y yo le pregunto a Sebastián lo de las jefaturas el lunes, apenas llegue.
- `u36` Speaker 04: Ok. ¿Alguien sabe si las cabañas tienen buena señal? Para las presentaciones.
- `u37` Speaker 03: Tienen wifi, no rapidísimo, pero sirve.
- `u38` Speaker 02: Bueno, mejor, así nadie se pone a revisar correos.
- `u39` Speaker 01: Jaja, exacto. Listo, gracias a todos.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Lugar del retiro | Realizar el retiro en un hotel de Viña del Mar con salones | superseded |  |  | u06 |
| d02 | Facilitador externo | Contratar una consultora externa para facilitar los dos días del retiro | rejected |  |  | u13 |
| d03 | Participación de jefaturas intermedias | Incluir a las jefaturas intermedias en el retiro además de los gerentes | pending |  |  | u17 |
| d04 | Fecha del retiro | Realizar el retiro el jueves 14 y viernes 15 de enero | final |  |  | u20 |
| d05 | Lugar del retiro | Realizar el retiro en las cabañas con sala de reuniones del Cajón del Maipo | final |  | d01 | u25 |
| d06 | Actividad de integración | Hacer una actividad de integración como canopy el segundo día del retiro | pending | Hasta saber cuánto presupuesto queda después de pagar las cabañas |  | u33 |

## SY092 · Sistema de reservas del hostal (2026-06-03)

### Transcripción

- `u01` Speaker 01: Ya, ¿me escuchan bien? Hay un eco raro.
- `u02` Speaker 03: Ahí, ahí, era mi parlante. Ahora sí.
- `u03` Speaker 01: Bueno, la idea es salir hoy con el sistema de reservas elegido, porque en julio llegan los grupos de vacaciones de invierno y el cuaderno ya no da más.
- `u04` Speaker 02: De verdad. La semana pasada casi le damos la misma pieza a dos parejas. La Javiera lo pilló de pura suerte.
- `u05` Speaker 03: Yo estuve mirando dos opciones. HostaPro, que es la más completa, tiene channel manager, reportes, todo. Y ReservaFácil, que es más simple.
- `u06` Speaker 01: ¿Y cuánto sale el HostaPro?
- `u07` Speaker 03: Cuarenta y cinco dólares al mes. Yo diría que nos vayamos con ese, por todas las funciones que trae.
- `u08` Speaker 02: Uf, pero está casi todo en inglés, ¿o no? Yo lo vi en tu notebook y no entendí nada.
- `u09` Speaker 03: Tiene español, pero a medias, sí.
- `u10` Speaker 01: Mmm. Y cuarenta y cinco dólares para un hostal de nueve piezas... habría que ver.
- `u11` Speaker 02: ¿Y el otro, el ReservaFácil?
- `u12` Speaker 03: Ese es chileno, todo en español, dieciocho mil pesos mensuales. Tiene calendario, cobros y avisos por WhatsApp. No tiene tantos reportes, eso sí.
- `u13` Speaker 02: A mí me sirve más ese. Yo lo voy a usar todo el día, no don Hernán.
- `u14` Speaker 01: Sí, para lo que somos basta y sobra. Queda fijado entonces: nos cambiamos a ReservaFácil, el plan de dieciocho mil.
- `u15` Speaker 03: Ya, yo hago la cuenta y paso todas las reservas del cuaderno al sistema. Lo tengo hasta el lunes, más o menos.
- `u16` Speaker 01: Ya. Y lo de Booking, ¿se puede conectar?
- `u17` Speaker 03: Sí, tiene integración, pero Booking cobra una comisión aparte por la conexión y no sé cuánto es. Hay que preguntar.
- `u18` Speaker 02: Si es mucho, no vale la pena. La mitad de los pasajeros llega por Instagram igual.
- `u19` Speaker 01: Dejémoslo pendiente hasta saber cuánto cobran de comisión. No conectemos nada todavía.
- `u20` Speaker 02: Otra cosa: yo propongo que pidamos un treinta por ciento de anticipo al confirmar, como hacen los hostales de Valparaíso. Así no nos dejan plantados.
- `u21` Speaker 01: No, eso no va. Los mochileros reservan a última hora y se nos van a otro lado si les pedimos plata antes. Descartado.
- `u22` Speaker 02: Ya, bueno, era una idea nomás.
- `u23` Speaker 03: ¿Y qué hacemos con la capacitación? Para que la Javiera y tú aprendan a usarlo bien.
- `u24` Speaker 01: Mmm, por ahora no cerremos esto, que no sé qué turnos tiene la Javiera la otra semana.
- `u25` Speaker 02: Yo además quería proponer que sigamos anotando todo en la planilla Excel en paralelo, al menos el primer mes, por si el sistema se cae.
- `u26` Speaker 03: Pero eso es doble trabajo y al final nadie sabe cuál está bien. Así fue justamente como pasó lo de las dos parejas.
- `u27` Speaker 01: Tiene razón. Lo de la planilla en paralelo lo descartamos; el sistema guarda respaldo solo.
- `u28` Speaker 02: Ya. Ah, y me escribió la Javiera recién: dice que el sábado 13 en la mañana está libre.
- `u29` Speaker 01: Perfecto, entonces hagamos la capacitación online el sábado 13 de junio a las diez de la mañana, los tres más la Javiera.
- `u30` Speaker 03: Yo mando el link de la videollamada el viernes 12 en la tarde, el día antes.
- `u31` Speaker 02: Ya, tú mandas el link el viernes 12 en la tarde. Anotado.
- `u32` Speaker 01: Listo. Yo le aviso a don Hernán lo del pago mensual para que lo considere en la contabilidad. Chao, chiquillos.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Software de reservas | Contratar el sistema HostaPro a cuarenta y cinco dólares mensuales por sus funciones completas | superseded |  |  | u07 |
| d02 | Software de reservas | Contratar el sistema ReservaFácil en su plan de dieciocho mil pesos mensuales | final |  | d01 | u14 |
| d03 | Integración con Booking | Conectar el sistema de reservas con Booking mediante su integración de canal | pending | Hasta conocer la comisión que cobra Booking por la conexión |  | u19 |
| d04 | Pago anticipado | Cobrar un treinta por ciento de anticipo al confirmar cada reserva | rejected |  |  | u21 |
| d05 | Respaldo en planilla Excel | Mantener la planilla Excel en paralelo durante el primer mes como respaldo | rejected |  |  | u27 |
| d06 | Capacitación del personal | Realizar la capacitación online el sábado 13 de junio a las diez de la mañana | final |  |  | u29 |

## SY098 · Revisión del presupuesto del club deportivo (2026-11-17)

### Transcripción

- `u01` Speaker 02: Ya, tengo la planilla abierta. ¿Partimos, presidente?
- `u02` Speaker 01: Sí, partamos. Doña Rosa no pudo venir, está con su nieto enfermo, así que yo tomo notas. El tema es el presupuesto del próximo año.
- `u03` Speaker 02: Bueno, la situación: este año cerramos con un déficit de novecientos mil. La luz de la cancha nos mató.
- `u04` Speaker 03: ¿Novecientos? Pucha.
- `u05` Speaker 02: Por eso propongo subir la cuota social de diez mil a quince mil mensuales.
- `u06` Speaker 03: ¿Quince? Se nos va la mitad de los socios. Hay familias con tres niños en el club.
- `u07` Speaker 01: Es mucho salto de una. No, quince mil no va. Lo rechazamos.
- `u08` Speaker 02: Ya, pero algo hay que subir.
- `u09` Speaker 03: ¿Doce mil? Es un veinte por ciento, se puede explicar con lo de la luz.
- `u10` Speaker 01: Doce mil me parece razonable. Aprobado, pero tiene que ratificarlo la asamblea de socios, como dicen los estatutos.
- `u11` Speaker 02: La asamblea es el sábado 28, ahí lo presentamos.
- `u12` Speaker 01: Eso. Ahora, los camarines. Ya no dan más, la ducha de visitas está mala hace meses.
- `u13` Speaker 03: El maestro cotizó un millón ochocientos, con cerámica y todo.
- `u14` Speaker 02: Tenemos dos millones y medio en el fondo de reserva. Se puede sacar de ahí.
- `u15` Speaker 01: Queda acordado: reparamos los camarines con un millón ochocientos del fondo de reserva.
- `u16` Speaker 03: Yo llamo al maestro mañana para que parta la primera semana de diciembre.
- `u17` Speaker 02: Y que nos dé boleta, por favor, que la rendición del año pasado fue un desastre.
- `u18` Speaker 03: Ahora, lo de las camisetas nuevas para las series infantiles. Tengo una cotización de cuatrocientos mil.
- `u19` Speaker 02: ¿Una sola cotización? Para el fondo del municipio piden tres.
- `u20` Speaker 01: Habría que ver si el municipio las financia, igual.
- `u21` Speaker 03: Puede ser.
- `u22` Speaker 01: Ya, lo de las camisetas lo vemos la próxima semana, no lo decidamos hoy.
- `u23` Speaker 03: Yo consigo otras dos cotizaciones antes del viernes.
- `u24` Speaker 02: Entonces quedamos en que tú traes las dos cotizaciones el viernes.
- `u25` Speaker 03: Lo otro: el profe Iván quiere llevar a la serie sub-14 al torneo de Temuco en enero. Son como un millón doscientos entre bus y alojamiento.
- `u26` Speaker 02: Con el déficit que tenemos, imposible. Ni con rifa.
- `u27` Speaker 01: Me duele, pero el viaje a Temuco queda descartado este año.
- `u28` Speaker 03: Se va a enojar el profe Iván. Bueno, yo hablo con él y le explico.
- `u29` Speaker 02: Y lo del sueldo del profe, que pidió reajuste.
- `u30` Speaker 01: Por ahora no cerremos esto. Quiero ver cómo queda la caja con la cuota nueva.
- `u31` Speaker 02: Pero si ya lo tengo calculado: con doce mil y los socios actuales entran trescientos mil más al mes. Un diez por ciento al profe son cuarenta mil.
- `u32` Speaker 03: Es justo, lleva seis años sin reajuste.
- `u33` Speaker 01: Ya, con esos números sí. Le subimos un diez por ciento al profe Iván desde enero.
- `u34` Speaker 02: Perfecto, lo dejo cargado en la planilla. Nos vemos el sábado en la asamblea.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Cuota social | Subir la cuota social de diez mil a quince mil pesos mensuales | rejected |  |  | u07 |
| d02 | Cuota social | Subir la cuota social a doce mil pesos mensuales | final | Si la asamblea de socios lo ratifica |  | u10 |
| d03 | Reparación de camarines | Reparar los camarines con un millón ochocientos mil pesos del fondo de reserva | final |  |  | u15 |
| d04 | Camisetas de las series infantiles | Comprar camisetas nuevas para las series infantiles por cuatrocientos mil pesos | pending |  |  | u22 |
| d05 | Viaje al torneo de Temuco | Financiar el viaje de la serie sub-14 al torneo de Temuco en enero | rejected |  |  | u27 |
| d06 | Sueldo del entrenador | Reajustar en un diez por ciento el sueldo del profe Iván desde enero | final |  |  | u33 |

## SY099 · Mejora de la cadena de frío (2026-09-02)

### Transcripción

- `u01` Speaker 01: Buenos días. Hoy es urgente, después del reclamo del supermercado por las leches que llegaron calientes.
- `u02` Speaker 04: Fueron tres pallets devueltos. Y el cliente pidió un informe de la cadena de frío completa.
- `u03` Speaker 02: En bodega la cámara estaba bien, yo tengo los registros. El problema fue en el camión.
- `u04` Speaker 03: El camión salió a las diez y quedó dos horas detenido en un taco en la Ruta 68. Con la puerta del termo que cierra mal, encima.
- `u05` Speaker 01: Ya, vamos por partes. Primero, cómo registramos la temperatura en ruta, porque hoy no tenemos nada.
- `u06` Speaker 03: Lo más barato es que los choferes anoten la temperatura del termómetro cada dos horas en una planilla.
- `u07` Speaker 04: Eso no lo acepta ninguna auditoría. Los choferes van a anotar cuatro grados siempre, aunque esté en doce.
- `u08` Speaker 02: Jaja, es verdad, así pasaba con los registros de bodega antes.
- `u09` Speaker 04: Lo correcto son data loggers. Registran solos cada cinco minutos y se descargan por USB al llegar.
- `u10` Speaker 03: ¿Y cuánto cuestan?
- `u11` Speaker 04: Como sesenta mil cada uno. Para doce camiones, setecientos veinte mil.
- `u12` Speaker 01: Es nada al lado de tres pallets devueltos. Olvidemos la planilla: ponemos data loggers en los doce camiones.
- `u13` Speaker 04: Yo los cotizo con Sebastián y con otro proveedor, para el viernes.
- `u14` Speaker 01: Ahora el rango. ¿Qué temperatura exigimos en los camiones?
- `u15` Speaker 04: Para lácteos y cecinas, entre dos y ocho grados, como dice la norma.
- `u16` Speaker 02: Y los congelados van en otro camión, a menos dieciocho, eso ya funciona bien.
- `u17` Speaker 01: Ya. Queda fijado: los camiones refrigerados de lácteos y cecinas operan entre dos y ocho grados.
- `u18` Speaker 03: Yo hago revisar los equipos de frío y el sello de las puertas de los termos antes del miércoles 9, partiendo por el camión del reclamo.
- `u19` Speaker 02: Perdón, ¿me escuchan? Se me fue la señal en la bodega.
- `u20` Speaker 01: Sí, ahora sí. Siga.
- `u21` Speaker 02: Decía que quizás deberíamos cambiar de proveedor de camiones. Los de Transportes del Sur siempre tienen problemas con los termos.
- `u22` Speaker 03: Pero el contrato vence en marzo y la multa por salir antes es enorme. Además, los otros dos que probamos fallaron más.
- `u23` Speaker 01: No, cambiar de proveedor ahora no va. Lo descartamos y les exigimos que cumplan la mantención.
- `u24` Speaker 04: Y la mantención, ¿cada cuánto? Ahora es cuando se echa a perder algo.
- `u25` Speaker 03: Yo propondría mensual, pero hay que leer bien qué cubre el contrato.
- `u26` Speaker 02: Habría que ver también lo de los pallets de madera, que algunos llegan húmedos.
- `u27` Speaker 01: Sí, sí, habría que ver. Pero volvamos a la mantención.
- `u28` Speaker 04: Yo diría que mensual, sí, con registro firmado por el técnico.
- `u29` Speaker 01: Ya, la frecuencia de mantención queda pendiente, la retomamos en la próxima reunión.
- `u30` Speaker 02: Lo otro es la cámara de frío. Yo pedí una segunda cámara para bodega, porque en diciembre no damos abasto.
- `u31` Speaker 01: ¿Cuánto sale eso?
- `u32` Speaker 02: Unos dieciocho millones, instalada.
- `u33` Speaker 01: No, dieciocho millones este año no hay cómo. La segunda cámara queda rechazada.
- `u34` Speaker 02: Ya, lo entiendo. Me las arreglo con turnos.
- `u35` Speaker 03: Falta el horario de carga. Si cargamos a las diez, pillamos todo el calor y los tacos. Yo quiero cargar a las cinco de la mañana.
- `u36` Speaker 02: A las cinco no tengo gente en bodega. Por ahora no cerremos esto, tengo que ver con los chiquillos si alguien acepta el turno temprano.
- `u37` Speaker 01: Ya. ¿Y no lo puedes averiguar ahora? Mándales un mensaje.
- `u38` Speaker 02: Ahí me respondieron dos: aceptan entrar a las cuatro y media con el bono de turno.
- `u39` Speaker 01: Perfecto, entonces la carga parte a las cinco de la mañana desde el lunes 7 de septiembre.
- `u40` Speaker 04: Yo armo el informe para el supermercado con todo esto y lo mando mañana.
- `u41` Speaker 01: Ya, tú mandas mañana el informe al supermercado. Gracias a todos.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Registro de temperatura en ruta | Registrar la temperatura manualmente cada dos horas en una planilla llenada por los choferes | superseded |  |  | u06 |
| d02 | Registro de temperatura en ruta | Instalar data loggers con descarga USB en los doce camiones refrigerados | final |  | d01 | u12 |
| d03 | Rango de temperatura en camiones | Operar los camiones refrigerados de lácteos y cecinas entre dos y ocho grados | final |  |  | u17 |
| d04 | Proveedor de camiones | Reemplazar a Transportes del Sur como proveedor de camiones refrigerados | rejected |  |  | u23 |
| d05 | Frecuencia de mantención | Realizar mantención mensual de los equipos de frío con registro firmado por el técnico | pending |  |  | u29 |
| d06 | Segunda cámara de frío | Instalar una segunda cámara de frío en bodega por unos dieciocho millones | rejected |  |  | u33 |
| d07 | Horario de carga | Iniciar la carga de los camiones a las cinco de la mañana desde el lunes 7 de septiembre | final |  |  | u39 |

## SY100 · Diseño del programa de educación financiera (2026-12-03)

### Transcripción

- `u01` Speaker 01: Hola a todos, gracias por conectarse tan temprano. Tomás manda saludos, está en el aeropuerto.
- `u02` Speaker 03: Hola, hola. ¿Se escucha? Estoy en el auto, perdón el ruido.
- `u03` Speaker 01: Se escucha bien. Ya, la idea es aterrizar el programa de educación financiera para el próximo año. Hay varias cosas abiertas.
- `u04` Speaker 02: Yo partiría por el público, porque de eso depende todo lo demás.
- `u05` Speaker 04: Concuerdo. Lo que salió en el diagnóstico es que los más endeudados son los jóvenes recién egresados, con las tarjetas de casas comerciales.
- `u06` Speaker 03: Sí, los de dieciocho a veinticinco. Es el grupo donde más se dispara la morosidad.
- `u07` Speaker 05: ¿Y los adultos mayores? A ellos también los estafan harto con créditos.
- `u08` Speaker 01: Es verdad, pero no podemos con todos el primer año. Mejor uno bien hecho.
- `u09` Speaker 01: Queda fijado: el público son jóvenes de dieciocho a veinticinco años egresados de liceos técnicos.
- `u10` Speaker 04: Yo contacto a los liceos técnicos de la red, que son como doce, y les presento el programa antes del viernes 18.
- `u11` Speaker 02: Ya. Formato, entonces. Yo lo pensé presencial, en las sedes de los liceos, ocho sesiones.
- `u12` Speaker 05: Presencial funciona mejor para el vínculo, eso sí.
- `u13` Speaker 03: Pero los egresados trabajan. A las seis de la tarde nadie va a ir a una sede.
- `u14` Speaker 02: Mmm, cierto. Los que trabajan en retail salen a las nueve de la noche.
- `u15` Speaker 05: Yo puedo diseñar cápsulas online cortas, de quince minutos, y que las sesiones presenciales sean pocas.
- `u16` Speaker 01: Ya, me convence: formato híbrido, cápsulas online y tres sesiones presenciales.
- `u17` Speaker 05: Yo armo un prototipo de la primera cápsula para la próxima reunión.
- `u18` Speaker 03: Perfecto. ¿Y la certificación? Yo hablé con la universidad y podrían dar un diploma con créditos.
- `u19` Speaker 02: ¿Créditos universitarios? Eso significa que el contenido lo tiene que validar su comité académico, y eso toma un año.
- `u20` Speaker 04: Y cobran por cada certificado.
- `u21` Speaker 01: No, para el primer año eso no va. Lo de los créditos universitarios queda descartado.
- `u22` Speaker 03: Ya, una lástima, pero lo entiendo.
- `u23` Speaker 05: Y lo de la imagen gráfica del programa, el nombre y todo eso...
- `u24` Speaker 01: Eso después lo vemos con la Antonia.
- `u25` Speaker 04: Lo de la alianza. Un banco nos ofreció financiar el programa completo, con su logo en todos los materiales.
- `u26` Speaker 03: Ojo, ahí hay un conflicto de interés enorme. Estamos enseñando a no endeudarse y el auspiciador es el que da los créditos.
- `u27` Speaker 02: Los liceos tampoco lo van a aceptar. Ya le pasó a otra fundación.
- `u28` Speaker 01: Sí, estoy de acuerdo. La alianza con el banco no va, la rechazamos.
- `u29` Speaker 04: Ya, yo les respondo que no, con buena onda.
- `u30` Speaker 05: Perdón, se me cayó la conexión un segundo. ¿Rechazamos lo del banco?
- `u31` Speaker 02: Sí, por conflicto de interés.
- `u32` Speaker 05: Bien, yo opinaba lo mismo.
- `u33` Speaker 03: ¿Y el cobro? ¿Vamos a cobrar inscripción? Algo simbólico, tres mil pesos, hace que la gente se comprometa más.
- `u34` Speaker 02: Pero para algunos tres mil es una barrera. Justo es la gente endeudada.
- `u35` Speaker 04: Hay estudios para los dos lados, la verdad.
- `u36` Speaker 01: No lo vamos a resolver hoy. Lo del cobro de inscripción queda pendiente para enero.
- `u37` Speaker 02: Lo último, la fecha de inicio. Yo pensaba en marzo, cuando la gente vuelve de vacaciones.
- `u38` Speaker 03: Por ahora no cerremos esto. Depende de cuándo estén listas las cápsulas.
- `u39` Speaker 05: Si me dan diciembre y enero, en febrero están listas las ocho cápsulas.
- `u40` Speaker 01: Oye, ¿alguien sabe si la oficina cierra el veinticuatro? Me preguntaron.
- `u41` Speaker 02: Cierra a mediodía, creo.
- `u42` Speaker 03: Entonces, si las cápsulas están en febrero, marzo da perfecto.
- `u43` Speaker 01: Ya, cerremos: el programa parte el lunes 15 de marzo de 2027.
- `u44` Speaker 05: Entonces yo entrego las ocho cápsulas terminadas el viernes 26 de febrero.
- `u45` Speaker 01: Perfecto: ella entrega las ocho cápsulas el 26 de febrero. Gracias, equipo, nos vemos en enero.

### Decisiones gold

| id | tema | enunciado | estado | condición | reemplaza a | evidencia |
|---|---|---|---|---|---|---|
| d01 | Público objetivo | Dirigir el programa a jóvenes de dieciocho a veinticinco años egresados de liceos técnicos | final |  |  | u09 |
| d02 | Formato del programa | Dictar el programa de forma presencial en las sedes de los liceos, en ocho sesiones | superseded |  |  | u11 |
| d03 | Formato del programa | Usar formato híbrido con cápsulas online de quince minutos y tres sesiones presenciales | final |  | d02 | u16 |
| d04 | Certificación con créditos | Entregar un diploma con créditos universitarios en convenio con la universidad | rejected |  |  | u21 |
| d05 | Alianza con un banco | Aceptar el financiamiento de un banco a cambio de su logo en los materiales | rejected |  |  | u28 |
| d06 | Cobro de inscripción | Cobrar una inscripción simbólica de tres mil pesos a cada participante | pending |  |  | u36 |
| d07 | Fecha de inicio | Iniciar el programa de educación financiera el lunes 15 de marzo de 2027 | final |  |  | u43 |
