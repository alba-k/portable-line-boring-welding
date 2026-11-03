# -*- coding: utf-8 -*-
"""Genera busqueda-interna.txt (LaTeX) y PROMPTS-GEMINI.md desde una sola fuente.
Uso: python generar_08.py  (escribe ambos archivos junto a este script)."""
import os

PIEZA = ("La pieza de trabajo es una oreja de acero del brazo de una retroexcavadora: una placa "
         "gruesa (unos 40 mm de espesor) con el extremo redondeado y un agujero pasante de unos "
         "80 mm de diámetro, ligeramente ovalizado por desgaste, dibujada en gris claro.")

def estilo(n, acento):
    return ("Estilo: croquis técnico de ingeniería mecánica a mano alzada, trazo de tinta negra limpio "
            "con sombreado ligero por rayado, proporciones mecánicas realistas y escala coherente entre piezas. "
            f"Un solo color de acento, {acento}, reservado para el elemento que se describe; el resto en negro y gris. "
            "Fondo blanco liso, sin mesa, sin taller y sin personas salvo que se indique. "
            "No escribir ningún texto, palabra, letra, cota ni marca de agua en la imagen: solo números de referencia "
            f"del 1 al {n} dentro de círculos pequeños con líneas guía finas. Formato horizontal 4:3.")

SUBFUNCIONES = [
 dict(num=1, titulo="Acoplar la pieza con la máquina",
  objetivo="lograr una unión rígida entre el equipo y el alojamiento desgastado, evitando vibraciones.",
  intro=("La fijación determina la posición del eje de la barra respecto de la pieza y debe transmitir a la estructura "
         "las reacciones del corte sin desplazamientos apreciables. Además de la rigidez, las alternativas se distinguen por "
         "el tiempo de acople (especificación: menos de 30\\,min), por la preparación que exigen en la pieza y por su "
         "compatibilidad con el calor del recargue."),
  alts=[
   dict(id="s1-1", nombre="Brida de sujeción con pernos",
    texto=("Una placa de acero se atornilla a la cara lateral de la oreja y aloja el rodamiento que soporta la barra. Las "
           "reacciones del corte se transmiten por rozamiento entre las caras en contacto y, en última instancia, por el "
           "cortante de los pernos, de modo que el camino de carga es corto y la rigidez resultante es elevada. Sus componentes "
           "son normalizados y de bajo costo. Como contrapartida, exige una cara plana y agujeros roscados en la pieza: en orejas "
           "desgastadas la cara lateral suele presentar deformaciones, y perforar un elemento estructural del brazo introduce "
           "concentradores de tensión en una zona sometida a cargas cíclicas."),
    leyenda="(1) oreja con alojamiento ovalizado, (2) brida, (3) pernos de fijación, (4) alojamiento del rodamiento y (5) barra de mandrinar.",
    prompt=("Vista isométrica de la oreja de acero descrita. Sobre su cara lateral plana se atornilla una brida cuadrada de acero "
            "de unos 200 mm de lado y 15 mm de espesor, fijada con cuatro pernos hexagonales en las esquinas que entran en "
            "agujeros roscados de la oreja. En el centro de la brida sobresale un alojamiento cilíndrico de rodamiento, "
            "concéntrico con el agujero de la oreja, y a través de ambos pasa una barra cilíndrica larga de unos 35 mm de diámetro. "
            "Numeración: 1 oreja, 2 brida, 3 pernos, 4 alojamiento del rodamiento, 5 barra."),
    n=5, acento="azul"),
   dict(id="s1-2", nombre="Base magnética de alta fuerza",
    texto=("Un bloque con imán permanente conmutable o con electroimán, similar a la base de un taladro magnético, se adhiere a la "
           "cara de la pieza y sostiene un brazo portarrodamiento. Su principal ventaja es la rapidez: el posicionamiento se "
           "realiza sin perforar ni soldar y puede corregirse antes de activar el campo. La fuerza de retención, sin embargo, "
           "disminuye con el entrehierro, por lo que se reduce sobre superficies pintadas, oxidadas o de poco espesor, y la "
           "rigidez frente a momentos es menor que la de una unión atornillada. Durante el recargue, además, el campo magnético "
           "remanente puede desviar el arco (soplo magnético) y el calor del proceso eleva la temperatura del imán."),
    leyenda="(1) oreja, (2) base magnética, (3) palanca de activación, (4) brazo portarrodamiento y (5) barra.",
    prompt=("Vista isométrica de la oreja de acero descrita. Sobre su cara lateral se apoya un bloque rectangular de base magnética "
            "(similar a la base de un taladro magnético industrial), con una palanca giratoria de activación en su cara superior. "
            "Del bloque sale un brazo rígido de acero que sostiene un alojamiento de rodamiento alineado con el agujero de la oreja, "
            "por el que pasa una barra cilíndrica larga. Dibujar unas pocas líneas de campo magnético discontinuas entre la base y la pieza. "
            "Numeración: 1 oreja, 2 base magnética, 3 palanca, 4 brazo portarrodamiento, 5 barra."),
    n=5, acento="rojo"),
   dict(id="s1-3", nombre="Pegamento epóxico estructural",
    texto=("Una placa de anclaje se adhiere a la pieza con un adhesivo epóxico bicomponente de uso estructural. La unión reparte la "
           "carga sobre toda la superficie de contacto y no requiere perforaciones ni aporte térmico. Su aplicación está condicionada "
           "por la preparación superficial (desengrase y rugosidad controlada), por un tiempo de curado del orden de horas, que excede "
           "la meta de acople, y por la pérdida de resistencia de las resinas a temperaturas moderadas, incompatible con el calor que "
           "el recargue transmite a la pieza. La remoción posterior exige calentar o desbastar la junta."),
    leyenda="(1) oreja, (2) capa de adhesivo, (3) placa de anclaje, (4) prensas de sujeción durante el curado y (5) pistola dosificadora de adhesivo.",
    prompt=("Vista isométrica de la oreja de acero descrita. Sobre su cara lateral se pega una placa de anclaje rectangular de acero; "
            "entre la placa y la oreja se ve una capa delgada de adhesivo que rebosa ligeramente por los bordes. Dos prensas tipo C "
            "mantienen la placa apretada mientras cura. A un lado, sobre el fondo blanco, una pistola dosificadora de cartucho doble "
            "con boquilla mezcladora. Numeración: 1 oreja, 2 capa de adhesivo, 3 placa de anclaje, 4 prensas, 5 pistola dosificadora."),
    n=5, acento="ámbar"),
   dict(id="s1-4", nombre="Cadena o correa de tensado",
    texto=("Un soporte con asiento en V se apoya sobre el brazo, cerca de la oreja, y se fija mediante una cadena de rodillos o una "
           "eslinga que rodea la sección y se tensa con un tornillo tensor. La solución se adapta a secciones de distinta forma y "
           "tamaño, se instala con rapidez y no altera la pieza. La sujeción descansa en la precarga y el rozamiento: la elasticidad "
           "de la cadena y los micro-deslizamientos bajo las cargas alternantes del corte reducen la rigidez del conjunto, lo que se "
           "traduce en vibración de la barra y pérdida de precisión dimensional."),
    leyenda="(1) brazo de la retroexcavadora con su oreja, (2) soporte con asiento en V, (3) cadena de rodillos, (4) tensor de tornillo y (5) alojamiento del rodamiento.",
    prompt=("Vista isométrica de un tramo del brazo de una retroexcavadora (viga de sección rectangular con una oreja de acero en el extremo, "
            "con agujero de unos 80 mm). Sobre la viga, cerca de la oreja, se apoya un soporte de acero con asiento en forma de V; una "
            "cadena de rodillos rodea la viga y el soporte y se cierra con un tensor de tornillo. El soporte lleva un alojamiento de "
            "rodamiento alineado con el agujero de la oreja. Numeración: 1 brazo y oreja, 2 soporte en V, 3 cadena, 4 tensor, 5 alojamiento del rodamiento."),
    n=5, acento="verde"),
   dict(id="s1-5", nombre="Fijación temporal por soldadura",
    texto=("Se puntean a la cara de la oreja cuatro patines de acero sacrificables y sobre ellos se atornilla la placa portarrodamiento, "
           "cuyas ranuras permiten centrar la barra antes del apriete final. La unión soldada ofrece la mayor rigidez de las alternativas "
           "y aprovecha el equipo de soldadura que ya se encuentra en el sitio para el recargue; es la práctica habitual de los soportes "
           "\\textit{weld-on} de los equipos comerciales de mandrinado portátil. La máquina no se suelda: el consumible es el patín, que se "
           "retira con amoladora al terminar. Exige controlar el aporte térmico de los puntos y esmerilar la zona después de la reparación."),
    leyenda="(1) oreja, (2) patines sacrificables, (3) cordones de punteado, (4) placa portarrodamiento con ranuras de centrado y (5) barra.",
    prompt=("Vista isométrica de la oreja de acero descrita. Alrededor del agujero, sobre la cara lateral, hay cuatro patines pequeños de acero "
            "(bloques rectangulares de unos 60 x 40 x 12 mm) unidos a la oreja con cordones cortos de soldadura de punteado, dibujados "
            "con su textura ondulada característica. Sobre los patines se atornilla una placa cuadrada portarrodamiento con cuatro "
            "ranuras alargadas en diagonal; en el centro, un rodamiento por el que pasa una barra cilíndrica larga. Numeración: 1 oreja, "
            "2 patines, 3 cordones de punteado, 4 placa con ranuras, 5 barra."),
    n=5, acento="naranja"),
   dict(id="s1-6", nombre="Mandril hidráulico expansible",
    texto=("Un mandril con camisa segmentada se introduce en el alojamiento y se expande por presión hidráulica hasta apoyarse en toda la "
           "pared, de modo que el equipo queda centrado y fijado en una sola operación. La rigidez y la concentricidad respecto de la "
           "superficie de apoyo son excelentes. Sin embargo, el alojamiento desgastado no constituye una referencia válida: centrar el "
           "equipo sobre una superficie ovalizada reproduce el error que se busca corregir. Cubrir el rango de 30 a 150\\,mm exige además "
           "un juego de camisas y una bomba hidráulica, lo que incrementa el costo y la masa a transportar."),
    leyenda="(1) oreja en corte, (2) camisa expansible segmentada, (3) cuerpo del mandril, (4) manguera hidráulica y (5) bomba manual.",
    prompt=("Vista en corte a un cuarto (sección isométrica) de la oreja de acero descrita, mostrando el interior del agujero. Dentro del agujero "
            "hay un mandril cilíndrico con una camisa exterior dividida en segmentos que se expanden radialmente contra la pared; flechas "
            "pequeñas radiales indican la expansión. Del extremo del mandril sale una manguera hidráulica flexible que llega a una bomba "
            "hidráulica manual de palanca apoyada en el fondo. Numeración: 1 oreja en corte, 2 camisa segmentada, 3 cuerpo del mandril, "
            "4 manguera, 5 bomba manual."),
    n=5, acento="azul"),
  ]),
 dict(num=2, titulo="Transformación y transmisión de energía",
  objetivo="convertir energía eléctrica en rotación y transmitirla a los mecanismos de movimiento.",
  intro=("La barra debe girar entre 10 y 190\\,rpm durante el mandrinado y entre 0,3 y 3,2\\,rpm durante el recargue, con el par "
         "necesario para el corte y alimentada desde la red de 220\\,V que indica la encuesta. Se incluyen deliberadamente dos fuentes "
         "no eléctricas para ampliar el espacio de soluciones, como recomienda el método de generación de conceptos \\cite{intro-Ulrich2013}."),
  alts=[
   dict(id="s2-1", nombre="Motor de combustión interna con cadena",
    texto=("Un motor de gasolina de pequeña cilindrada acciona la barra mediante un embrague centrífugo y una transmisión por cadena. "
           "Proporciona autonomía donde no existe red eléctrica y una potencia holgada para el corte. No cumple la especificación de "
           "alimentación eléctrica, y su operación en talleres cerrados genera gases de escape y ruido. La vibración propia de un motor "
           "monocilíndrico se transmite a la barra, y la regulación de velocidad a pocas revoluciones por minuto resulta imprecisa sin "
           "una reducción adicional considerable."),
    leyenda="(1) motor de combustión, (2) depósito de combustible, (3) embrague centrífugo y piñón, (4) cadena de rodillos y (5) corona acoplada a la barra.",
    prompt=("Vista isométrica de un motor de gasolina monocilíndrico pequeño, de tipo industrial, con su depósito de combustible y su "
            "tubo de escape. Del eje del motor sale un piñón pequeño que, mediante una cadena de rodillos, acciona una corona grande "
            "montada sobre una barra cilíndrica horizontal y larga. Dibujar dos o tres líneas cortas de vibración alrededor del motor. "
            "Numeración: 1 motor, 2 depósito, 3 embrague y piñón, 4 cadena, 5 corona sobre la barra."),
    n=5, acento="rojo"),
   dict(id="s2-2", nombre="Motorreductor eléctrico trifásico",
    texto=("Un motor de inducción con reductor integrado entrega par elevado a baja velocidad en un conjunto compacto, robusto y de "
           "mantenimiento reducido; la velocidad se regula con un variador de frecuencia. Como la encuesta indica alimentación "
           "monofásica de 220\\,V, se requiere un variador de entrada monofásica y salida trifásica, solución corriente en potencias "
           "inferiores a 2\\,kW. Su principal limitación es la masa del reductor y que, montado en el eje de la barra, aumenta el "
           "voladizo sobre el soporte."),
    leyenda="(1) motor eléctrico, (2) reductor integrado, (3) eje de salida acoplado a la barra, (4) variador de frecuencia y (5) cable de alimentación.",
    prompt=("Vista isométrica de un motorreductor eléctrico industrial: un motor cilíndrico con aletas de refrigeración y una caja reductora "
            "compacta unida a él, cuyo eje de salida se acopla de forma coaxial a una barra cilíndrica horizontal larga. Un cable sale "
            "de la caja de bornes hacia un variador de frecuencia pequeño, dibujado como caja rectangular con pantalla y una perilla, sin "
            "texto. Numeración: 1 motor, 2 reductor, 3 eje de salida y barra, 4 variador, 5 cable."),
    n=5, acento="azul"),
   dict(id="s2-3", nombre="Motor paso a paso con tornillo sin fin",
    texto=("Un motor paso a paso acciona un reductor de tornillo sin fin y corona. El motor permite posicionar y regular la velocidad en "
           "lazo abierto con un controlador sencillo, y el sin fin aporta una gran relación de reducción y autobloqueo cuando el motor "
           "se detiene. El par disponible en tamaños portátiles es limitado para el desbaste, pero resulta adecuado para la rotación lenta "
           "y uniforme que exige el recargue (0,3 a 3,2\\,rpm), condición en la que no existe par de corte."),
    leyenda="(1) motor paso a paso, (2) tornillo sin fin, (3) corona, (4) barra y (5) controlador del motor.",
    prompt=("Vista isométrica de un motor paso a paso de cuerpo cuadrado (tipo NEMA 23) cuyo eje lleva un tornillo sin fin que engrana con "
            "una corona dentada; la carcasa del reductor está dibujada en corte parcial para ver el engrane. La corona está montada sobre "
            "una barra cilíndrica horizontal. Un cable va del motor a un controlador pequeño en forma de caja con disipador. Numeración: "
            "1 motor paso a paso, 2 sin fin, 3 corona, 4 barra, 5 controlador."),
    n=5, acento="verde"),
   dict(id="s2-4", nombre="Pedales accionados por el operador",
    texto=("Un mecanismo de pedal y biela con transmisión por cadena, análogo al de una bicicleta estática, convierte el esfuerzo muscular "
           "en rotación de la barra sin consumo eléctrico. La potencia que una persona puede sostener es del orden de 100\\,W, muy inferior "
           "a la que requiere el corte, y la velocidad resulta irregular por la naturaleza cíclica del pedaleo. Además, ocupa al operario "
           "durante todo el proceso e impide que supervise el arco durante el recargue."),
    leyenda="(1) bastidor con asiento, (2) pedales y bielas, (3) plato y cadena, (4) piñón acoplado a la barra y (5) barra.",
    prompt=("Vista isométrica de un bastidor tubular simple con asiento y un par de pedales con bielas, como el de una bicicleta estática "
            "sin rueda. Un plato dentado y una cadena transmiten el giro a un piñón montado en el extremo de una barra cilíndrica horizontal "
            "larga, que sale hacia un lado del dibujo. Sin persona. Numeración: 1 bastidor y asiento, 2 pedales y bielas, 3 plato y cadena, "
            "4 piñón, 5 barra."),
    n=5, acento="ámbar"),
   dict(id="s2-5", nombre="Servomotor con reductor planetario",
    texto=("Un servomotor de corriente alterna con encoder integrado acciona la barra a través de un reductor planetario. El lazo cerrado de "
           "posición y velocidad mantiene la consigna ante variaciones de carga, y el reductor planetario ofrece una alta relación "
           "par/volumen con juego reducido. Facilita automatizar la sincronización entre rotación y avance. Su costo, el del servoaccionamiento "
           "y la sensibilidad del encoder a las perturbaciones electromagnéticas del arco son sus principales limitaciones."),
    leyenda="(1) servomotor, (2) encoder, (3) reductor planetario, (4) barra y (5) servoaccionamiento.",
    prompt=("Vista isométrica de un servomotor industrial de cuerpo cuadrado y liso, con una tapa trasera que aloja el encoder y dos conectores "
            "circulares. Unido a su brida frontal hay un reductor planetario cilíndrico, dibujado con un corte parcial que deja ver el "
            "engranaje solar, tres satélites y la corona interior. El eje de salida se acopla a una barra cilíndrica horizontal. A un lado, "
            "el servoaccionamiento como caja vertical delgada. Numeración: 1 servomotor, 2 encoder, 3 reductor planetario, 4 barra, 5 servoaccionamiento."),
    n=5, acento="azul"),
   dict(id="s2-6", nombre="Motor AC con transmisión por correa dentada",
    texto=("Un motor de corriente alterna, regulado por variador, transmite el giro a la barra mediante una correa dentada síncrona y dos "
           "poleas. La correa no desliza, por lo que conserva la relación de transmisión, amortigua las vibraciones del motor y permite "
           "situarlo fuera del eje de la barra, lo que reduce el voladizo sobre el soporte. La relación de velocidades se modifica "
           "cambiando las poleas. El par máximo está limitado por el ancho y el paso de la correa, lo que obliga a verificar su "
           "selección frente al par de corte."),
    leyenda="(1) motor eléctrico, (2) polea motriz, (3) correa dentada, (4) polea conducida y (5) barra.",
    prompt=("Vista isométrica de un motor eléctrico industrial montado sobre una placa base, con su eje paralelo a una barra cilíndrica "
            "horizontal larga situada unos 150 mm por encima. En el eje del motor, una polea dentada pequeña; en la barra, una polea "
            "dentada más grande; ambas unidas por una correa dentada con los dientes bien visibles. Numeración: 1 motor, 2 polea motriz, "
            "3 correa dentada, 4 polea conducida, 5 barra."),
    n=5, acento="naranja"),
  ]),
 dict(num=3, titulo="Sujeción de herramienta",
  objetivo="resistir el torque y el momento flector inducido por las fuerzas de corte radiales.",
  intro=("En el mandrinado lineal la cuchilla trabaja perpendicular al eje de la barra, de modo que la sujeción debe transmitir el par y "
         "resistir el momento flector que generan las fuerzas de corte, sin desplazamientos que alteren el diámetro mecanizado. Conviene, "
         "además, que la misma interfaz admita la antorcha de soldadura durante el recargue."),
  alts=[
   dict(id="s3-1", nombre="Acoplamiento elástico de garras (tipo quijada o estrella)",
    texto=("Dos cubos con garras frontales se encajan con interposición de una estrella de elastómero; uno se monta en la barra y el otro "
           "en el portaherramienta. El elastómero absorbe los impactos del corte interrumpido y compensa pequeñas desalineaciones, lo que "
           "protege la transmisión frente a picos de par. Esa misma flexibilidad torsional y angular, sin embargo, permite que la cuchilla "
           "se desplace bajo carga, y el acoplamiento está concebido para unir ejes coaxiales, no para fijar una herramienta perpendicular."),
    leyenda="(1) cubo del lado de la barra, (2) estrella de elastómero, (3) cubo del portaherramienta y (4) cuchilla.",
    prompt=("Vista isométrica explosionada a lo largo de un eje horizontal: a la izquierda un cubo metálico con tres garras frontales montado "
            "en el extremo de una barra; en el centro una estrella de elastómero de seis brazos; a la derecha el segundo cubo con garras, "
            "que lleva un pequeño bloque portaherramienta con una cuchilla de sección cuadrada perpendicular al eje. Líneas de eje "
            "discontinuas indican el montaje. Numeración: 1 cubo de la barra, 2 estrella, 3 cubo del portaherramienta, 4 cuchilla."),
    n=4, acento="rojo (solo la estrella de elastómero)"),
   dict(id="s3-2", nombre="Bloque con asiento transversal ranurado y tornillos de bloqueo",
    texto=("Un bloque montado sobre la barra presenta una ranura transversal de sección cuadrada donde se aloja la cuchilla, que se fija "
           "con tornillos de presión. El fondo plano de la ranura, mecanizado a 90° respecto del eje, garantiza la perpendicularidad de "
           "la herramienta, y la posición radial se ajusta deslizando la cuchilla antes del apriete. Es una solución sencilla de fabricar; "
           "su rigidez está condicionada por el apriete de los tornillos y por la longitud de cuchilla que sobresale del bloque."),
    leyenda="(1) barra, (2) bloque portacuchilla, (3) ranura transversal, (4) cuchilla y (5) tornillos de bloqueo.",
    prompt=("Vista isométrica de un tramo de barra cilíndrica horizontal sobre la que se monta un bloque rectangular de acero. El bloque "
            "tiene una ranura transversal de sección cuadrada, perpendicular a la barra, en la que se aloja una cuchilla de torno de "
            "sección cuadrada cuya punta sobresale hacia afuera. Dos tornillos Allen en la cara superior del bloque presionan la "
            "cuchilla. Numeración: 1 barra, 2 bloque, 3 ranura, 4 cuchilla, 5 tornillos."),
    n=5, acento="azul (solo la cuchilla)"),
   dict(id="s3-3", nombre="Portabrocas convencional de tres mordazas (tipo mandril Jacobs)",
    texto=("Un portabrocas de tres mordazas concéntricas, accionado con llave, sujeta vástagos cilíndricos de distintos diámetros sin "
           "mecanizados específicos en la herramienta. Su versatilidad es alta, pero la sujeción se basa solo en el rozamiento de tres "
           "líneas de contacto y está concebida para herramientas coaxiales con el husillo. Ante el momento flector de una cuchilla "
           "perpendicular, la herramienta puede girar o deslizar dentro de las mordazas."),
    leyenda="(1) barra, (2) cuerpo del portabrocas, (3) mordazas, (4) llave de apriete y (5) vástago de la herramienta.",
    prompt=("Vista isométrica de un portabrocas de tres mordazas de tipo Jacobs, con su corona dentada y su llave de apriete insertada en "
            "uno de los orificios laterales, montado en el extremo de una barra cilíndrica horizontal. Entre las mordazas se sujeta el "
            "vástago cilíndrico de una herramienta de corte. Numeración: 1 barra, 2 cuerpo del portabrocas, 3 mordazas, 4 llave, 5 vástago."),
    n=5, acento="verde (solo las mordazas)"),
   dict(id="s3-4", nombre="Cabezal de arrastre con asiento plano ancho y chavetas frontales",
    texto=("Un cabezal solidario a la barra ofrece una cara frontal plana y amplia con chavetas o tetones de arrastre que encajan en ranuras "
           "del portaherramienta. El par se transmite por un bloqueo mecánico positivo, sin recurrir al rozamiento, y la gran superficie "
           "de apoyo reparte el momento flector. Requiere un mecanizado preciso de las chavetas y de sus ranuras, y su volumen limita el "
           "uso en alojamientos de diámetro reducido."),
    leyenda="(1) barra, (2) cabezal con cara plana, (3) chavetas frontales, (4) portaherramienta con ranuras y (5) cuchilla.",
    prompt=("Vista isométrica explosionada a lo largo de un eje horizontal: a la izquierda, el extremo de una barra con un cabezal cilíndrico "
            "de mayor diámetro cuya cara frontal es plana y lleva cuatro chavetas rectangulares salientes; a la derecha, un disco "
            "portaherramienta con cuatro ranuras que coinciden con las chavetas y una cuchilla de sección cuadrada fijada en su periferia. "
            "Numeración: 1 barra, 2 cabezal, 3 chavetas, 4 portaherramienta, 5 cuchilla."),
    n=5, acento="naranja (solo las chavetas)"),
   dict(id="s3-5", nombre="Brida rígida con centrado de precisión y pernos axiales",
    texto=("Un collar fijado a la barra termina en una brida con un centrador cilíndrico de ajuste preciso y un círculo de pernos axiales. "
           "El portaherramienta se encaja en el centrador, que fija su posición radial de forma repetible, y los pernos lo aprietan contra "
           "la cara de la brida, de modo que el momento flector se reparte sobre un perímetro amplio. La misma interfaz puede recibir la "
           "cuchilla o la antorcha, lo que permite cambiar entre mandrinado y recargue sin desmontar la barra."),
    leyenda="(1) barra, (2) collar con brida, (3) centrador, (4) pernos axiales, (5) portacuchilla y (6) portaantorcha alternativo.",
    prompt=("Vista isométrica explosionada a lo largo de un eje horizontal: una barra cilíndrica con un collar que termina en una brida "
            "circular; en el centro de la brida sobresale un centrador cilíndrico corto y alrededor hay cuatro agujeros roscados. A la "
            "derecha, un bloque portacuchilla con un rebaje que encaja en el centrador, cuatro pernos axiales alineados con los agujeros "
            "y una cuchilla cuadrada en el extremo radial. Debajo, en línea discontinua, un soporte de antorcha de soldadura con la misma "
            "brida, como pieza alternativa. Numeración: 1 barra, 2 collar con brida, 3 centrador, 4 pernos, 5 portacuchilla, 6 portaantorcha."),
    n=6, acento="azul (solo el centrador y los pernos)"),
   dict(id="s3-6", nombre="Portapinzas de alta rigidez (mandril hidráulico o de fresado pesado)",
    texto=("Un portapinzas hidráulico o de fresado pesado sujeta el vástago de la herramienta con presión radial uniforme en 360°, lo que "
           "proporciona concentricidad del orden de micrómetros y amortigua las microvibraciones. Está concebido para herramientas "
           "coaxiales con el husillo de una fresadora, por lo que su uso con una cuchilla perpendicular exige un adaptador intermedio. "
           "Su costo y el de las pinzas para cada diámetro de vástago son elevados para esta aplicación."),
    leyenda="(1) barra, (2) cuerpo del portapinzas, (3) tornillo de presurización, (4) pinza y (5) vástago de la herramienta.",
    prompt=("Vista isométrica, con un corte longitudinal parcial, de un portapinzas hidráulico de fresado montado en el extremo de una "
            "barra cilíndrica horizontal: se ve la cámara de aceite delgada alrededor del agujero, el tornillo de presurización lateral, "
            "la pinza cilíndrica y el vástago de una herramienta de corte sujeto en su interior. Numeración: 1 barra, 2 cuerpo, 3 tornillo "
            "de presurización, 4 pinza, 5 vástago."),
    n=5, acento="verde (solo la cámara de aceite)"),
  ]),
 dict(num=4, titulo="Transportar material para soldadura",
  objetivo="canalizar alambre, gas y corriente desde fuentes externas hasta la zona de trabajo.",
  intro=("Durante el recargue la antorcha gira con la barra y avanza con ella, mientras la fuente, la bobina de alambre y el cilindro de "
         "gas permanecen fijos fuera de la máquina. El sistema de conducción debe entregar el alambre a velocidad constante, mantener la "
         "protección gaseosa y acompañar el movimiento sin enredos ni tirones."),
  alts=[
   dict(id="s4-1", nombre="Transporte neumático del alambre por aire comprimido",
    texto=("El alambre se impulsaría por un tubo mediante un flujo de aire comprimido, como en el transporte neumático de partículas. "
           "La propuesta elimina los rodillos de arrastre, pero el empuje por arrastre aerodinámico no permite fijar la velocidad del "
           "alambre con la precisión que exige un arco estable, y el aire que llega a la zona del baño contaminaría la protección gaseosa "
           "y oxidaría el depósito."),
    leyenda="(1) compresor, (2) bobina de alambre, (3) cámara de inyección, (4) tubo de conducción y (5) antorcha.",
    prompt=("Diagrama isométrico simple: a la izquierda un compresor de aire pequeño con su depósito; junto a él una bobina de alambre de "
            "soldadura. Ambos llegan a una cámara de inyección en forma de pieza en T, de la que sale un tubo flexible largo y curvo que "
            "termina en una antorcha de soldadura. Flechas pequeñas dentro del tubo indican el flujo de aire que empuja el alambre. "
            "Numeración: 1 compresor, 2 bobina, 3 cámara de inyección, 4 tubo, 5 antorcha."),
    n=5, acento="rojo (solo las flechas de aire)"),
   dict(id="s4-2", nombre="Cable-manguera flexible integrado (conduit)",
    texto=("Un único haz flexible contiene la guía del alambre, la manguera de gas y el conductor de corriente, y une la fuente con la "
           "antorcha. Es la solución estándar de los equipos de soldadura semiautomática: compacta, comercial y de reposición inmediata. "
           "El rozamiento del alambre en la guía crece con la longitud y la curvatura del haz, y como la antorcha gira con la barra, el "
           "haz necesita un colector rotativo o un giro limitado para no enrollarse."),
    leyenda="(1) fuente de soldadura, (2) cable-manguera, (3) corte del haz con guía de alambre, manguera de gas y conductor, (4) colector rotativo y (5) antorcha.",
    prompt=("Vista isométrica de una fuente de soldadura compacta (caja con asa, sin texto) de la que sale un cable-manguera grueso y flexible "
            "que describe una curva suave hasta un colector rotativo cilíndrico montado en el extremo de una barra horizontal; del otro "
            "lado del colector sale la antorcha de soldadura. En un recuadro circular ampliado, el corte transversal del cable-manguera "
            "muestra tres conductos concéntricos o paralelos: guía de alambre, manguera de gas y conductor de cobre. Numeración: 1 fuente, "
            "2 cable-manguera, 3 corte del haz, 4 colector rotativo, 5 antorcha."),
    n=5, acento="azul"),
   dict(id="s4-3", nombre="Alimentador de alambre sobre la máquina",
    texto=("La unidad de arrastre, con su motor y sus rodillos, se monta sobre la propia máquina junto a la antorcha, de modo que el tramo "
           "de guía que recorre el alambre es corto. Se reduce así el rozamiento y mejora la regularidad de la alimentación, aspecto "
           "importante con alambres de aporte para recargue duro. La contrapartida es la masa que se añade al conjunto montado, en "
           "particular la de la bobina, y la exposición de la unidad al calor y a las proyecciones del proceso."),
    leyenda="(1) bastidor de la máquina, (2) bobina de alambre, (3) unidad de arrastre con rodillos, (4) guía corta y (5) antorcha.",
    prompt=("Vista isométrica de un bastidor de máquina portátil de perfiles de acero, junto a una barra horizontal. Sobre el bastidor van "
            "montadas una bobina de alambre de soldadura pequeña y una unidad de arrastre compacta con su motor y dos rodillos que pinzan "
            "el alambre. Del arrastre sale una guía corta y flexible hasta una antorcha de soldadura montada en la barra. Numeración: "
            "1 bastidor, 2 bobina, 3 unidad de arrastre, 4 guía corta, 5 antorcha."),
    n=5, acento="verde (solo la unidad de arrastre)"),
   dict(id="s4-4", nombre="Alimentación manual del alambre por un operario auxiliar",
    texto=("Un operario auxiliar introduce la varilla de aporte en el baño de forma manual, como en la soldadura TIG convencional. No "
           "requiere equipos adicionales, pero la tasa de aporte queda sujeta a la destreza y a la fatiga de la persona, lo que contradice "
           "el objetivo de obtener un recargue uniforme y repetible. Además, mantiene al auxiliar expuesto a la radiación y a los humos "
           "del arco durante todo el proceso."),
    leyenda="(1) oreja en reparación, (2) antorcha montada en la barra, (3) varilla de aporte, (4) mano enguantada del auxiliar y (5) careta de protección.",
    prompt=("Vista isométrica cercana de la oreja de acero descrita, con una antorcha de soldadura montada en una barra que pasa por el "
            "agujero. Desde un lado entra una mano con guante de cuero grueso que sostiene una varilla de aporte larga y delgada cuyo "
            "extremo toca la zona del arco, dibujada como un pequeño destello. Solo se ve el antebrazo con guante y, al fondo, el borde "
            "de una careta de soldador. Numeración: 1 oreja, 2 antorcha, 3 varilla, 4 mano enguantada, 5 careta."),
    n=5, acento="ámbar (solo el destello del arco)"),
   dict(id="s4-5", nombre="Cadena portacables articulada",
    texto=("Una cadena de eslabones articulados aloja las mangueras y los cables y los acompaña a lo largo de la carrera de avance, "
           "manteniendo un radio de curvatura mínimo definido. Evita enredos, tirones y el contacto de las líneas con superficies "
           "calientes, y es un componente comercial de bajo costo. Solo resuelve el movimiento lineal: no compensa el giro de la "
           "antorcha, por lo que se complementa con el cable-manguera y el colector rotativo."),
    leyenda="(1) carro de avance, (2) cadena portacables, (3) mangueras y cables en su interior, (4) soporte fijo y (5) barra.",
    prompt=("Vista isométrica de un carro de avance que se desplaza sobre una guía lineal paralela a una barra horizontal. Una cadena "
            "portacables articulada de eslabones rectangulares forma un bucle en U: un extremo está fijado a un soporte fijo y el otro "
            "al carro. Por el interior de la cadena se ven pasar dos mangueras y un cable. Numeración: 1 carro, 2 cadena portacables, "
            "3 mangueras y cables, 4 soporte fijo, 5 barra."),
    n=5, acento="naranja (solo la cadena)"),
   dict(id="s4-6", nombre="Mangueras independientes con soporte de resorte",
    texto=("Cada línea (gas, corriente y alambre) se conduce por separado y un balanceador de resorte suspendido sobre la zona de trabajo "
           "sostiene su peso. La solución es simple y económica. Al mantener las líneas separadas, sin embargo, aumenta el riesgo de que "
           "se enreden con el giro de la antorcha y el conjunto ocupa más espacio alrededor de la pieza."),
    leyenda="(1) balanceador de resorte, (2) cable del balanceador, (3) mangueras independientes, (4) abrazadera y (5) antorcha.",
    prompt=("Vista isométrica de un balanceador de resorte colgado de un gancho en la parte superior del dibujo; su cable retráctil baja "
            "hasta una abrazadera que sujeta tres mangueras separadas de distinto grosor. Las mangueras cuelgan en curvas sueltas hasta "
            "una antorcha de soldadura montada en el extremo de una barra horizontal. Numeración: 1 balanceador, 2 cable, 3 mangueras, "
            "4 abrazadera, 5 antorcha."),
    n=5, acento="verde (solo el balanceador)"),
  ]),
 dict(num=5, titulo="Controlar velocidad y alcance",
  objetivo="regular las RPM y los límites físicos del avance lineal según los parámetros del operador.",
  intro=("El control debe fijar la velocidad de giro en los dos regímenes de trabajo, sincronizar el avance axial (1 a 5\\,mm/rev en "
         "recargue) y detener el movimiento al llegar a los límites de la carrera. Debe operar cerca del arco, que genera "
         "perturbaciones electromagnéticas, y en un taller con ruido elevado."),
  alts=[
   dict(id="s5-1", nombre="PLC con interfaz HMI táctil",
    texto=("Un controlador lógico programable gobierna el variador del motor principal y el accionamiento del avance, lee los sensores de "
           "final de carrera y la parada de emergencia, y una pantalla táctil permite introducir los parámetros y guardar recetas por "
           "diámetro. Es un equipo de grado industrial, inmune a las perturbaciones habituales del taller, y escalable si se agregan "
           "funciones. Su costo y el tiempo de programación son mayores que los de un control discreto."),
    leyenda="(1) gabinete de control, (2) PLC, (3) pantalla táctil, (4) parada de emergencia y (5) cables hacia los accionamientos.",
    prompt=("Vista isométrica de un gabinete de control eléctrico pequeño con la puerta abierta. En el interior, sobre un riel, un PLC modular "
            "compacto, bornes y un variador de frecuencia. En la puerta, una pantalla táctil rectangular que muestra solo iconos y barras "
            "simples, sin texto, y un pulsador de parada de emergencia tipo hongo. Por la parte inferior salen cables. Numeración: "
            "1 gabinete, 2 PLC, 3 pantalla táctil, 4 parada de emergencia, 5 cables."),
    n=5, acento="azul (solo la pantalla)"),
   dict(id="s5-2", nombre="Control por estimación visual del operador",
    texto=("El operador regula la velocidad con un mando manual y detiene el avance cuando estima que la herramienta llegó al extremo del "
           "alojamiento. No requiere componentes de control, pero el resultado queda sujeto al criterio y al tiempo de reacción de la "
           "persona, por lo que la velocidad y los límites no son repetibles. Es incompatible con la especificación de avance "
           "paramétrico y obliga a observar la zona del arco de forma continua."),
    leyenda="(1) barra en rotación, (2) oreja, (3) mando manual de velocidad, (4) ojo del operador y línea de visión y (5) marca de referencia en la barra.",
    prompt=("Vista isométrica de una barra horizontal que gira dentro del agujero de la oreja de acero descrita, con una flecha curva que "
            "indica la rotación y una marca de tiza en la barra. En primer plano, un mando de velocidad manual con una perilla grande. Un "
            "ojo estilizado, dibujado de forma esquemática, mira hacia la oreja con una línea de visión discontinua. Numeración: 1 barra, "
            "2 oreja, 3 mando manual, 4 ojo y línea de visión, 5 marca de referencia."),
    n=5, acento="ámbar (solo la línea de visión)"),
   dict(id="s5-3", nombre="Variador de frecuencia (VFD) con panel digital",
    texto=("Un variador de frecuencia regula la velocidad del motor de inducción, con arranque y parada en rampa que protegen la "
           "transmisión, y su panel permite fijar la velocidad sin programación. Es un equipo difundido, eficiente y de bajo costo. "
           "Por sí solo controla la rotación, pero no gestiona el avance axial ni sus límites, que requieren un control complementario."),
    leyenda="(1) variador de frecuencia, (2) panel con pantalla y perilla, (3) motor eléctrico, (4) cables de potencia y (5) alimentación de red.",
    prompt=("Vista isométrica de un variador de frecuencia compacto de montaje en pared, con un panel frontal que tiene una pantalla de "
            "siete segmentos encendida mostrando solo guiones, una perilla y cuatro botones sin rotular. Un cable sale por abajo hacia "
            "un motor eléctrico industrial y otro hacia un enchufe de red. Numeración: 1 variador, 2 panel, 3 motor, 4 cables de potencia, "
            "5 alimentación."),
    n=5, acento="verde (solo el panel)"),
   dict(id="s5-4", nombre="Microcontrolador con encoder y sensores inductivos",
    texto=("Una tarjeta con microcontrolador lee un encoder acoplado a la barra y sensores inductivos en los extremos de la carrera, y "
           "regula en lazo cerrado la velocidad de giro y la posición del avance. Ofrece buena exactitud a bajo costo, pero requiere "
           "programación y electrónica a medida, y debe protegerse con apantallamiento y filtrado frente a las perturbaciones "
           "electromagnéticas del arco, en especial durante el encendido por alta frecuencia de la soldadura TIG."),
    leyenda="(1) tarjeta con microcontrolador, (2) encoder rotativo, (3) sensores inductivos, (4) leva de detección en el carro y (5) barra.",
    prompt=("Vista isométrica de una barra horizontal con un encoder rotativo pequeño acoplado en su extremo. Debajo, un carro de avance "
            "sobre una guía lleva una leva metálica; en los dos extremos de la guía hay sensores inductivos cilíndricos roscados apuntando "
            "a la leva. Cables delgados llegan a una tarjeta electrónica con microcontrolador, dibujada como placa verde con componentes "
            "sin texto. Numeración: 1 tarjeta, 2 encoder, 3 sensores inductivos, 4 leva, 5 barra."),
    n=5, acento="verde (solo la tarjeta)"),
   dict(id="s5-5", nombre="Control por comandos de voz sin retroalimentación",
    texto=("Un módulo de reconocimiento de voz interpretaría órdenes habladas de arranque, velocidad y parada. La propuesta libera las manos "
           "del operador, pero el ruido de los talleres de mantenimiento dificulta el reconocimiento, la ausencia de sensores impide "
           "verificar la velocidad o la posición reales, y una orden mal interpretada compromete la seguridad del operario y de la pieza."),
    leyenda="(1) micrófono con módulo de reconocimiento, (2) ondas sonoras, (3) líneas de ruido ambiental, (4) motor y (5) barra.",
    prompt=("Vista isométrica de un micrófono pequeño sobre un módulo electrónico, del que salen ondas sonoras dibujadas como arcos "
            "concéntricos hacia un motor eléctrico acoplado a una barra horizontal. Alrededor, líneas en zigzag representan el ruido "
            "ambiental que se superpone a las ondas. No incluir personas ni texto. Numeración: 1 micrófono y módulo, 2 ondas sonoras, "
            "3 ruido ambiental, 4 motor, 5 barra."),
    n=5, acento="rojo (solo las líneas de ruido)"),
   dict(id="s5-6", nombre="Finales de carrera mecánicos y potenciómetro",
    texto=("Dos interruptores de final de carrera, accionados por una leva del carro, cortan el avance en los extremos, y un potenciómetro "
           "ajusta la velocidad mediante una señal analógica. Es una solución económica, sencilla y robusta. La precisión de la "
           "velocidad es limitada, los contactos mecánicos se desgastan con el uso y la carrera solo se modifica reubicando los "
           "interruptores."),
    leyenda="(1) guía lineal, (2) carro con leva, (3) finales de carrera de rodillo, (4) potenciómetro con perilla y (5) barra.",
    prompt=("Vista isométrica de una guía lineal paralela a una barra horizontal, con un carro que lleva una leva saliente. En cada extremo "
            "de la guía hay un interruptor de final de carrera con palanca y rodillo, dispuesto para que la leva lo accione. En primer "
            "plano, una caja pequeña con un potenciómetro de perilla grande, sin escala ni texto, conectada por un cable. Numeración: "
            "1 guía, 2 carro con leva, 3 finales de carrera, 4 potenciómetro, 5 barra."),
    n=5, acento="naranja (solo los interruptores)"),
  ]),
]

ENCABEZADO = r"""\section{Búsqueda interna de soluciones}
\label{sec:busqueda-interna}
% Versión 2 (26-10-2026, Claude). Generado con propuestas/08/generar_08.py.
% Cada ilustración se inserta sola: guardar la imagen de Gemini como
% 08-busqueda-interna/recursos/alt-sN-M.png y volver a compilar. Mientras el
% archivo no exista, se muestra el recuadro con el prompt correspondiente.
\providecommand{\figalternativa}[4]{%
  \begin{figure}[H]
    \centering
    \IfFileExists{08-busqueda-interna/recursos/alt-#1.png}{%
      \includegraphics[width=0.62\textwidth]{08-busqueda-interna/recursos/alt-#1.png}%
      \def\fuentealt{Fuente: Elaboración propia; ilustración generada con IA (Google Gemini).}}{%
      \fbox{\parbox{0.92\textwidth}{\footnotesize\textbf{Ilustración pendiente (alt-#1.png). Prompt para Gemini:} #4}}%
      \def\fuentealt{Fuente: Elaboración propia.}}
    \caption{#2 #3 \fuentealt}
    \label{fig:alt-#1}
  \end{figure}}

La búsqueda interna se realizó como una sesión de generación de ideas por subfunción, a partir de la descomposición funcional del sistema y del conocimiento del equipo. Para cada subfunción se propusieron seis alternativas, incluidas de forma deliberada algunas poco convencionales, porque ampliar el espacio de soluciones antes de filtrarlo reduce el riesgo de omitir conceptos valiosos \cite{intro-Ulrich2013}. Cada alternativa se describe por su principio de funcionamiento, la forma en que cumple el objetivo de la subfunción y sus limitaciones técnicas; la decisión de conservarla o descartarla se toma en la exploración sistemática (Sección~\ref{sec:exploracion}). Las ilustraciones son croquis conceptuales: muestran el principio de cada alternativa, no un diseño dimensionado.
"""

def tex():
    out = [ENCABEZADO]
    for sf in SUBFUNCIONES:
        out.append(f"\n\\subsection{{{sf['titulo']}}}\n\\textit{{Objetivo: {sf['objetivo']}}}\n\n{sf['intro']}\n")
        for a in sf["alts"]:
            code = "S" + a["id"][1:].replace("-", ".")
            prompt = PIEZA + " " + a["prompt"] if "oreja de acero descrita" in a["prompt"] else a["prompt"]
            prompt = prompt + " " + estilo(a["n"], a["acento"])
            out.append(f"\n\\paragraph{{{code} {a['nombre']}.}} {a['texto']}\n")
            out.append(f"\\figalternativa{{{a['id']}}}{{{code} {a['nombre']}:}}{{{a['leyenda']}}}{{{prompt}}}\n")
    return "".join(out)

def md():
    out = ["# Prompts para Gemini · Sección 08 (búsqueda interna)\n\n",
           "Generar cada imagen con Gemini, guardarla como `08-busqueda-interna/recursos/alt-sN-M.png` (nombre exacto) y volver a compilar: ",
           "el informe la inserta en lugar del recuadro. Si Gemini escribe texto dentro de la imagen, pedirle de nuevo: ",
           "\"sin ningún texto, solo los números en círculos\". La leyenda de cada número ya está en el pie de figura del informe.\n"]
    for sf in SUBFUNCIONES:
        out.append(f"\n## S{sf['num']} · {sf['titulo']}\n")
        for a in sf["alts"]:
            code = "S" + a["id"][1:].replace("-", ".")
            prompt = PIEZA + " " + a["prompt"] if "oreja de acero descrita" in a["prompt"] else a["prompt"]
            prompt = prompt + " " + estilo(a["n"], a["acento"])
            out.append(f"\n### {code} {a['nombre']} → `alt-{a['id']}.png`\n\n```\n{prompt}\n```\n\nLeyenda: {a['leyenda']}\n")
    return "".join(out).replace("\\textit{", "").replace("\\,", " ")

if __name__ == "__main__":
    d = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(d, "busqueda-interna.txt"), "w", encoding="utf-8") as f:
        f.write(tex())
    with open(os.path.join(d, "PROMPTS-GEMINI.md"), "w", encoding="utf-8") as f:
        f.write(md())
