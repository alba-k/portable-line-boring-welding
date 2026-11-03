# 03 · Decisiones de diseño: módulos B y D, dos motores en C, colector y fijación

**Estado:** ✅ Aplicadas (26-10-2026) · **Tomadas por:** Claude, por encargo de Yeison · **Revisar:** Julio
**Dónde están:** `2-solidworks/00-notas/ESPECIFICACION-MODULOS.md`, `2-solidworks/00-notas/BOM.csv` y Sección 12. Registro en `00-notas/MEJORAS.md` ("Ponerse al día con el cronograma").

Yeison dejó estas decisiones a criterio de Claude. Ya están en el informe, pero conviene que Julio las revise antes de modelar, porque definen las piezas.

## 3.1 Qué va en el módulo B y qué en el D
- **B = barra de mandrinar + collar con brida rígida** (centrador Ø50 h7, 4 pernos M6) **+ bloque portacuchilla**.
- **D = carro de avance axial con husillo.**
- **Por qué:** la "brida rígida con pernos axiales" del concepto AD es la sujeción de la herramienta, así que pertenece al conjunto barra-herramienta. El avance es otra función y se separa.
- **Alternativa descartada:** poner la brida en el módulo D junto al avance. Mezcla dos funciones y complica el FEA de la barra.

## 3.2 Dos configuraciones de motor en el módulo C
- **Mandrinado:** motor AC 0,75 kW + reductor, 10–190 rpm.
- **Recargue:** paso a paso NEMA 23 + planetario 1:20, 0,3–3,2 rpm.
- **Por qué:** la relación entre las dos velocidades es de ≈100:1 y un variador no cubre ese rango con par útil. En P1 el paso a paso se descartó por el par de corte, que en el recargue no existe. CLIMAX resuelve lo mismo con su unidad BW3000.
- **Alternativa descartada:** un solo motor AC con variador. No llega a 0,3 rpm con par estable.
- **Ventaja para la rúbrica:** el módulo C tiene dos **configuraciones** de SolidWorks (criterio "Manejo de configuraciones", 20 % de la práctica).

## 3.3 Paso de gas y corriente a la antorcha
- **Colector rotativo**, como en los equipos CLIMAX de recargue.
- **Respaldo para el prototipo:** giro limitado a ±1,5 vueltas.
- **Riesgo:** el colector no es común en el mercado local; para el informe basta modelarlo como componente comercial.

## 3.4 Fijación del equipo a la máquina
- Se **sueldan patines sacrificables de A36** y los soportes se atornillan a ellos.
- **Por qué:** justifica que el Modelo AD tenga portabilidad 3/5 (montaje y desmontaje repetible sin soldar la máquina cada vez). Cierra el punto 3 de "Lo que tienen que revisar" de `00-notas/MEJORAS.md`.

## Qué revisar (Julio)
- ¿Las piezas de B y D están bien repartidas para modelarlas entre los dos?
- ¿El NEMA 23 + planetario 1:20 da el par necesario para girar la barra con la antorcha? Ver `2-solidworks/analisis-fea/CASOS-DE-CARGA.md`.
