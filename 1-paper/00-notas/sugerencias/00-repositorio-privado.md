# 00 · Poner el repositorio en privado

**Estado:** 🟡 Abierta · **Decide:** Yeison (dueño del repo) · **Fecha:** 26-10-2026

## Situación
El repositorio `alba-k/portable-line-boring-welding` es **público**. En `1-paper/referencias/` se subieron PDF con derechos de autor:

- `01_Ulrich-Eppinger_2013_Diseno-y-desarrollo-de-productos-5ed.pdf`
- `01_Liou_2008_Rapid-Prototyping-and-Engineering-Applications.pdf`
- `material-del-curso/Curso_04_Generacion-de-conceptos.pdf` y `Curso_05_Seleccion-de-conceptos.pdf` (diapositivas del docente)

Mientras el repo sea público, cualquiera puede descargarlos.

## Alternativas

| Opción | Qué implica | A favor | En contra |
|---|---|---|---|
| **A. Repo privado** (recomendada) | GitHub → *Settings → General → Danger Zone → Change visibility → Private* | Un solo clic. Julio mantiene el acceso como colaborador. Los PDF se quedan para los dos. | El docente no puede verlo sin invitación (se le puede agregar como colaborador si lo pide). |
| B. Sacar los PDF del repo | `git rm --cached` de esos archivos y agregarlos al `.gitignore` | El repo puede seguir público. | Julio ya no los recibe por git, y siguen en el historial de commits anteriores. |

## Recomendación
Opción **A**. Es reversible y no cambia nada del trabajo.

## Para Julio
Nada que hacer. Si el repo pasa a privado, sigue entrando igual con su cuenta.
