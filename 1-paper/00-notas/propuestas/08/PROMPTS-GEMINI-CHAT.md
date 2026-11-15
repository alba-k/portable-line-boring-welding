# Prompts para el chat de Gemini · Sección 08

*Generado el 01-11-2026 a partir de `PROMPTS-GEMINI.md` (mismo contenido, sin repetir el estilo en cada prompt).*

## Cómo usarlo

1. Pega el **mensaje inicial** una sola vez.
2. Pega cada prompt, descarga la imagen y guárdala con el nombre exacto en `1-paper/08-busqueda-interna/recursos/`.
3. Si sale texto dentro del dibujo: escribe *"repite sin texto, solo los números en círculos"*.
4. Si después de ~10 imágenes Gemini empieza a olvidar el estilo, vuelve a pegar el mensaje inicial.
5. Revisa que cada dibujo corresponda a la alternativa (la leyenda está en `PROMPTS-GEMINI.md`) y recompila.

## Mensaje inicial

```
Vas a dibujar 30 ilustraciones técnicas para un informe universitario de ingeniería mecatrónica (mandriladora portátil y recargue por soldadura de alojamientos de pasadores de maquinaria pesada). Te las pediré de una en una. Aplica SIEMPRE estas reglas:

1. Estilo: croquis técnico de ingeniería mecánica a mano alzada, trazo de tinta negra limpio con sombreado ligero por rayado, proporciones mecánicas realistas y escala coherente entre piezas.
2. Un solo color de acento (te diré cuál en cada pedido), reservado para el elemento principal; el resto en negro y gris.
3. Fondo blanco liso, sin mesa, sin taller y sin personas salvo que lo indique.
4. NINGÚN texto, palabra, letra, cota ni marca de agua en la imagen. Solo números de referencia (1, 2, 3…) dentro de círculos pequeños con líneas guía finas.
5. Formato horizontal 4:3.
6. Cuando diga "la oreja", es la pieza de trabajo: una oreja de acero del brazo de una retroexcavadora, una placa gruesa (unos 40 mm de espesor) con el extremo redondeado y un agujero pasante de unos 80 mm de diámetro, ligeramente ovalizado por desgaste, dibujada en gris claro.

Genera solo la imagen, sin explicación. Si te digo "repite sin texto", vuelve a generar la misma imagen sin ninguna letra. ¿Listo? Responde solo "Listo".
```

## S1 · Acoplar la pieza con la máquina

### S1.1 Brida de sujeción con pernos → `alt-s1-1.png`

```
Vista isométrica de la oreja. Sobre su cara lateral plana se atornilla una brida cuadrada de acero de unos 200 mm de lado y 15 mm de espesor, fijada con cuatro pernos hexagonales en las esquinas que entran en agujeros roscados de la oreja. En el centro de la brida sobresale un alojamiento cilíndrico de rodamiento, concéntrico con el agujero de la oreja, y a través de ambos pasa una barra cilíndrica larga de unos 35 mm de diámetro. Numeración: 1 oreja, 2 brida, 3 pernos, 4 alojamiento del rodamiento, 5 barra. Color de acento: azul. Números del 1 al 5.
```

- [ ] Guardada como `alt-s1-1.png`

### S1.2 Base magnética de alta fuerza → `alt-s1-2.png`

```
Vista isométrica de la oreja. Sobre su cara lateral se apoya un bloque rectangular de base magnética (similar a la base de un taladro magnético industrial), con una palanca giratoria de activación en su cara superior. Del bloque sale un brazo rígido de acero que sostiene un alojamiento de rodamiento alineado con el agujero de la oreja, por el que pasa una barra cilíndrica larga. Dibujar unas pocas líneas de campo magnético discontinuas entre la base y la pieza. Numeración: 1 oreja, 2 base magnética, 3 palanca, 4 brazo portarrodamiento, 5 barra. Color de acento: rojo. Números del 1 al 5.
```

- [ ] Guardada como `alt-s1-2.png`

### S1.3 Pegamento epóxico estructural → `alt-s1-3.png`

```
Vista isométrica de la oreja. Sobre su cara lateral se pega una placa de anclaje rectangular de acero; entre la placa y la oreja se ve una capa delgada de adhesivo que rebosa ligeramente por los bordes. Dos prensas tipo C mantienen la placa apretada mientras cura. A un lado, sobre el fondo blanco, una pistola dosificadora de cartucho doble con boquilla mezcladora. Numeración: 1 oreja, 2 capa de adhesivo, 3 placa de anclaje, 4 prensas, 5 pistola dosificadora. Color de acento: ámbar. Números del 1 al 5.
```

- [ ] Guardada como `alt-s1-3.png`

### S1.4 Cadena o correa de tensado → `alt-s1-4.png`

```
Vista isométrica de un tramo del brazo de una retroexcavadora (viga de sección rectangular con una oreja de acero en el extremo, con agujero de unos 80 mm). Sobre la viga, cerca de la oreja, se apoya un soporte de acero con asiento en forma de V; una cadena de rodillos rodea la viga y el soporte y se cierra con un tensor de tornillo. El soporte lleva un alojamiento de rodamiento alineado con el agujero de la oreja. Numeración: 1 brazo y oreja, 2 soporte en V, 3 cadena, 4 tensor, 5 alojamiento del rodamiento. Color de acento: verde. Números del 1 al 5.
```

- [ ] Guardada como `alt-s1-4.png`

### S1.5 Fijación temporal por soldadura → `alt-s1-5.png` (REHACER 04-11-2026: soporte de brazos soldados, como en el video TDG50)

Adjunta como referencia `referencias-s1/ref-s1-5-soporte-soldado.jpg` (y, si ayuda, `ref-s1-5-soporte-y-centrador.jpg`).

```
Vista isométrica de la oreja. Frente a su cara lateral hay un soporte compacto de acero que aloja un rodamiento de brida de cuatro tornillos, concéntrico con el agujero; por el rodamiento pasa una barra cilíndrica larga. Del soporte salen tres brazos con espárragos roscados y tuercas de ajuste, cuyos pies se apoyan en la cara de la oreja alrededor del agujero y están unidos a ella con cordones cortos de soldadura de punteado, dibujados con su textura ondulada característica. Usa la foto adjunta solo como referencia de la forma; dibújalo como croquis. Numeración: 1 oreja, 2 soporte con rodamiento, 3 brazos con espárragos, 4 cordones de punteado, 5 barra. Color de acento: naranja. Números del 1 al 5.
```

- [x] Guardada como `alt-s1-5.png` (04-11-2026, versión soporte de brazos soldados)

### S1.6 Mandril hidráulico expansible → `alt-s1-6.png`

```
Vista en corte a un cuarto (sección isométrica) de la oreja, mostrando el interior del agujero. Dentro del agujero hay un mandril cilíndrico con una camisa exterior dividida en segmentos que se expanden radialmente contra la pared; flechas pequeñas radiales indican la expansión. Del extremo del mandril sale una manguera hidráulica flexible que llega a una bomba hidráulica manual de palanca apoyada en el fondo. Numeración: 1 oreja en corte, 2 camisa segmentada, 3 cuerpo del mandril, 4 manguera, 5 bomba manual. Color de acento: azul. Números del 1 al 5.
```

- [ ] Guardada como `alt-s1-6.png`

## S2 · Transformación y transmisión de energía

### S2.1 Motor de combustión interna con cadena → `alt-s2-1.png`

```
Vista isométrica de un motor de gasolina monocilíndrico pequeño, de tipo industrial, con su depósito de combustible y su tubo de escape. Del eje del motor sale un piñón pequeño que, mediante una cadena de rodillos, acciona una corona grande montada sobre una barra cilíndrica horizontal y larga. Dibujar dos o tres líneas cortas de vibración alrededor del motor. Numeración: 1 motor, 2 depósito, 3 embrague y piñón, 4 cadena, 5 corona sobre la barra. Color de acento: rojo. Números del 1 al 5.
```

- [ ] Guardada como `alt-s2-1.png`

### S2.2 Motorreductor eléctrico trifásico → `alt-s2-2.png`

```
Vista isométrica de un motorreductor eléctrico industrial: un motor cilíndrico con aletas de refrigeración y una caja reductora compacta unida a él, cuyo eje de salida se acopla de forma coaxial a una barra cilíndrica horizontal larga. Un cable sale de la caja de bornes hacia un variador de frecuencia pequeño, dibujado como caja rectangular con pantalla y una perilla, sin texto. Numeración: 1 motor, 2 reductor, 3 eje de salida y barra, 4 variador, 5 cable. Color de acento: azul. Números del 1 al 5.
```

- [ ] Guardada como `alt-s2-2.png`

### S2.3 Motor paso a paso con tornillo sin fin → `alt-s2-3.png`

```
Vista isométrica de un motor paso a paso de cuerpo cuadrado (tipo NEMA 23) cuyo eje lleva un tornillo sin fin que engrana con una corona dentada; la carcasa del reductor está dibujada en corte parcial para ver el engrane. La corona está montada sobre una barra cilíndrica horizontal. Un cable va del motor a un controlador pequeño en forma de caja con disipador. Numeración: 1 motor paso a paso, 2 sin fin, 3 corona, 4 barra, 5 controlador. Color de acento: verde. Números del 1 al 5.
```

- [ ] Guardada como `alt-s2-3.png`

### S2.4 Pedales accionados por el operador → `alt-s2-4.png`

```
Vista isométrica de un bastidor tubular simple con asiento y un par de pedales con bielas, como el de una bicicleta estática sin rueda. Un plato dentado y una cadena transmiten el giro a un piñón montado en el extremo de una barra cilíndrica horizontal larga, que sale hacia un lado del dibujo. Sin persona. Numeración: 1 bastidor y asiento, 2 pedales y bielas, 3 plato y cadena, 4 piñón, 5 barra. Color de acento: ámbar. Números del 1 al 5.
```

- [ ] Guardada como `alt-s2-4.png`

### S2.5 Servomotor con reductor planetario → `alt-s2-5.png`

```
Vista isométrica de un servomotor industrial de cuerpo cuadrado y liso, con una tapa trasera que aloja el encoder y dos conectores circulares. Unido a su brida frontal hay un reductor planetario cilíndrico, dibujado con un corte parcial que deja ver el engranaje solar, tres satélites y la corona interior. El eje de salida se acopla a una barra cilíndrica horizontal. A un lado, el servoaccionamiento como caja vertical delgada. Numeración: 1 servomotor, 2 encoder, 3 reductor planetario, 4 barra, 5 servoaccionamiento. Color de acento: azul. Números del 1 al 5.
```

- [ ] Guardada como `alt-s2-5.png`

### S2.6 Motor AC con transmisión por correa dentada → `alt-s2-6.png`

```
Vista isométrica de un motor eléctrico industrial montado sobre una placa base, con su eje paralelo a una barra cilíndrica horizontal larga situada unos 150 mm por encima. En el eje del motor, una polea dentada pequeña; en la barra, una polea dentada más grande; ambas unidas por una correa dentada con los dientes bien visibles. Numeración: 1 motor, 2 polea motriz, 3 correa dentada, 4 polea conducida, 5 barra. Color de acento: naranja. Números del 1 al 5.
```

- [ ] Guardada como `alt-s2-6.png`

## S3 · Sujeción de herramienta

### S3.1 Acoplamiento elástico de garras (tipo quijada o estrella) → `alt-s3-1.png`

```
Vista isométrica explosionada a lo largo de un eje horizontal: a la izquierda un cubo metálico con tres garras frontales montado en el extremo de una barra; en el centro una estrella de elastómero de seis brazos; a la derecha el segundo cubo con garras, que lleva un pequeño bloque portaherramienta con una cuchilla de sección cuadrada perpendicular al eje. Líneas de eje discontinuas indican el montaje. Numeración: 1 cubo de la barra, 2 estrella, 3 cubo del portaherramienta, 4 cuchilla. Color de acento: rojo (solo la estrella de elastómero). Números del 1 al 4.
```

- [ ] Guardada como `alt-s3-1.png`

### S3.2 Bloque con asiento transversal ranurado y tornillos de bloqueo → `alt-s3-2.png`

```
Vista isométrica de un tramo de barra cilíndrica horizontal sobre la que se monta un bloque rectangular de acero. El bloque tiene una ranura transversal de sección cuadrada, perpendicular a la barra, en la que se aloja una cuchilla de torno de sección cuadrada cuya punta sobresale hacia afuera. Dos tornillos Allen en la cara superior del bloque presionan la cuchilla. Numeración: 1 barra, 2 bloque, 3 ranura, 4 cuchilla, 5 tornillos. Color de acento: azul (solo la cuchilla). Números del 1 al 5.
```

- [ ] Guardada como `alt-s3-2.png`

### S3.3 Portabrocas convencional de tres mordazas (tipo mandril Jacobs) → `alt-s3-3.png`

```
Vista isométrica de un portabrocas de tres mordazas de tipo Jacobs, con su corona dentada y su llave de apriete insertada en uno de los orificios laterales, montado en el extremo de una barra cilíndrica horizontal. Entre las mordazas se sujeta el vástago cilíndrico de una herramienta de corte. Numeración: 1 barra, 2 cuerpo del portabrocas, 3 mordazas, 4 llave, 5 vástago. Color de acento: verde (solo las mordazas). Números del 1 al 5.
```

- [ ] Guardada como `alt-s3-3.png`

### S3.4 Cabezal de arrastre con asiento plano ancho y chavetas frontales → `alt-s3-4.png`

```
Vista isométrica explosionada a lo largo de un eje horizontal: a la izquierda, el extremo de una barra con un cabezal cilíndrico de mayor diámetro cuya cara frontal es plana y lleva cuatro chavetas rectangulares salientes; a la derecha, un disco portaherramienta con cuatro ranuras que coinciden con las chavetas y una cuchilla de sección cuadrada fijada en su periferia. Numeración: 1 barra, 2 cabezal, 3 chavetas, 4 portaherramienta, 5 cuchilla. Color de acento: naranja (solo las chavetas). Números del 1 al 5.
```

- [ ] Guardada como `alt-s3-4.png`

### S3.5 Brida rígida con centrado de precisión y pernos axiales → `alt-s3-5.png`

```
Vista isométrica explosionada a lo largo de un eje horizontal: una barra cilíndrica con un collar que termina en una brida circular; en el centro de la brida sobresale un centrador cilíndrico corto y alrededor hay cuatro agujeros roscados. A la derecha, un bloque portacuchilla con un rebaje que encaja en el centrador, cuatro pernos axiales alineados con los agujeros y una cuchilla cuadrada en el extremo radial. Debajo, en línea discontinua, un soporte de antorcha de soldadura con la misma brida, como pieza alternativa. Numeración: 1 barra, 2 collar con brida, 3 centrador, 4 pernos, 5 portacuchilla, 6 portaantorcha. Color de acento: azul (solo el centrador y los pernos). Números del 1 al 6.
```

- [ ] Guardada como `alt-s3-5.png`

### S3.6 Portapinzas de alta rigidez (mandril hidráulico o de fresado pesado) → `alt-s3-6.png`

```
Vista isométrica, con un corte longitudinal parcial, de un portapinzas hidráulico de fresado montado en el extremo de una barra cilíndrica horizontal: se ve la cámara de aceite delgada alrededor del agujero, el tornillo de presurización lateral, la pinza cilíndrica y el vástago de una herramienta de corte sujeto en su interior. Numeración: 1 barra, 2 cuerpo, 3 tornillo de presurización, 4 pinza, 5 vástago. Color de acento: verde (solo la cámara de aceite). Números del 1 al 5.
```

- [ ] Guardada como `alt-s3-6.png`

## S4 · Transportar material para soldadura

### S4.1 Transporte neumático del alambre por aire comprimido → `alt-s4-1.png`

```
Diagrama isométrico simple: a la izquierda un compresor de aire pequeño con su depósito; junto a él una bobina de alambre de soldadura. Ambos llegan a una cámara de inyección en forma de pieza en T, de la que sale un tubo flexible largo y curvo que termina en una antorcha de soldadura. Flechas pequeñas dentro del tubo indican el flujo de aire que empuja el alambre. Numeración: 1 compresor, 2 bobina, 3 cámara de inyección, 4 tubo, 5 antorcha. Color de acento: rojo (solo las flechas de aire). Números del 1 al 5.
```

- [ ] Guardada como `alt-s4-1.png`

### S4.2 Cable-manguera flexible integrado (conduit) → `alt-s4-2.png`

```
Vista isométrica de una fuente de soldadura compacta (caja con asa, sin texto) de la que sale un cable-manguera grueso y flexible que describe una curva suave hasta un colector rotativo cilíndrico montado en el extremo de una barra horizontal; del otro lado del colector sale la antorcha de soldadura. En un recuadro circular ampliado, el corte transversal del cable-manguera muestra tres conductos concéntricos o paralelos: guía de alambre, manguera de gas y conductor de cobre. Numeración: 1 fuente, 2 cable-manguera, 3 corte del haz, 4 colector rotativo, 5 antorcha. Color de acento: azul. Números del 1 al 5.
```

- [ ] Guardada como `alt-s4-2.png`

### S4.3 Alimentador de alambre sobre la máquina → `alt-s4-3.png`

```
Vista isométrica de un bastidor de máquina portátil de perfiles de acero, junto a una barra horizontal. Sobre el bastidor van montadas una bobina de alambre de soldadura pequeña y una unidad de arrastre compacta con su motor y dos rodillos que pinzan el alambre. Del arrastre sale una guía corta y flexible hasta una antorcha de soldadura montada en la barra. Numeración: 1 bastidor, 2 bobina, 3 unidad de arrastre, 4 guía corta, 5 antorcha. Color de acento: verde (solo la unidad de arrastre). Números del 1 al 5.
```

- [ ] Guardada como `alt-s4-3.png`

### S4.4 Alimentación manual del alambre por un operario auxiliar → `alt-s4-4.png`

```
Vista isométrica cercana de la oreja, con una antorcha de soldadura montada en una barra que pasa por el agujero. Desde un lado entra una mano con guante de cuero grueso que sostiene una varilla de aporte larga y delgada cuyo extremo toca la zona del arco, dibujada como un pequeño destello. Solo se ve el antebrazo con guante y, al fondo, el borde de una careta de soldador. Numeración: 1 oreja, 2 antorcha, 3 varilla, 4 mano enguantada, 5 careta. Color de acento: ámbar (solo el destello del arco). Números del 1 al 5.
```

- [ ] Guardada como `alt-s4-4.png`

### S4.5 Cadena portacables articulada → `alt-s4-5.png`

```
Vista isométrica de un carro de avance que se desplaza sobre una guía lineal paralela a una barra horizontal. Una cadena portacables articulada de eslabones rectangulares forma un bucle en U: un extremo está fijado a un soporte fijo y el otro al carro. Por el interior de la cadena se ven pasar dos mangueras y un cable. Numeración: 1 carro, 2 cadena portacables, 3 mangueras y cables, 4 soporte fijo, 5 barra. Color de acento: naranja (solo la cadena). Números del 1 al 5.
```

- [ ] Guardada como `alt-s4-5.png`

### S4.6 Mangueras independientes con soporte de resorte → `alt-s4-6.png`

```
Vista isométrica de un balanceador de resorte colgado de un gancho en la parte superior del dibujo; su cable retráctil baja hasta una abrazadera que sujeta tres mangueras separadas de distinto grosor. Las mangueras cuelgan en curvas sueltas hasta una antorcha de soldadura montada en el extremo de una barra horizontal. Numeración: 1 balanceador, 2 cable, 3 mangueras, 4 abrazadera, 5 antorcha. Color de acento: verde (solo el balanceador). Números del 1 al 5.
```

- [ ] Guardada como `alt-s4-6.png`

## S5 · Controlar velocidad y alcance

### S5.1 PLC con interfaz HMI táctil → `alt-s5-1.png`

```
Vista isométrica de un gabinete de control eléctrico pequeño con la puerta abierta. En el interior, sobre un riel, un PLC modular compacto, bornes y un variador de frecuencia. En la puerta, una pantalla táctil rectangular que muestra solo iconos y barras simples, sin texto, y un pulsador de parada de emergencia tipo hongo. Por la parte inferior salen cables. Numeración: 1 gabinete, 2 PLC, 3 pantalla táctil, 4 parada de emergencia, 5 cables. Color de acento: azul (solo la pantalla). Números del 1 al 5.
```

- [ ] Guardada como `alt-s5-1.png`

### S5.2 Control por estimación visual del operador → `alt-s5-2.png`

```
Vista isométrica de una barra horizontal que gira dentro del agujero de la oreja, con una flecha curva que indica la rotación y una marca de tiza en la barra. En primer plano, un mando de velocidad manual con una perilla grande. Un ojo estilizado, dibujado de forma esquemática, mira hacia la oreja con una línea de visión discontinua. Numeración: 1 barra, 2 oreja, 3 mando manual, 4 ojo y línea de visión, 5 marca de referencia. Color de acento: ámbar (solo la línea de visión). Números del 1 al 5.
```

- [ ] Guardada como `alt-s5-2.png`

### S5.3 Variador de frecuencia (VFD) con panel digital → `alt-s5-3.png`

```
Vista isométrica de un variador de frecuencia compacto de montaje en pared, con un panel frontal que tiene una pantalla de siete segmentos encendida mostrando solo guiones, una perilla y cuatro botones sin rotular. Un cable sale por abajo hacia un motor eléctrico industrial y otro hacia un enchufe de red. Numeración: 1 variador, 2 panel, 3 motor, 4 cables de potencia, 5 alimentación. Color de acento: verde (solo el panel). Números del 1 al 5.
```

- [ ] Guardada como `alt-s5-3.png`

### S5.4 Microcontrolador con encoder y sensores inductivos → `alt-s5-4.png`

```
Vista isométrica de una barra horizontal con un encoder rotativo pequeño acoplado en su extremo. Debajo, un carro de avance sobre una guía lleva una leva metálica; en los dos extremos de la guía hay sensores inductivos cilíndricos roscados apuntando a la leva. Cables delgados llegan a una tarjeta electrónica con microcontrolador, dibujada como placa verde con componentes sin texto. Numeración: 1 tarjeta, 2 encoder, 3 sensores inductivos, 4 leva, 5 barra. Color de acento: verde (solo la tarjeta). Números del 1 al 5.
```

- [ ] Guardada como `alt-s5-4.png`

### S5.5 Control por comandos de voz sin retroalimentación → `alt-s5-5.png`

```
Vista isométrica de un micrófono pequeño sobre un módulo electrónico, del que salen ondas sonoras dibujadas como arcos concéntricos hacia un motor eléctrico acoplado a una barra horizontal. Alrededor, líneas en zigzag representan el ruido ambiental que se superpone a las ondas. No incluir personas ni texto. Numeración: 1 micrófono y módulo, 2 ondas sonoras, 3 ruido ambiental, 4 motor, 5 barra. Color de acento: rojo (solo las líneas de ruido). Números del 1 al 5.
```

- [ ] Guardada como `alt-s5-5.png`

### S5.6 Finales de carrera mecánicos y potenciómetro → `alt-s5-6.png`

```
Vista isométrica de una guía lineal paralela a una barra horizontal, con un carro que lleva una leva saliente. En cada extremo de la guía hay un interruptor de final de carrera con palanca y rodillo, dispuesto para que la leva lo accione. En primer plano, una caja pequeña con un potenciómetro de perilla grande, sin escala ni texto, conectada por un cable. Numeración: 1 guía, 2 carro con leva, 3 finales de carrera, 4 potenciómetro, 5 barra. Color de acento: naranja (solo los interruptores). Números del 1 al 5.
```

- [ ] Guardada como `alt-s5-6.png`
