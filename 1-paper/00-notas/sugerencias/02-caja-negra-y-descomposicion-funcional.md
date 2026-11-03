# 02 · Caja negra y descomposición funcional (Sección 06)

**Estado:** ✅ Aplicada el 02-11-2026 con MIG en lugar de TIG · **Decide:** el equipo · **Fecha:** 26-10-2026
**Propuesta completa:** `1-paper/00-notas/propuestas/06/PROPUESTA.md` (texto nuevo en `1-paper/00-notas/propuestas/06/descomposicion-funcional.txt`, vistas previas en `vista-previa-caja-negra.png` y `vista-previa-descomposicion.png`)

## Veredicto sobre la versión actual (según Ulrich y Eppinger, 5.ª ed.)

**Lo que está bien**
- Entradas y salidas separadas; la señal ya va con línea discontinua.
- La mayoría de las subfunciones usa verbo + sustantivo y coincide con los cinco árboles de la Sección 09.
- La cadena de energía (transformar → transmitir → dirigir) es lógica.

**Lo que hay que corregir**
1. **Faltan los procesos principales.** Ninguna subfunción transforma la pieza ("remover material", "depositar material de aporte").
2. **La caja negra nombra una solución** ("Pistola de reparación del alojamiento"). Debe decir la función global: *Reacondicionar alojamiento desgastado*.
3. **No se distinguen los tipos de flujo:** material = línea gruesa, energía = línea delgada, señal = discontinua. En la caja negra todas las entradas se juntan en una flecha.
4. **Flujos incompletos:** falta la energía de soldadura (fuente externa), la fuerza del operador en el montaje y las salidas secundarias (viruta, escoria y humos, calor). La "herramienta" no es un flujo, es parte del sistema.
5. **El avance axial sale de la misma rotación**, pero el concepto AD tiene un accionamiento de avance propio (módulo D) sincronizado por encoder; no hay retroalimentación.
6. **Nombres inconsistentes y erratas:** "Señal de accionamiento" / "Parámetros del operador"; "Herramienta" / "Herramientas"; "alcence", "heramienta", "maquina", "energia electrica".

## Propuesta
- Los **dos diagramas se rehicieron en TikZ** dentro del `.txt` (no dependen de imágenes; compila sin errores).
- Caja negra con 7 entradas y 6 salidas clasificadas, leyenda y tabla de flujos.
- Diagrama con 15 subfunciones etiquetadas S1–S5 (= árboles de la 09) o P (proceso principal), cadenas separadas de rotación y avance, y lazo de medición que habilita el arco.
- En `Mandriladora.tex`: `\usetikzlibrary{babel}` → `\usetikzlibrary{babel,arrows.meta}`.
- Opcional: pasar a verbo dos títulos de la 09 ("Transformar y transmitir energía", "Sujetar herramienta").

## Qué revisar (Julio)
- Que las 15 subfunciones representen bien la máquina que van a modelar.
- La propuesta asume TIG como proceso de recargue: si se elige MIG (sugerencia 01), cambia la entrada "material de aporte" y el texto del proceso P.
