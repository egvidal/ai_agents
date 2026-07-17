# Agentic AI Orchestration — Curso personalizado

**Objetivo del curso:** aprender a crear y configurar agentes (Claude Code y GitHub Copilot), usando tools y plataformas de Agentic AI, para construir proyectos donde múltiples agentes interactúen de forma autónoma dada una instrucción inicial y un contexto.

**Contexto del alumno:**
- Lenguaje principal: Ansible (secundario: Python)
- Caso de estudio a lo largo del curso: proyecto de playbooks de test para ejecución de ad-hoc commands en Linux, Windows e IOS/Nexus devices
- Nivel inicial (test diagnóstico): 10/10 (100%) — conocimiento sólido de conceptos base

---

## Syllabus completo

| # | Módulo | Contenido clave | Estado |
|---|--------|------------------|--------|
| 1 | Arquitecturas de orquestación multi-agente | Patrones: orchestrator-worker, pipeline, blackboard, peer-to-peer; patrones híbridos | ✅ Completado |
| 2 | Claude Code en profundidad | Subagents, CLAUDE.md, hooks, skills, agent teams | ✅ Completado |
| 3 | MCP servers — diseño e implementación | Construcción de un servidor MCP propio (inventarios, ejecución de playbooks, vaults) | ✅ Completado |
| 4 | Copilot agent mode + Extensions | Custom instructions, agent mode, Custom Agents, Agent Skills, MCP, hooks, comparación con Claude Code | ✅ Completado |
| 5 | Comunicación entre agentes | Paso de contexto, formatos de mensajes, memoria compartida vs aislada, evitar propagación de errores, A2A | ✅ Completado |
| 6 | Control de autonomía y guardrails | Modos de permisos, reglas granulares, sandboxing, rollback, auditoría | ✅ Completado |
| 7 | Caso integrador | Proyecto final: pipeline de agentes Claude Code + MCP + Copilot sobre el proyecto Ansible real | ✅ Completado |

---

## Test diagnóstico inicial

**Resultado: 10/10 (100%)**

| Tema | Resultado |
|------|-----------|
| Conceptos generales | 1/1 |
| MCP | 1/1 |
| Claude Code | 2/2 |
| Copilot | 2/2 |
| Orquestación | 2/2 |
| Tool use | 1/1 |
| Autonomía y control | 1/1 |

---

## Módulo 1: Arquitecturas de orquestación multi-agente

### ¿Por qué importa la arquitectura antes que las tools?

Elegir el patrón arquitectónico correcto antes de tocar Claude Code, MCP o Copilot evita el problema más común en sistemas multi-agente: agentes que se pisan, pérdida de contexto, o errores que se amplifican en cadena.

### Los 4 patrones fundamentales

**1. Orchestrator-worker (jerárquico)**
Un agente orquestador recibe la instrucción inicial, la descompone en subtareas, y delega cada una a un worker especializado. El orquestador consolida resultados y decide próximos pasos.
- Caso aplicado: orquestador recibe "validar conectividad y ejecución de comandos en el inventario X" → delega a worker Linux, worker Windows (WinRM) y worker de red (IOS/Nexus).
- Ventaja: aislamiento claro de contexto por worker (reduce alucinaciones/confusión).
- Desventaja: el orquestador es cuello de botella si no maneja bien fallos parciales.

**2. Pipeline secuencial**
Los agentes se ejecutan uno tras otro, cada uno consumiendo la salida del anterior. Orden fijo, sin paralelismo.
- Ejemplo: Agente A genera inventario dinámico → Agente B valida sintaxis de playbooks → Agente C ejecuta y reporta.
- Ventaja: simple de razonar y debuggear.
- Desventaja: no aprovecha paralelismo; un fallo temprano bloquea todo.

**3. Blackboard (pizarra compartida)**
No hay jerarquía fija. Los agentes leen/escriben en un espacio de estado compartido, y actúan cuando su expertise aplica al estado actual.
- Ejemplo: blackboard con resultados por host; un "analista de fallas" se activa solo cuando aparecen errores, sin que nadie se lo pida.
- Ventaja: flexible ante problemas donde no se sabe de antemano qué expertise hace falta.
- Desventaja: difícil de controlar y auditar — encaja mal con requisitos de autonomía controlada.

**4. Peer-to-peer**
Agentes de igual jerarquía se comunican directamente, negociando quién hace qué, sin orquestador central.
- Ventaja: descentralizado, resiliente a caída de un nodo central.
- Desventaja: tiende a generar loops de comunicación costosos en tokens; poco usado hoy en herramientas de desarrollo (Claude Code, Copilot).

### Regla práctica de selección

- Tareas independientes y especializadas → **orchestrator-worker** (caso Linux/Windows/Red: elección natural).
- Etapas obligatoriamente secuenciales → **pipeline**.
- Comportamiento emergente, expertise no predecible de antemano → **blackboard** (usar con cautela, difícil de auditar).
- Resiliencia sin punto único de fallo, tolerando más complejidad de coordinación → **peer-to-peer**.

Para el caso de validación multiplataforma: **orchestrator-worker** aísla el contexto de cada plataforma, permite paralelismo real, y mantiene un punto de control central para auditoría.

**Detalle clave a retomar en el Módulo 6:** el orquestador necesita una estrategia explícita para fallos parciales (¿si Windows falla pero Linux y red no, seguimos, reintentamos o abortamos todo?).

### Patrones híbridos y combinaciones en sistemas reales

En la práctica casi nunca se usa un patrón puro — se combinan según qué problema resuelve cada capa.

**1. Orchestrator-worker + pipeline anidado**
El patrón orchestrator-worker resuelve "quién" hace cada tarea; no dice "cómo" cada worker ejecuta la suya internamente. Cada worker suele ser en sí mismo un mini-pipeline secuencial.
- Ejemplo: el worker de Linux sigue internamente: conectar → ejecutar → reportar.
- El patrón se elige por nivel de abstracción: a nivel "quién delega a quién" es jerárquico; a nivel "cómo cada agente cumple su tarea" puede ser secuencial (o incluso otro sub-orquestador si la tarea es compleja).

**2. Orchestrator-worker + blackboard para manejo de excepciones**
Se usa orchestrator-worker para la ejecución normal, y se agrega un agente observador tipo blackboard que no participa del flujo de control — solo lee el estado compartido (resultados de cada worker) y se activa únicamente cuando detecta un patrón de fallo.
- El observador no está en el camino crítico: los pasos del pipeline se ejecutan igual exista o no el observador.
- Separa responsabilidades: el orquestador conoce la lógica de delegación; el observador conoce la lógica de diagnóstico de fallas. Evita que el prompt del orquestador crezca indefinidamente con reglas de troubleshooting por plataforma.

**3. Fan-out/fan-in con agregación separada del orquestador**
En vez de que el orquestador consolide resultados, se delega esa función a un agente agregador dedicado — útil cuando la consolidación es compleja (ej. reporte human-readable comparando formatos de salida nativos de Linux/Windows/Red). El orquestador dispara el fan-out; el fan-in lo hace otro agente.

### Trade-offs de agregar complejidad

Cada patrón adicional combinado suma:
- Más tokens/latencia (más llamadas al modelo = más costo y tiempo).
- Más superficie de fallo (más agentes = más lugares donde algo puede fallar).
- Más dificultad de debugging (falsos positivos del observador, mezclas incorrectas del agregador).

**Regla práctica:** empezar con el patrón más simple que resuelva el problema, y sumar complejidad (pipeline anidado, blackboard, agregador) solo con evidencia concreta de que el patrón simple no alcanza — no por anticipación especulativa.

Para el proyecto Ansible: arrancar con orchestrator-worker puro + pipeline interno simple; agregar el observador de excepciones solo si aparecen fallos ambiguos que requieran diagnóstico cruzado entre plataformas.

---

## Test Módulo 1: Arquitecturas de orquestación

**Resultado: 8/8 (100%)**

1. ¿Cuál es el patrón más adecuado cuando las subtareas son independientes y requieren expertise especializado sin solapamiento?
   - Peer-to-peer / **Orchestrator-worker (correcta)** / Blackboard puro / Pipeline secuencial

2. Verdadero o falso: en un pipeline secuencial, un fallo en la primera etapa no afecta a las etapas posteriores.
   - Verdadero / **Falso (correcta)**

3. En el patrón blackboard, ¿qué distingue a un agente observador de un worker convencional?
   - El observador ejecuta siempre antes que los workers / **El observador lee estado compartido y actúa solo cuando detecta un patrón relevante, sin estar en el camino crítico (correcta)** / El observador reemplaza al orquestador / El observador no puede acceder a los resultados de los workers

4. ¿Por qué separar la función de agregación/consolidación en un agente dedicado, en vez de dejarla en el orquestador?
   - Porque el orquestador no puede recibir resultados de workers / **Porque mantiene al orquestador simple cuando la lógica de consolidación es compleja (correcta)** / Porque es obligatorio por especificación de MCP / Porque reduce a cero el uso de tokens

5. Verdadero o falso: combinar patrones siempre mejora el rendimiento y nunca agrega riesgo.
   - Verdadero / **Falso (correcta)**

6. ¿Cuál es la regla práctica recomendada para decidir cuánta complejidad arquitectónica usar?
   - Usar siempre el patrón más complejo por anticipación / **Empezar simple y sumar complejidad solo con evidencia concreta (correcta)** / Elegir al azar según presupuesto de tokens / Usar peer-to-peer por defecto

7. En un escenario orchestrator-worker con 3 workers (Linux, Windows, Red), ¿qué estrategia debería definir explícitamente el orquestador?
   - Ignorar fallos parciales y reportar siempre éxito / **Qué hacer si un worker falla mientras los otros tienen éxito (correcta)** / Ejecutar los tres workers estrictamente secuencial / Delegar la decisión al usuario en tiempo real sin lógica propia

8. ¿Qué riesgo principal introduce agregar más agentes especializados a una arquitectura?
   - Ninguno, siempre simplifican / **Mayor latencia/costo en tokens y mayor superficie de fallo, dificultando el debugging (correcta)** / Elimina la necesidad de logging / El sistema deja de poder usar MCP

---

## Módulo 2: Claude Code en profundidad

*Fuente: documentación oficial de Claude Code (code.claude.com/docs), consultada el 14 de julio de 2026.*

### Subagents: la implementación concreta de orchestrator-worker

Cada subagent corre en su propia ventana de contexto, con system prompt, tools y permisos independientes. No ve el historial de la conversación principal ni los archivos ya leídos — arranca "limpio". Esto es el aislamiento de contexto que buscábamos en el Módulo 1.

Se definen como archivos markdown con frontmatter YAML:

```yaml
---
name: linux-worker
description: Ejecuta ad-hoc commands de Ansible sobre hosts Linux vía SSH. Usar para validación de conectividad y comandos en el inventario Linux.
tools: Bash, Read, Grep
model: haiku
---

Sos un especialista en ejecución de ad-hoc commands de Ansible sobre Linux.
Ejecutá el comando solicitado, capturá stdout/stderr/rc, y reportá
un resumen estructurado: host, comando, resultado, tiempo de ejecución.
No modifiques inventarios ni playbooks — solo ejecutás y reportás.
```

Campos clave del frontmatter: `tools`/`disallowedTools` (restricción de herramientas), `model` (sonnet/opus/haiku/inherit), `permissionMode`, `mcpServers` (servidores MCP exclusivos del subagent), `memory` (memoria persistente: `user`/`project`/`local`), `hooks` (hooks scopeados al subagent).

Ubicación según scope: `.claude/agents/` (proyecto, versionable en git) o `~/.claude/agents/` (personal, todos tus proyectos).

Invocación: automática (Claude decide según la `description`), por @-mention (`@linux-worker`), o sesión completa (`--agent nombre`).

Aplicado al caso Ansible: orquestador = sesión principal; `linux-worker`, `windows-worker`, `network-worker` = subagents con tools restringidas a Bash/Read/Grep, cada uno devolviendo solo un resumen estructurado (no logs crudos) a la sesión principal.

### Memoria: CLAUDE.md, auto memory y memoria de subagents

| | CLAUDE.md | Auto memory |
|---|---|---|
| Quién lo escribe | El usuario | Claude, automáticamente |
| Contenido | Instrucciones y reglas | Aprendizajes y patrones descubiertos |
| Uso típico | Convenciones de código, arquitectura, comandos de build | Insights de debugging, preferencias detectadas |

CLAUDE.md se carga siempre, en texto completo (se recomienda <200 líneas). Auto memory se guarda en `~/.claude/projects/<project>/memory/` y solo carga las primeras 200 líneas o 25KB de `MEMORY.md` al inicio.

Los subagents pueden tener memoria propia con `memory: project` en su frontmatter — persiste entre sesiones y es versionable en git. Útil para que, por ejemplo, `network-worker` vaya acumulando notas sobre particularidades de cada modelo de switch.

Importante: CLAUDE.md y auto memory son **contexto, no configuración forzada**. Claude puede no seguirlos al 100%. Para reglas que deben cumplirse siempre, usar hooks.

### Hooks: control determinístico (el guardrail que identificaste en el test)

Los hooks son comandos que se ejecutan automáticamente en puntos fijos del ciclo de vida de la sesión — no dependen de que el modelo "decida" ejecutarlos. Se configuran en un archivo de settings (`.claude/settings.json` para el proyecto, `~/.claude/settings.json` para todas tus sesiones).

El evento más relevante para control de acciones es `PreToolUse`, que puede bloquear una tool call antes de que se ejecute (exit code 2 = bloquear):

```bash
#!/bin/bash
INPUT=$(cat)
COMMAND=$(echo "$INPUT" | jq -r '.tool_input.command // empty')

# Bloquea cualquier módulo de Ansible que no sea de solo lectura
if echo "$COMMAND" | grep -iE '(ansible|command|shell).*(reboot|shutdown|reset)' > /dev/null; then
  echo "Bloqueado: comando destructivo no permitido en validación" >&2
  exit 2
fi
exit 0
```

Otros eventos relevantes: `SessionStart` (inyectar contexto al iniciar), `SubagentStart`/`SubagentStop` (lifecycle de subagents), `Stop` (verificación antes de que Claude termine, útil para validar con un hook de tipo `agent` que corrió toda la suite de tests).

Esto es exactamente el guardrail anticipado en el Módulo 1 para manejo de fallos: garantiza que ciertas acciones nunca ocurren, sin importar el razonamiento del modelo.

### Hooks avanzados: prompt-based y agent-based (validación con criterio)

Los hooks `command` (vistos arriba) son deterministas: un script decide con exit code, sin modelo de por medio. Para decisiones que requieren juicio, existen dos tipos adicionales:

**Prompt-based hooks (`type: "prompt"`)**: Claude Code manda el prompt + datos del evento a un modelo (Haiku por defecto, configurable) que devuelve `{"ok": true/false, "reason": "..."}`. Útil cuando los datos del evento alcanzan para juzgar pero la regla necesita interpretación.

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "prompt",
            "prompt": "Revisá si se validaron los tres tipos de host (Linux, Windows, IOS/Nexus) del inventario solicitado. Si falta alguno, respondé {\"ok\": false, \"reason\": \"qué falta y por qué\"}."
          }
        ]
      }
    ]
  }
}
```

**Agent-based hooks (`type: "agent"`, experimental)**: spawnea un subagent completo con acceso a tools (hasta 50 turnos, 60s de timeout por defecto) para verificar contra el estado real del sistema antes de decidir.

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "agent",
            "prompt": "Verificá que el ad-hoc command se ejecutó exitosamente contra todos los hosts del inventario. Corré 'ansible-inventory --list' y compará contra los resultados reportados.",
            "timeout": 120
          }
        ]
      }
    ]
  }
}
```

Regla práctica (de la documentación oficial): usar `command` para reglas binarias verificables con lógica simple (costo ínfimo); `prompt` cuando los datos del evento alcanzan pero hace falta interpretación (costo bajo, una llamada a Haiku); `agent` cuando hace falta inspeccionar el estado real del código/sistema (costo alto, subagent completo). Agent hooks son experimentales — en producción, priorizar `command` siempre que la regla se pueda expresar de forma determinista.

### Skills avanzados: fork, argumentos e inyección de contexto dinámico

**`context: fork`**: por defecto un skill corre inline (ve el historial de la conversación). Con `context: fork`, el contenido del skill se convierte en el prompt de un subagent nuevo y aislado; el campo `agent` elige qué tipo lo ejecuta (`Explore`, `Plan`, `general-purpose`, o uno custom). Solo tiene sentido si el skill contiene una tarea accionable, no simples guías de estilo.

**Argumentos**: `$ARGUMENTS` (string completo), `$ARGUMENTS[N]`/`$N` (por posición), o `$nombre` si se declara `arguments: [platform, command]` en el frontmatter.

**Inyección de contexto dinámico** (`` !`comando` ``): ejecuta un comando de shell antes de que Claude vea el contenido — reemplaza el placeholder con la salida real. Es preprocessing puro, garantiza que el skill trabaje con el estado real del sistema.

Ejemplo combinando las tres, aplicado al caso Ansible — un solo skill parametrizado que reemplaza los tres subagents por plataforma:

```yaml
---
name: validate-platform
description: Valida un ad-hoc command contra un grupo de hosts del inventario Ansible
arguments: [platform, command]
context: fork
agent: general-purpose
allowed-tools: Bash(ansible *)
---

## Inventario actual
!`ansible-inventory --graph`

## Tarea
Ejecutá el comando "$command" contra el grupo "$platform" del inventario
de arriba usando: ansible $platform -m shell -a "$command"
Reportá resultado por host: éxito/fallo, stdout relevante, tiempo de ejecución.
```

Invocación: `/validate-platform windows "Get-Service | Where-Object Status -eq Running"`. Trade-off vs. tres subagents separados: más DRY (un solo archivo, `$platform` como variable), pero se pierde la posibilidad de dar a cada plataforma un system prompt completamente distinto — evaluar según cuánto difiera realmente la lógica entre Linux, Windows y red.

### Skills: encapsulando el pipeline interno de cada worker

Un skill es un procedimiento reutilizable (`SKILL.md` con frontmatter YAML) que se carga solo cuando se invoca — a diferencia de CLAUDE.md, que carga siempre. Ideal para encapsular el pipeline interno de 3 pasos visto en el Módulo 1 (conectar → ejecutar → reportar) una sola vez, en vez de repetirlo en cada subagent.

Campos relevantes: `disable-model-invocation: true` (solo invocación manual, para acciones con efectos secundarios), `context: fork` (correr el skill en un subagent aislado), `allowed-tools` (pre-aprobar tools sin pedir permiso).

### Agent teams: cuando subagents no alcanzan

Los subagents corren dentro de la misma sesión y comparten su ciclo de vida. Para paralelismo real con contextos completamente independientes que se comunican entre sí (más cerca de peer-to-peer del Módulo 1), Claude Code ofrece **agent teams**: varios agentes simultáneos, cada uno con contexto propio, que pueden enviarse mensajes directamente.

Para el caso Ansible (3 plataformas independientes que no necesitan hablarse entre sí), subagents es suficiente. Agent teams tendría sentido para tareas genuinamente independientes corriendo en paralelo, como una revisión de código simultánea con la investigación de un bug no relacionado.

### Auto memory en profundidad: qué guarda y cómo auditarlo

Claude no guarda algo en cada sesión — evalúa si sería útil en una conversación futura antes de escribirlo (comandos de build, insights de debugging, decisiones de arquitectura, preferencias de estilo, correcciones de workflow). No es un log completo, es curaduría activa.

**Estructura de almacenamiento**:
```
~/.claude/projects/<project>/memory/
├── MEMORY.md          # índice conciso, se carga en cada sesión
├── debugging.md        # notas detalladas de patrones de debugging
├── api-conventions.md  # decisiones de diseño
└── ...
```
`<project>` se deriva del repo git (todos los worktrees comparten un directorio). Solo `MEMORY.md` se carga al inicio (primeras 200 líneas o 25KB); los archivos de tema se leen bajo demanda.

**Diferencia clave con memoria de subagent**: auto memory es **local a la máquina**, no se comparte entre máquinas ni es versionable en git. La memoria de subagent con `memory: project` (vista antes) sí vive dentro del repo en `.claude/agent-memory/` y es compartible con el equipo vía control de versiones.

**Auditar y editar**: todo es markdown plano. El comando `/memory` lista los archivos CLAUDE.md/rules/auto memory cargados y da acceso directo a la carpeta de auto memory para editar en el editor. Pedir explícitamente "recordá que..." va a auto memory; pedir "agregá esto al CLAUDE.md" va al archivo versionado y compartido con el equipo.

**Troubleshooting relevante**: instrucciones que "desaparecen" tras un `/compact` — el CLAUDE.md de la raíz sobrevive a la compactación (se relee del disco), pero los CLAUDE.md anidados en subdirectorios no se reinyectan automáticamente. Desactivar auto memory: `/memory` → toggle, `"autoMemoryEnabled": false` en settings, o `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`.

Patrón recomendado por la documentación: pedirle a Claude que consulte su memoria antes de empezar una tarea recurrente, y que la actualice al terminar — construye una base de conocimiento institucional sin mantenimiento manual.

### Comparación detallada: subagents vs fork vs agent teams

| | Subagent | Fork | Agent team |
|---|---|---|---|
| Contexto inicial | Fresco, aislado — no ve la conversación principal | Hereda toda la conversación hasta ese momento | Fresco, aislado — sesión Claude Code completa e independiente |
| Comunicación | Solo reporta resultado final al agente principal | Solo su resultado final vuelve a la conversación | Teammates se mensajean entre sí directamente, sin pasar por el líder |
| Coordinación | El agente principal maneja todo el trabajo | Lanzado para una tarea puntual | Lista de tareas compartida, auto-asignación |
| Costo en tokens | Bajo — resultado resumido | Bajo — reusa el prompt cache de la conversación | Alto — cada teammate es una instancia Claude completa |
| Mejor para | Tareas focalizadas, solo importa el resultado | Tarea lateral que necesita el contexto ya construido | Trabajo que requiere discusión y coordinación entre pares |
| Estado | Estable, producción | Estable desde v2.1.117 | Experimental, deshabilitado por defecto (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS`) |

**Fork** es lo opuesto de un subagent en cuanto a contexto: hereda todo (system prompt, tools, modelo, historial completo). Útil para una tarea lateral donde reconstruir el contexto desde cero sería más caro que reusar lo ya construido — ej. `/fork "investigá por qué el host db-lnx-03 viene fallando"` en medio de una sesión larga.

**Agent teams** es lo más cercano a peer-to-peer del Módulo 1: cada teammate es una sesión Claude Code independiente que se comunica con otros por `SendMessage` sin pasar por el líder, coordinándose vía una lista de tareas compartida. Fuerte para investigación con hipótesis en competencia o revisión paralela por distintos criterios; agrega overhead de coordinación y token cost significativamente mayor.

**Para el caso Ansible**: subagents sigue siendo la elección correcta — Linux, Windows y Red son investigaciones independientes que no necesitan discutir entre sí, coherente con la regla del Módulo 1 de no sumar complejidad sin evidencia de que haga falta. Agent teams tendría sentido solo en un escenario de diagnóstico más sofisticado (ej. hipótesis en competencia ante un fallo ambiguo de red), no en la validación rutinaria.

### Mapeo directo Módulo 1 → Módulo 2

| Concepto Módulo 1 | Mecanismo en Claude Code |
|---|---|
| Orquestador | Sesión principal de Claude Code |
| Worker especializado con contexto aislado | Subagent (`.claude/agents/*.md`) |
| Pipeline interno del worker | Skill (`SKILL.md`) invocado por el subagent |
| Guardrail de autonomía / fallos parciales | Hook `PreToolUse` / `Stop` |
| Conocimiento acumulado entre sesiones | CLAUDE.md (reglas) + auto memory / memoria de subagent (aprendizajes) |
| Peer-to-peer / paralelismo independiente | Agent teams |

---

## Test Módulo 2: Claude Code en profundidad

**Resultado: 10/10 (100%)**

1. ¿Qué característica distingue a un subagent de la conversación principal en Claude Code?
   - Comparte exactamente el mismo contexto que la sesión principal / **Corre en su propia ventana de contexto, sin ver el historial de la conversación principal (correcta)** / No puede tener restricciones de tools / Solo puede ser invocado por otro subagent

2. ¿Qué campo del frontmatter de un subagent restringe qué herramientas puede usar?
   - model / **tools / disallowedTools (correcta)** / memory / description

3. Verdadero o falso: CLAUDE.md garantiza que una regla se cumpla siempre, sin excepciones.
   - Verdadero / **Falso (correcta)**

4. ¿Qué mecanismo usarías para bloquear de forma determinista un comando destructivo antes de que se ejecute?
   - **Un hook command con evento PreToolUse (correcta)** / Auto memory / Un CLAUDE.md más detallado / Un subagent con menos tools

5. ¿Cuál es la diferencia clave entre un hook 'prompt' y un hook 'agent'?
   - El hook 'prompt' nunca puede bloquear una acción / **El hook 'agent' puede inspeccionar el estado real del sistema con tools; el 'prompt' solo evalúa los datos del evento con un modelo (correcta)** / El hook 'agent' es siempre más barato que el 'prompt' / No hay diferencia funcional entre ambos

6. En un skill, ¿qué logra la sintaxis `` !`comando` ``?
   - Ejecuta el comando después de que Claude responde / **Ejecuta el comando antes de que Claude vea el contenido, inyectando la salida real como contexto (correcta)** / Le pide permiso al usuario para ejecutar el comando / Solo funciona dentro de subagents, no de skills

7. ¿Qué habilita `context: fork` en un skill?
   - **Que el skill se ejecute en un subagent aislado en vez de inline en la conversación (correcta)** / Que el skill se repita automáticamente en cada sesión / Que el skill ignore los argumentos recibidos / Que el skill se comparta automáticamente entre máquinas

8. ¿Qué diferencia principal existe entre auto memory y la memoria de un subagent (`memory: project`)?
   - Son exactamente lo mismo, solo cambia el nombre / **Auto memory es local a la máquina; la memoria de subagent vive en el repo y es versionable en git (correcta)** / Auto memory se comparte entre máquinas por defecto; la de subagent no / La memoria de subagent nunca puede editarse manualmente

9. Verdadero o falso: los agent teams son una funcionalidad estable y habilitada por defecto en Claude Code.
   - Verdadero / **Falso (correcta)**

10. ¿Cuál es la diferencia central entre subagents y agent teams en cuanto a comunicación?
    - **Los subagents solo reportan resultado al agente principal; en agent teams los teammates se mensajean directamente entre sí (correcta)** / Los agent teams no pueden comunicarse entre sí, solo con el líder / Los subagents pueden mensajearse libremente entre ellos igual que agent teams / No hay diferencia, ambos usan el mismo mecanismo de mensajería

---

## Módulo 3: MCP servers — diseño e implementación

*Fuente: documentación oficial de modelcontextprotocol.io y code.claude.com/docs, consultada el 15 de julio de 2026.*

### Los 3 tipos de capacidad que expone un servidor MCP

1. **Tools**: funciones que el LLM puede invocar (con aprobación del usuario).
2. **Resources**: datos tipo archivo que el cliente puede leer (respuestas de API, contenido de archivos).
3. **Prompts**: templates pre-escritos para tareas específicas.

Para el caso Ansible: **tools** para ejecutar ad-hoc commands, **resources** para exponer el inventario como algo consultable sin ejecutar nada.

### Construyendo el servidor con Python (FastMCP)

```python
from typing import Any
import subprocess
import json

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("ansible-runner")

@mcp.tool()
async def run_adhoc_command(platform_group: str, module: str, module_args: str) -> str:
    """Ejecuta un ad-hoc command de Ansible contra un grupo del inventario.

    Args:
        platform_group: Grupo del inventario (linux, windows, network)
        module: Módulo de Ansible a usar (ej. shell, win_shell, ios_command)
        module_args: Argumentos del módulo, como string
    """
    ALLOWED_MODULES = {"shell", "command", "win_shell", "win_command", "ios_command"}
    if module not in ALLOWED_MODULES:
        return f"Módulo '{module}' no permitido. Permitidos: {ALLOWED_MODULES}"

    result = subprocess.run(
        ["ansible", platform_group, "-m", module, "-a", module_args],
        capture_output=True, text=True, timeout=60
    )
    return result.stdout if result.returncode == 0 else f"Error: {result.stderr}"


@mcp.resource("ansible://inventory/{group}")
async def get_inventory(group: str) -> str:
    """Expone el inventario de un grupo como recurso consultable, sin ejecutar nada."""
    result = subprocess.run(
        ["ansible-inventory", "--list", "-l", group],
        capture_output=True, text=True
    )
    return result.stdout


def main():
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()
```

Decisiones de diseño deliberadas: `subprocess.run` con lista de argumentos (nunca `shell=True` con string concatenado, para evitar inyección de comandos) y allowlist de módulos explícita a nivel de código dentro del tool — defensa en profundidad, no depender solo del prompt del subagent que lo invoca.

### Conectando el servidor a Claude Code: scopes

| Scope | Dónde vive | Alcance |
|---|---|---|
| local (default) | `~/.claude.json`, ligado a la ruta del proyecto | Solo el usuario, solo ese proyecto — no versionable |
| user | Config de usuario | Todos los proyectos del usuario, personal |
| project | `.mcp.json` en la raíz del repo | Compartido con el equipo vía git |

Para el servidor `ansible-runner`, scope **project** es la elección correcta — versionado junto con el código:

```bash
claude mcp add ansible-runner --scope project -- python ansible_mcp_server.py
```

### Transportes

- **stdio**: servidor como proceso local, comunicación por stdin/stdout — adecuado cuando Ansible y el inventario viven en la misma máquina que ejecuta Claude Code.
- **HTTP**: para servidores remotos expuestos por URL (ej. ejecución centralizada de Ansible en un servidor dedicado).
- SSE es el transporte remoto anterior, deprecado a favor de HTTP para servidores nuevos.

### Conectando con Módulo 2: MCP + subagents + hooks

- El subagent `network-worker` puede tener `mcpServers: [ansible-runner]` en su frontmatter, restringiendo el acceso a este servidor solo a ese worker.
- Los tools MCP siguen el patrón de nombre `mcp__ansible-runner__run_adhoc_command` — así se referencian en el `tools` allowlist de un subagent o en el matcher de un hook `PreToolUse`. El hook determinista del Módulo 2 puede interceptar llamadas al tool MCP igual que un comando Bash.
- Claude Code avisa cuando el output de un tool MCP supera 10.000 tokens, con límite configurable por `MAX_MCP_OUTPUT_TOKENS` (25.000 por defecto) — conviene que el servidor trunque/resuma antes de devolver, en vez de confiar en ese límite.

### Servidor multi-tool: inventarios dinámicos y vaults

**Principio rector**: las credenciales sensibles y la lógica compleja quedan contenidas dentro del servidor, corriendo en el entorno de confianza — nunca en el contexto del modelo. El servidor resuelve el vault de Ansible internamente; el modelo nunca ve la vault password ni el contenido descifrado, solo el resultado de la operación.

```python
import os
import subprocess
import json
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("ansible-ops")

# La vault password vive solo como variable de entorno del proceso del servidor,
# nunca como parámetro de ningún tool.
VAULT_PASSWORD_FILE = os.environ["ANSIBLE_VAULT_PASSWORD_FILE"]

@mcp.resource("ansible://inventory/groups")
async def list_inventory_groups() -> str:
    """Lista los grupos disponibles en el inventario dinámico."""
    result = subprocess.run(["ansible-inventory", "--list"], capture_output=True, text=True)
    data = json.loads(result.stdout)
    return json.dumps([k for k in data.keys() if k not in ("_meta", "all")])

@mcp.resource("ansible://inventory/{group}/hosts")
async def get_group_hosts(group: str) -> str:
    """Lista hosts de un grupo, con variables vault sanitizadas."""
    result = subprocess.run(["ansible-inventory", "--list", "-l", group], capture_output=True, text=True)
    data = json.loads(result.stdout)
    _redact_vault_values(data)
    return json.dumps(data)

@mcp.tool()
async def run_adhoc_command(group: str, module: str, module_args: str) -> str:
    """Ejecuta un ad-hoc command. La vault password se resuelve internamente."""
    ALLOWED_MODULES = {"shell", "command", "win_shell", "win_command", "ios_command"}
    if module not in ALLOWED_MODULES:
        return f"Módulo '{module}' no permitido."
    result = subprocess.run(
        ["ansible", group, "-m", module, "-a", module_args, "--vault-password-file", VAULT_PASSWORD_FILE],
        capture_output=True, text=True, timeout=60
    )
    return result.stdout if result.returncode == 0 else f"Error: {result.stderr}"

@mcp.tool()
async def check_vault_status(group: str) -> str:
    """Verifica que el vault del grupo sea descifrable, SIN exponer su contenido."""
    result = subprocess.run(
        ["ansible-vault", "view", f"group_vars/{group}/vault.yml", "--vault-password-file", VAULT_PASSWORD_FILE],
        capture_output=True, text=True
    )
    # result.stdout se descarta deliberadamente — nunca se retorna el contenido
    return "OK: vault descifrable" if result.returncode == 0 else f"Error: {result.stderr}"

def _redact_vault_values(data) -> None:
    """Recorre recursivamente y reemplaza cualquier valor vault-encriptado."""
    items = data.items() if isinstance(data, dict) else enumerate(data) if isinstance(data, list) else []
    for k, v in items:
        if isinstance(v, str) and v.startswith("$ANSIBLE_VAULT"):
            data[k] = "[REDACTED]"
        elif isinstance(v, (dict, list)):
            _redact_vault_values(v)
```

Decisiones clave: `check_vault_status` descarta `result.stdout` a propósito — responde "¿está bien configurado?" sin devolver contenido; `_redact_vault_values` sanitiza recursivamente antes de cualquier resource, sin depender de que el prompt de un subagent "se acuerde" de no pedirlo; la vault password vive solo como variable de entorno del servidor, coincidiendo con la recomendación oficial de pasar credenciales vía entorno, no como datos legibles por el modelo.

**Defensa en profundidad con Módulo 2**: un hook `PreToolUse` que bloquee llamadas a `mcp__ansible-ops__*` con argumentos que contengan `vault` fuera de los tools designados agrega una segunda barrera independiente del código del servidor. Con este diseño, el servidor MCP es el límite de confianza real: todo lo que llega al modelo ya pasó por sanitización.

### Resources vs Tools: quién controla la decisión de invocarlos

| | Tools | Resources | (referencia) Prompts |
|---|---|---|---|
| Quién decide invocarlos | El modelo (model-controlled) | La aplicación host (application-controlled) | El usuario (user-controlled) |
| Análogo REST | POST/acción con efectos | GET — sin efectos secundarios | Template pre-armado, tipo slash command |
| Aprobación del usuario | Sí, requerida antes de ejecutar | No — se adjunta automáticamente al contexto | El usuario lo invoca explícitamente |
| Uso típico | Ejecutar comando, escribir archivo, llamar API con efecto | Adjuntar datos de solo lectura (inventario, docs, logs) | Flujos repetitivos que el usuario dispara a propósito |

La distinción clave no es solo "qué tan riesgoso es técnicamente", sino quién controla la decisión de invocarlo. Un Resource se adjunta al contexto sin aprobación explícita cada vez (en Claude Code, referenciable con `@servidor:protocolo://recurso`); un Tool siempre pasa por el modelo decidiendo invocarlo y por aprobación del usuario.

**Revisando el diseño de `ansible-ops` con este criterio**: `list_inventory_groups` y `get_group_hosts` como Resources es correcto — solo lectura, sin efectos, ya sanitizados. `run_adhoc_command` como Tool es indiscutible — efectos reales en los hosts. El caso interesante es `check_vault_status`: técnicamente no tiene efecto secundario (podría tentar a hacerlo Resource), pero se mantiene como Tool a propósito — cualquier operación que invoque el vault preserva el gate de aprobación explícita como política de seguridad consistente, más allá de la pureza técnica de la clasificación.

**Regla de decisión práctica**: (1) ¿el modelo decide cuándo usarlo y tiene sentido pedir aprobación? → Tool. (2) ¿es dato de contexto sin riesgo real de exposición? → Resource. (3) ¿es un flujo que el humano quiere disparar a propósito, no que el modelo decida? → Prompt. Ante ambigüedad entre "solo lectura" y "toca algo sensible", resolver siempre a favor de Tool + aprobación.

### Testing y debugging: MCP Inspector

El MCP Inspector es la herramienta oficial de testing/debugging — un cliente MCP con UI web, sin instalación previa:

```bash
npx @modelcontextprotocol/inspector uv run --directory ./ansible-ops ansible_mcp_server.py
```

Levanta un proxy Node.js (puerto 6277) que actúa como cliente MCP real hablando con el servidor, y una UI en React (puerto 6274). Es un cliente de prueba, no un proxy de red — ve el mismo intercambio JSON-RPC que vería Claude Code.

**Flujo de debugging**: Connect (handshake de inicialización, verifica capacidades declaradas) → Tools tab (invoca `run_adhoc_command`/`check_vault_status` manualmente con distintos argumentos, sin necesidad de que Claude decida invocarlos primero) → Resources tab (verifica que `ansible://inventory/{group}/hosts` sanitice correctamente el vault — el punto exacto para probar que `_redact_vault_values` funciona antes de confiar en él en producción) → Notifications/logs pane (logs del servidor).

**El error más común**: con transporte stdio, todo lo que no sea un mensaje JSON-RPC válido en stdout rompe la conexión. Cualquier `print()` de debug tiene que ir a stderr:
```python
import sys
print("Ejecutando ad-hoc command...", file=sys.stderr)  # correcto, no a stdout
```
`subprocess.run(..., capture_output=True)` ya captura correctamente stdout/stderr del proceso hijo sin filtrarlo, pero cualquier debugging agregado fuera de esa captura debe respetar la misma regla.

**CLI mode para CI**:
```bash
npx @modelcontextprotocol/inspector --cli uv run ansible_mcp_server.py --method tools/list
npx @modelcontextprotocol/inspector --cli uv run ansible_mcp_server.py \
  --method tools/call --tool-name check_vault_status --tool-arg group=windows
```
Códigos de salida interpretables por CI (0 = éxito) para detectar regresiones de schema.

**Seguridad**: el Inspector ejecuta literalmente los comandos indicados — nunca conectarlo a un servidor MCP de terceros no confiable, y no desactivar `DANGEROUSLY_OMIT_AUTH` en entornos compartidos.

---

## Test Módulo 3: MCP servers — diseño e implementación

**Resultado: 10/10 (100%)**

1. ¿Cuáles son los tres tipos de capacidad que puede exponer un servidor MCP?
   - **Tools, Resources y Prompts (correcta)** / Clients, Hosts y Transports / Modelos, Pesos y Tokenizers / Inputs, Outputs y Logs

2. ¿Quién decide cuándo invocar un Tool en MCP?
   - La aplicación host, sin intervención del modelo / **El modelo (model-controlled), típicamente con aprobación del usuario (correcta)** / Solo el usuario, nunca el modelo / Se decide en tiempo de compilación del servidor

3. Verdadero o falso: un Resource en MCP puede tener efectos secundarios igual que un Tool.
   - Verdadero / **Falso (correcta)**

4. En el diseño del servidor ansible-ops, ¿por qué `check_vault_status` se implementó como Tool y no como Resource, pese a no modificar nada?
   - Porque MCP no permite Resources con parámetros / **Para preservar el gate de aprobación del usuario en cualquier operación que toque el vault, como política de seguridad (correcta)** / Porque los Resources no pueden ejecutar subprocess / Es un error de diseño, debería ser Resource

5. ¿Cuál es la práctica correcta para manejar la vault password de Ansible en el servidor MCP?
   - Pasarla como parámetro del tool run_adhoc_command / **Mantenerla como variable de entorno del proceso del servidor, nunca expuesta al modelo (correcta)** / Incluirla como string literal en el código del servidor / Devolverla en el resource de inventario para que Claude la use

6. ¿Qué scope de configuración MCP en Claude Code conviene para un servidor que el equipo entero debe compartir vía git?
   - local / user / **project, vía .mcp.json (correcta)** / ninguno, no se puede versionar

7. ¿Qué transporte es más adecuado cuando el servidor MCP corre como proceso local en la misma máquina que Claude Code?
   - HTTP / SSE / **stdio (correcta)** / WebSocket

8. Verdadero o falso: en un servidor MCP con transporte stdio, es seguro usar `print()` para logging de debug siempre que no afecte el resultado del tool.
   - Verdadero / **Falso (correcta)**

9. ¿Qué hace el MCP Inspector en relación al servidor que estás probando?
   - **Actúa como cliente MCP real y muestra el intercambio JSON-RPC completo (correcta)** / Reemplaza la necesidad de escribir tools / Solo funciona con servidores remotos HTTP / Encripta automáticamente las credenciales del servidor

10. ¿Qué patrón de defensa en profundidad se mencionó para reforzar la seguridad del servidor ansible-ops más allá del código del servidor mismo?
    - Deshabilitar todos los logs / **Un hook PreToolUse en Claude Code que bloquee llamadas con 'vault' en argumentos fuera de los tools designados (correcta)** / Ejecutar el servidor sin ningún tipo de restricción de red / Confiar únicamente en el prompt del subagent

---

## Módulo 4: Copilot agent mode + Extensions

*Fuente: docs.github.com/copilot y github.blog/changelog, consultada el 15 de julio de 2026.*

### Aviso importante: "Extensions" cambió de significado

GitHub deprecó las Copilot Extensions basadas en GitHub Apps el 10 de noviembre de 2025, en favor de MCP como estándar único de integración. Los tutoriales viejos sobre @-mentions de apps de terceros ya no aplican — esa funcionalidad ahora se hace con servidores MCP, con la ventaja de que funcionan en cualquier host compatible (Copilot, Claude Code, etc.), no solo Copilot.

### Dos "agentes" distintos que ofrece Copilot

- **Agent mode** (en el IDE — VS Code, JetBrains, etc.): modo interactivo, edita múltiples archivos y corre comandos de terminal con el usuario presente aprobando cada paso. Equivalente directo a una sesión de Claude Code.
- **Copilot cloud agent** (antes "coding agent"): corre en background en GitHub.com usando minutos de GitHub Actions. Investiga el repo, arma un plan, hace cambios en una rama, y asigna como reviewer un PR draft al terminar. Más parecido a un fork delegado de larga duración.

Para el caso Ansible: agent mode es el análogo de lo que se viene armando con Claude Code; cloud agent tiene sentido para tareas autocontenidas tipo "actualizá el rol X y abrí un PR" sin supervisión paso a paso.

### Custom instructions: el CLAUDE.md de Copilot

- **`.github/copilot-instructions.md`**: instrucciones de repo aplicadas siempre — equivalente directo del CLAUDE.md de proyecto.
- **`AGENTS.md`**: mismo propósito; formato que Claude Code también reconoce (convergencia entre ecosistemas).
- **`*.instructions.md`** con campo `applyTo` en el frontmatter: instrucciones que solo aplican a archivos que matcheen un patrón — más granular, útil para reglas distintas por plataforma (Linux/Windows/Red) dentro del mismo repo.

### Custom Agents: el subagent de Copilot

```yaml
---
name: linux-validator
description: Valida ad-hoc commands de Ansible contra hosts Linux
tools: ["bash", "view"]
model: gpt-4.1
---

Sos un especialista en validación de ad-hoc commands de Ansible sobre Linux.
Ejecutá el comando solicitado y reportá resultado estructurado por host.
```

Van en `.github/agents/` (workspace, versionable) o en el perfil de usuario (personal). Restringir `tools` aplica menor privilegio, igual que en subagents de Claude Code.

Vía el Copilot SDK se puede armar orquestación programática: se pasa `customAgents` al crear una sesión, cada uno con su lista de `tools` y prompt, y el runtime delega automáticamente según qué agente matchea la tarea, en contexto aislado. `defaultAgent` puede ocultarle tools al agente principal para forzar delegación a un sub-agente específico — mecanismo casi idéntico al de `tools` restringido en subagents de Claude Code. Para paralelismo real entre varios Custom Agents simultáneos existe **Fleet mode** — el análogo de agent teams.

### Agent Skills: compatibilidad cruzada con Claude Code

Los Agent Skills de Copilot (`SKILL.md` con frontmatter YAML: `name`, `description`, opcionalmente `license`) funcionan igual que los skills de Claude Code — se cargan solo cuando son relevantes. Copilot busca skills en `.github/skills`, pero también reconoce `.claude/skills` como ubicación válida — un skill bien escrito puede ser compatible con ambas plataformas sin duplicar trabajo.

### MCP en Copilot: diferencia importante con Claude Code

Copilot soporta MCP igual que Claude Code — se configura vía `mcp.json` (en VS Code, la clave raíz es `servers`, no `mcpServers` como en el `.mcp.json` de Claude Code — rompe copiar-pegar directo entre configs). Se pueden agregar servidores manualmente o desde el GitHub MCP Registry, catálogo curado accesible desde el panel de extensiones.

**Limitación real que afecta el diseño del Módulo 3**: al día de hoy, Copilot solo soporta el primitivo Tools de MCP — no soporta Resources. Si se conecta el servidor `ansible-ops` a Copilot en vez de a Claude Code, los recursos `ansible://inventory/{group}/hosts` diseñados como Resources no se cargan automáticamente al contexto como en Claude Code. Para trabajar esto en Copilot habría que convertir esos Resources en Tools (ej. `get_group_hosts` como tool), a costa de perder la ventaja de adjuntarse sin decisión explícita del modelo.

### Hooks en Copilot

Copilot también tiene hooks: comandos de shell que corren en puntos clave de la ejecución del agente, para validación, logging, escaneo de seguridad o automatización de workflow — conceptualmente equivalente a los hooks `command` de Claude Code del Módulo 2.

### Tabla de equivalencias: Claude Code ↔ GitHub Copilot

| Concepto | Claude Code | GitHub Copilot |
|---|---|---|
| Contexto/reglas persistentes | CLAUDE.md | .github/copilot-instructions.md / AGENTS.md |
| Reglas por tipo de archivo | (sin equivalente directo) | *.instructions.md con applyTo |
| Worker especializado, contexto aislado | Subagent (.claude/agents/*.md) | Custom Agent (.github/agents/*.agent.md) |
| Procedimiento reutilizable, carga bajo demanda | Skill (SKILL.md) | Agent Skill (SKILL.md, misma convención) |
| Guardrail determinista en el ciclo de ejecución | Hook | Hook |
| Integración con herramientas externas | MCP (Tools + Resources + Prompts) | MCP (solo Tools) |
| Paralelismo real entre agentes independientes | Agent teams (experimental) | Fleet mode |
| Delegación de tarea larga sin supervisión paso a paso | Fork / sesión en background | Copilot cloud agent |

La arquitectura del Módulo 1 es la misma en ambas plataformas; el mapeo concreto a herramientas cambia según cuál se use.

### Copilot cloud agent en profundidad

**Entorno donde corre**: entorno de desarrollo efímero con GitHub Actions, donde explora código, hace cambios, corre tests y linters. Importante para el caso Ansible: ese entorno no tiene acceso a la infraestructura real (sin VPN a switches Nexus, sin credenciales WinRM, sin SSH a hosts Linux de producción). Cloud agent sirve para "arreglar el playbook" o "agregar un test", no para ejecutar la validación real contra los hosts — eso sigue siendo trabajo de agent mode local o subagents con MCP conectado a la red real.

**3 flujos de entrada**: (1) asignar un issue → siempre termina en PR; Copilot recibe título/descripción/comentarios existentes solo al momento de la asignación, no ve comentarios posteriores — hay que postear info adicional en el PR ya abierto. (2) Arrancar con un prompt (`/task`) → trabaja sobre una rama, permite revisar antes de que exista PR. (3) Sembrar un repo nuevo → PR draft con scaffold, solo para arranque de proyecto.

**Automatizaciones**: se puede disparar por schedule o por eventos (ej. issue con label `ansible-fix`) vía GitHub Agentic Workflows, con acciones `create-agent-session` o `assign-to-agent`. Requiere PAT de grano fino (el `GITHUB_TOKEN` default no alcanza). Aplicado al caso: automatizar que un fallo de CI abra un issue y se asigne a un custom agent `ansible-fixer` que proponga la corrección — la corrección debe validarse después contra infraestructura real con Claude Code o agent mode.

**Selección de Custom Agent**: en cualquier punto de entrada hay un dropdown para asignar un Custom Agent específico del repo/org/enterprise en lugar del agente default.

**CLI**: `gh agent-task create` / `list` / `view --log --follow` para disparar y monitorear sesiones desde terminal.

### Fleet mode: paralelismo real en Copilot CLI

`/fleet` activa un orquestador que descompone el objetivo en unidades de trabajo independientes (con dependencias explícitas), despacha las que no dependen entre sí como sub-agentes en background simultáneamente, y sintetiza resultados al final. Documentado como "el patrón nativo del runtime para despachar sub-agentes en paralelo vía la tool `task`, con una tabla de todos SQL como estado de coordinación compartido" — cada sub-agente reclama un todo disponible y trabaja solo en ese alcance.

```bash
/fleet Refactorizar el módulo de auth, actualizar tests, y arreglar la documentación en docs/auth/
```

**Diferencia arquitectónica clave con agent teams de Claude Code**: Fleet mode NO es peer-to-peer. Los sub-agentes no se hablan entre sí — solo el orquestador coordina, cada uno le reporta a él. Es orchestrator-worker del Módulo 1, paralelizado en vez de secuencial. Agent teams de Claude Code, en cambio, sí permite mensajería directa entre teammates (`SendMessage`) sin pasar por el líder — ahí sí hay peer-to-peer real.

**Dos gotchas documentados**: (1) los sub-agentes comparten el mismo filesystem sin file locking — si dos escriben el mismo archivo, gana el último en terminar silenciosamente; mitigar asignando archivos distintos a cada uno. (2) los sub-agentes no heredan el historial de conversación del orquestador — son stateless entre llamadas, todo el contexto necesario debe ir en el prompt de despacho.

**Custom Agents dentro de Fleet**: se puede dirigir sub-agentes específicos con `@nombre-del-agente`:
```bash
/fleet @linux-validator.md valida el grupo linux, @windows-validator.md valida windows, y @network-validator.md valida la red — cada uno reporta resultado por host en un archivo separado bajo reports/
```

**Aplicado al caso Ansible**: la tarea tiene la forma correcta para Fleet (3 unidades independientes), pero el gotcha del filesystem compartido importa — cada validador debe escribir a un archivo distinto (`reports/linux.md`, etc.), nunca al mismo archivo consolidado, o se pierde la escritura silenciosamente. La regla del Módulo 1 de dar a cada worker su propio recurso y dejar la consolidación para un paso separado aplica acá literalmente a nivel de sistema de archivos.

**Costo**: cada sub-agente consume tokens/requests independientemente — Fleet puede costar más que hacer la tarea secuencial, vale la pena solo cuando la velocidad ganada compensa.

### Hooks de Copilot en detalle

**8 eventos del ciclo de vida**: `sessionStart`, `userPromptSubmitted`, `preToolUse` (único que puede aprobar/denegar), `postToolUse` (puede modificar el resultado que ve el modelo), `agentStop`, `subagentStop`, `errorOccurred`, `sessionEnd`. Igual que en Claude Code, solo `preToolUse` tiene poder de veto real; el resto es logging/auditoría/notificaciones.

**Comportamiento ante fallo del hook**: en `preToolUse`, si el script crashea o devuelve exit code distinto de cero (salvo el exit 2 documentado), el sistema falla cerrado (deniega por defecto). Si el hook hace timeout, falla abierto (no bloquea silenciosamente la ejecución) — asimetría deliberada para evitar tanto un hook roto como vector de bloqueo total, como un fallo silencioso en modo "todo permitido".

**Configuración** en `.github/hooks/*.json`:
```json
{
  "version": 1,
  "hooks": {
    "preToolUse": [
      { "type": "command", "matcher": "bash", "bash": "./.github/hooks/block-destructive-ansible.sh", "timeoutSec": 10 }
    ],
    "postToolUse": [
      { "type": "command", "bash": "./.github/hooks/audit-log.sh" }
    ]
  }
}
```
`matcher` es una regex contra el nombre de la tool. Múltiples hooks del mismo evento corren en orden; si el primero deniega, los siguientes no se ejecutan.

```bash
#!/bin/bash
INPUT=$(cat)
COMMAND=$(echo "$INPUT" | jq -r '.toolArgs.command // empty')
if echo "$COMMAND" | grep -iE 'ansible.*(reboot|shutdown|reset)' > /dev/null; then
  echo '{"permissionDecision": "deny", "reason": "Comando destructivo bloqueado"}'
  exit 0
fi
echo '{}'
```

**Interoperabilidad con Claude Code**: VS Code parsea el mismo formato de hooks para Copilot CLI y Claude Code, convirtiendo nombres de evento entre `lowerCamelCase` (Copilot) y `PascalCase` (Claude Code). Con `chat.hookFilesLocations` se pueden cargar simultáneamente hooks de `.github/hooks/` y `.claude/settings.json` — un mismo guardrail de seguridad (como el bloqueo de comandos destructivos del Módulo 2) puede, con ajustes menores, funcionar en ambas plataformas sin duplicar mantenimiento.

---

## Test Módulo 4: Copilot agent mode + Extensions

**Resultado: 10/10 (100%)**

1. ¿Qué pasó con las Copilot Extensions basadas en GitHub Apps?
   - Siguen siendo el mecanismo recomendado de integración / **Fueron deprecadas el 10 de noviembre de 2025 en favor de MCP (correcta)** / Nunca existieron, es un concepto de otra plataforma / Se fusionaron con Custom Agents

2. ¿Cuál es la diferencia principal entre agent mode y Copilot cloud agent?
   - Son exactamente lo mismo con nombres distintos / **Agent mode edita en el IDE local con el usuario presente; cloud agent corre en background en GitHub Actions y abre un PR (correcta)** / Cloud agent solo funciona en Windows / Agent mode no puede editar archivos, solo cloud agent puede

3. ¿Qué archivo cumple el rol equivalente a CLAUDE.md en el ecosistema Copilot?
   - package.json / **.github/copilot-instructions.md o AGENTS.md (correcta)** / .gitignore / README.md exclusivamente

4. ¿Qué formato de archivo define un Custom Agent de Copilot, y dónde vive a nivel de repo?
   - agent.json en la raíz del repo / **.agent.md en .github/agents/ (correcta)** / copilot.yaml en /etc / No existen Custom Agents en Copilot

5. Verdadero o falso: los Agent Skills de Copilot y los Skills de Claude Code usan la misma convención de archivo SKILL.md, permitiendo cierta compatibilidad cruzada.
   - **Verdadero (correcta)** / Falso

6. ¿Cuál es la limitación actual de Copilot respecto a los primitivos de MCP?
   - Copilot soporta Tools, Resources y Prompts igual que Claude Code / **Copilot solo soporta el primitivo Tools, no Resources (correcta)** / Copilot no soporta MCP en absoluto / Copilot solo soporta Resources, no Tools

7. En Fleet mode de Copilot, ¿pueden los sub-agentes comunicarse directamente entre sí?
   - Sí, igual que en agent teams de Claude Code / **No — solo el orquestador coordina, cada sub-agente le reporta a él (correcta)** / Solo si comparten el mismo Custom Agent / Sí, pero únicamente por email

8. ¿Cuál es un gotcha documentado de Fleet mode relacionado al filesystem?
   - Los sub-agentes no pueden escribir archivos / **Los sub-agentes comparten el filesystem sin file locking; si dos escriben el mismo archivo, gana el último silenciosamente (correcta)** / Cada sub-agente tiene un filesystem completamente aislado por defecto / El filesystem se bloquea automáticamente para evitar conflictos

9. ¿Qué evento de hooks de Copilot es el único que puede aprobar o denegar una tool call?
   - postToolUse / sessionStart / **preToolUse (correcta)** / sessionEnd

10. Al asignar un issue a Copilot cloud agent, ¿qué información recibe sobre ese issue?
    - **Título, descripción y comentarios existentes solo al momento de la asignación; no ve comentarios agregados después (correcta)** / Todo el historial del repo completo, sin importar el issue / Solo el título, nunca la descripción / Ningún contexto del issue, solo el prompt adicional

---

## Módulo 5: Comunicación entre agentes

*Síntesis de los Módulos 2-4 aplicada a un problema específico, más información actualizada sobre A2A (búsqueda del 15 de julio de 2026).*

### Paso de contexto: 4 patrones

| Patrón | Qué pasa | Visto en |
|---|---|---|
| Herencia completa | El nuevo agente ve todo el historial | Fork (Módulo 2) |
| Cero herencia + prompt explícito | Arranca limpio, recibe solo lo que el orquestador decide pasar | Subagents, Custom Agents, Fleet mode (Módulos 2 y 4) |
| Mensajería explícita entre pares | Los agentes se mandan mensajes directos sin líder | Agent teams SendMessage (Módulo 2) |
| Estado externo compartido | Todos leen/escriben un recurso común | Lista de tareas, filesystem de Fleet, blackboard (Módulo 1) |

Cero herencia + prompt explícito es el default correcto para el caso Ansible: cada worker de plataforma recibe solo la tarea puntual, y el orquestador controla exactamente qué información llega a cada worker en vez de confiar en que filtre un historial completo.

### Formato de mensajes: por qué texto libre entre agentes es mala idea

Forzar un formato estructurado de reporte (en vez de output crudo de Ansible) permite que el agente consolidador tome decisiones programáticas sin reinterpretar prosa:

```json
{
  "host": "srv-lnx-03",
  "group": "linux",
  "module": "shell",
  "rc": 0,
  "status": "ok",
  "stdout_summary": "servicio nginx activo, uptime 14d",
  "timestamp": "2026-07-15T14:32:00Z"
}
```

### Memoria compartida vs aislada: la pregunta que decide

¿Este dato necesita ser visto por más de un agente al mismo tiempo, o solo viaja de un punto a otro una vez? Una vez → aislar (subagent con prompt explícito, caso de los 3 workers). Varios agentes lo necesitan y puede cambiar mientras trabajan → compartir (blackboard, lista de tareas, recurso MCP consultable — caso de un observador de excepciones que consulta estado de hosts ya validados).

### Evitar propagación de errores: validación en las fronteras

La lección del Módulo 1 (errores tempranos se amplifican) se resuelve así: cada frontera entre agentes es punto de validación, no solo de paso de datos.

- **Validación de schema en la frontera**: rechazar reportes que no matcheen el JSON esperado, en vez de dejar que el consolidador interprete igual.
- **Hooks como circuit breaker**: un hook `PostToolUse`/`SubagentStop` puede validar formato de salida antes de que llegue al consolidador.
- **No promover interpretación a hecho**: si un worker reporta incertidumbre ("posiblemente el host esté caído"), el consolidador no debe re-narrarlo como certeza en el siguiente paso.

### A2A (Agent2Agent): el estándar cross-vendor

Todo lo anterior aplica a comunicación dentro de una misma plataforma (Claude Code o Copilot). Para comunicación con agentes de un framework/vendor distinto, existe **A2A**, protocolo abierto donado por Google a la Linux Foundation (v1.0, abril 2026), con adopción de AWS, Microsoft y Google Cloud. A diferencia de MCP (agente-a-herramienta), A2A define cómo un agente descubre capacidades de otro vía "Agent Cards" y le delega tareas — relevante solo si el sistema necesitara interoperar con agentes de otra organización o stack, no para la orquestación interna del proyecto Ansible.

### Cuándo texto libre es mejor que un schema estructurado

La recomendación de estructurar reportes tiene límites. Casos donde forzar un schema es contraproducente:

1. **Tareas exploratorias** donde no se sabe de antemano qué forma tiene la respuesta (ej. "investigá por qué el host falla intermitentemente") — forzar categorías predefinidas antes de tiempo hace que el agente encaje hallazgos en casilleros disponibles en vez de reportar lo que realmente encontró.
2. **Cuando el consumidor es un humano, no otro agente/programa** — comprimir a campos estructurados quita el razonamiento que conecta evidencia con conclusión (ej. la relación entre timing de un backup y timeouts intermitentes vive en la prosa, no en campos separados).
3. **Schema prematuro en sistemas nuevos** — sin saber qué campos van a importar en la práctica, mejor acumular ejemplos en texto libre primero y derivar el schema empíricamente después.
4. **Patrón blackboard/observador** (Módulo 1) — el observador de excepciones busca patrones no anticipados entre workers; si solo hay `status: fail` sin narrativa, no tiene con qué encontrar correlaciones cruzadas.

**Solución práctica: schema híbrido** — envelope estructurado para lo que un programa necesita decidir (routing, conteo, pass/fail) más un campo de texto libre para lo que requiere interpretación:

```json
{
  "host": "nx-core-02",
  "group": "network",
  "status": "fail",
  "rc": 124,
  "diagnostic_notes": "Timeout intermitente (3/5 corridas), coincide con ventana de backup nocturno del switch adyacente. No se descarta contención de CPU durante el backup."
}
```

Regla final: estructurar lo que otro programa/agente necesita decidir mecánicamente; dejar en texto libre lo que requiere juicio o correlación entre señales dispares, sin forzar esa segunda categoría a encajar en la primera por prolijidad.

### A2A en detalle: Agent Cards y descubrimiento de capacidades

Un Agent Card es un documento JSON servido en `/.well-known/agent-card.json` — lo primero que cualquier cliente A2A busca antes de mandar una tarea. Campos obligatorios: `name`, `description`, `version`, `url`, `skills`.

```json
{
  "name": "ansible-validation-agent",
  "description": "Ejecuta y reporta validaciones de ad-hoc commands sobre infraestructura Linux, Windows y de red vía Ansible.",
  "version": "1.0.0",
  "protocolVersion": "1.0",
  "url": "https://ansible-agent.tuempresa.com",
  "skills": [
    {
      "id": "validate-platform",
      "name": "Validar plataforma",
      "description": "Corre un ad-hoc command contra un grupo de hosts (linux, windows, network) y devuelve resultado estructurado por host.",
      "tags": ["ansible", "infrastructure", "validation"],
      "examples": ["Validá que nginx esté activo en todos los hosts linux"]
    }
  ],
  "capabilities": { "streaming": true, "pushNotifications": false },
  "securitySchemes": { "oauth2": { "type": "oauth2", "scopes": ["validate:read"] } }
}
```

El campo `description` de cada skill importa especialmente: los orquestadores basados en LLM lo parsean para decidir a qué agente delegar — mismo principio que el campo `description` de un subagent de Claude Code o un Custom Agent de Copilot.

**Ciclo de vida de una Task**: identificada por ID único, progresa `submitted → working → completed` (o `failed`). El resultado vuelve como un Artifact compuesto de Parts (texto, archivo, o datos estructurados) — el mismo "schema híbrido" del Módulo 5, estandarizado a nivel de protocolo entre organizaciones.

**Riesgo de seguridad — "authorization creep"**: cuando un orquestador delega a un agente externo menos privilegiado, pasar el bearer token completo es un riesgo. Mitigación: OAuth 2.0 Token Exchange (RFC 8693) — el orquestador cambia su token por uno de alcance acotado y corta duración, específico para la skill delegada, y entrega ese token angosto al agente externo. Aplicado al caso: si `ansible-ops` se expusiera como agente A2A para un sistema externo, el token entregado debe limitarse al scope `validate:read`, nunca al token con acceso completo al vault interno (conecta directo con el principio de menor privilegio del Módulo 3).

---

## Test Módulo 5: Comunicación entre agentes

**Resultado: 10/10 (100%)**

1. ¿Cuál de estos NO es uno de los 4 patrones de paso de contexto entre agentes vistos?
   - Herencia completa (fork) / Cero herencia + prompt explícito (subagents) / Mensajería explícita entre pares (agent teams) / **Transferencia telepática automática de estado (correcta)**

2. ¿Por qué se recomienda un formato estructurado (JSON) para los reportes de un worker hacia el orquestador?
   - Porque el texto libre está prohibido por MCP / **Porque permite decisiones programáticas sin reinterpretar prosa ambigua (correcta)** / Porque los modelos no pueden generar texto libre / Porque ocupa menos espacio en disco siempre

3. ¿Cuál es la pregunta clave para decidir entre memoria aislada y memoria compartida entre agentes?
   - **Si el dato necesita ser visto por más de un agente a la vez y puede cambiar mientras trabajan, o si solo viaja una vez de A a B (correcta)** / Cuánto cuesta en dólares cada opción / Si el agente es humano o no / El idioma en que está escrito el dato

4. ¿Qué mecanismo se propuso como "circuit breaker" para evitar que un reporte malformado de un worker llegue al agente consolidador?
   - Ignorar todos los reportes por igual / **Un hook PostToolUse/SubagentStop que valide el formato antes de que llegue al consolidador (correcta)** / Aumentar el tamaño del contexto / Eliminar los logs del sistema

5. Verdadero o falso: forzar un schema estructurado siempre es mejor que texto libre, sin excepciones.
   - Verdadero / **Falso (correcta)**

6. ¿En qué caso texto libre es preferible a un schema rígido?
   - Cuando el orquestador necesita contar cuántos hosts fallaron / **Cuando la tarea es exploratoria y no se sabe de antemano qué forma tiene la respuesta (correcta)** / Siempre que se use MCP / Nunca, el texto libre no tiene ningún caso de uso

7. ¿Qué es un "schema híbrido" de reporte?
   - Un schema que cambia de formato aleatoriamente / **Un envelope estructurado para lo que un programa decide mecánicamente, más un campo de texto libre para lo que requiere interpretación (correcta)** / Un schema que solo funciona en agent teams / Un formato exclusivo de Copilot, no disponible en Claude Code

8. ¿Qué es un Agent Card en el protocolo A2A?
   - Una tarjeta de crédito usada para pagar servicios de IA / **Un documento JSON servido en /.well-known/agent-card.json que describe identidad, capacidades y skills de un agente (correcta)** / Un archivo de configuración exclusivo de Claude Code / Un tipo de hook de Copilot

9. ¿Cuáles son los estados típicos del ciclo de vida de una Task en A2A?
   - created, paused, cancelled / **submitted, working, completed (o failed) (correcta)** / open, closed, archived / pending, denied, approved

10. ¿Qué es "authorization creep" y cuál es su mitigación recomendada en A2A?
    - **Pasar un bearer token de alcance completo a un agente delegado menos privilegiado; se mitiga con OAuth 2.0 Token Exchange para reducir el alcance del token (correcta)** / Un bug de A2A sin solución conocida / El crecimiento natural y deseable de permisos de un agente con el tiempo / Un problema exclusivo de MCP, no de A2A

---

## Módulo 6: Control de autonomía y guardrails

*Fuente: code.claude.com/docs/en/permissions y documentación complementaria sobre sandboxing, consultada el 17 de julio de 2026.*

### Los 4 mecanismos que controlan qué puede hacer Claude Code

Por defecto, Claude Code es de solo lectura. Orden de evaluación al invocar una tool: (1) Hooks `PreToolUse` — corren primero, aprueban/deniegan/modifican programáticamente. (2) Reglas de permisos (`allow`/`deny`/`ask` en settings.json) — evaluadas en orden deny → ask → allow, primera coincidencia gana. (3) Modo de permisos — postura general de la sesión, aplica si ninguna regla específica matchea. (4) Sandbox — aislamiento a nivel de SO, exclusivo para Bash y procesos hijos.

### Modos de permisos

| Modo | Comportamiento | Uso recomendado en el caso Ansible |
|---|---|---|
| default | Pregunta en el primer uso de cada tool | Desarrollo inicial, revisando cada acción |
| acceptEdits | Auto-aprueba ediciones de archivo y comandos comunes en el directorio de trabajo | Iterando sobre código de subagents/skills, sin tocar infra real |
| plan | Lee y explora, no edita | Fase de diagnóstico antes de autorizar cambios |
| bypassPermissions | Salta todos los prompts | Nunca en este proyecto — solo entornos aislados sin credenciales reales |
| auto (preview) | Auto-aprueba con chequeos de seguridad en background | No recomendado aún para producción sobre infraestructura real |

### Reglas de permisos granulares — ejemplo aplicado

```json
{
  "permissions": {
    "deny": [
      "Bash(rm -rf *)",
      "Read(./vault_pass*)",
      "Bash(ansible* reboot*)",
      "Bash(ansible* shutdown*)"
    ],
    "ask": [
      "Bash(ansible-vault edit*)"
    ],
    "allow": [
      "Bash(ansible-inventory:*)",
      "Bash(ansible * -m shell -a *)"
    ]
  }
}
```

Deny se evalúa primero: ni siquiera un hook con bug deja pasar un `rm -rf` o comandos destructivos de Ansible — capa independiente de los hooks, no un reemplazo.

### Jerarquía de configuración

`Managed (org, vía MDM) → Project → Local → User`, niveles superiores siempre ganan. Un ingeniero individual no puede aflojar en su `settings.local.json` una regla fijada a nivel Managed (ej. `disableBypassPermissionsMode: "disable"`) — clave para equipos donde varias personas tocan el mismo sistema.

### Sandboxing: la capa que no depende de que Claude "decida" bien

Las reglas de permisos controlan qué tools puede intentar usar Claude; el sandbox aísla realmente a nivel de SO el tool Bash y sus hijos (Seatbelt en macOS, bubblewrap en Linux). Aunque un `allow` mal escrito deje pasar algo indebido, el sandbox limita a qué filesystem/red puede llegar ese proceso. Activar sandboxing reduce los prompts de aprobación hasta un 84% según Anthropic — relevante porque sin él, cada `ansible-inventory` o ad-hoc de solo lectura interrumpiría pidiendo aprobación manual.

### Rollback: decidirlo antes del incidente

Con `/permissions` se ve qué regla permitió una acción y de qué archivo vino. Si una edición no deseada pasó: `git diff` para inspeccionar, `git restore -p` para revertir selectivamente, `git clean -n` para previsualizar antes de borrar archivos no trackeados. Si un secreto pudo haber sido leído o pegado en un transcript, cambiar la regla no alcanza — hay que rotar la credencial.

Para el caso Ansible, el equivalente nativo de "sandbox" en las corridas reales es el modo `--check --diff` de `ansible-playbook`: cualquier subagent/skill que ejecute cambios (no solo ad-hoc de lectura) debería correr primero en modo check — el mismo principio de "aprobar antes de ejecutar" aplicado a nivel de Ansible.

### Auditoría

`/permissions` lista reglas activas y su origen. Combinado con hooks `PostToolUse`/`SubagentStop` (Módulo 2) para loguear cada acción, y los transcripts de sesión, se obtiene traza completa de qué se ejecutó, quién/qué lo aprobó, y cuándo.

### Auditoría avanzada: logging estructurado y trazabilidad end-to-end

**Métricas vs eventos**: las métricas sirven para tendencias; eventos y traces sirven para investigaciones — un dashboard de "tool calls por hora" no explica qué pasó en un incidente puntual, hacen falta los eventos individuales correlacionados.

**OpenTelemetry nativo**: Claude Code exporta métricas y eventos vía OTLP sin proxies:
```bash
export CLAUDE_CODE_ENABLE_TELEMETRY=1
export OTEL_METRICS_EXPORTER=otlp
export OTEL_LOGS_EXPORTER=otlp
export OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317
```
Se conecta a cualquier backend OTLP (Grafana+Loki+Tempo, SigNoz, Honeycomb, Datadog). A nivel organización se centraliza vía managed settings.

**`prompt.id`, la clave de la trazabilidad end-to-end**: todos los eventos comparten este UUID, vinculando cada tool call, decisión de hook, y llamada MCP originadas en un mismo prompt. Permite reconstruir la cadena completa de un incidente: prompt → subagent despachado → tool MCP invocado → decisión del hook → resultado por host, todo correlacionado sin adivinar qué evento pertenece a qué solicitud.

**Qué monitorear**: tool decisions (tasas de aceptación/rechazo, cuántas veces un hook bloqueó un comando destructivo); eventos de MCP (qué servidor se usó, qué tool, con qué argumentos — auditoría del servidor `ansible-ops`); hooks como "código de control" (registro, origen, ejecución, fallos, decisiones de bloqueo — un hook que falla en modo abierto es en sí mismo un evento de seguridad); errores y reintentos (detectar fallos antes de que se acumulen en una corrida larga).

**Lo que OTel no cubre**: eventos de seguridad tradicionales (login, cambios de permisos, administración de org) viven en los audit logs empresariales vía Compliance API, fuente separada de la telemetría del agente.

**Stack de auditoría completo para el proyecto**: (1) OTel + `prompt.id` — trazabilidad operacional de cada corrida. (2) Git + `/permissions` — qué reglas estaban activas y de dónde vinieron, más historial versionado para rollback. (3) Compliance API — eventos de cuenta/organización, capa independiente de una sesión puntual.

### Guardrails de Copilot en detalle, comparado con Claude Code

**Flujo de aprobación**: 4 opciones por acción — Allow once, Always allow, Reject, y Allow All ("YOLO mode", desactiva todas las aprobaciones). Autopilot controla si el agente pausa entre pasos, no si pide aprobación — son configuraciones independientes.

**Allowlist/denylist de terminal** (equivalente a `allow`/`deny` de Claude Code):
```json
{
  "github.copilot.chat.agent.terminal.allowList": { "ansible-inventory": true, "cat": true, "ls": true },
  "github.copilot.chat.agent.terminal.denyList": { "rm": true, "reboot": true, "shutdown": true, "curl": true }
}
```

**MCP auto-approve** por servidor completo o por tool individual (Settings → GitHub Copilot → Chat) — permite auto-aprobar `list_inventory_groups`/`get_group_hosts` (lectura) dejando `run_adhoc_command`/`check_vault_status` siempre con confirmación manual, aplicando la distinción Resources/Tools del Módulo 3.

**Bloqueo empresa — mismo nombre de campo que Claude Code**:
```json
{ "permissions": { "disableBypassPermissionsMode": "disable" } }
```
En `copilot/managed-settings.json` (repo `.github-private` de la organización) bloquea `--yolo`/`--allow-all` y el toggle global de VS Code — mismo mecanismo y mismo nombre de propiedad que en Claude Code, señal de convergencia de vocabulario en la industria para este guardrail.

**Diferencia importante — sandboxing a nivel de SO**: la documentación de Copilot indica que los comandos están limitados por los permisos de VS Code, una afirmación más vaga que el sandbox explícito de Claude Code (Seatbelt/bubblewrap). Si el aislamiento de SO es requisito no negociable (ej. corridas contra producción), Claude Code tiene hoy una historia más madura en ese punto específico.

**Tabla comparativa**:

| Mecanismo | Claude Code | Copilot |
|---|---|---|
| Aprobación por acción | Prompt en modo default | Allow once / Always allow / Reject |
| Modo sin fricción (riesgo alto) | bypassPermissions | Allow All / --yolo / --allow-all |
| Reglas de comandos | allow/deny/ask en settings.json | terminal.allowList / terminal.denyList |
| Auto-aprobación de MCP | Vía tools allowlist del subagent | Auto-approve por servidor o por tool |
| Bloqueo organizacional del modo sin fricción | disableBypassPermissionsMode (managed settings) | disableBypassPermissionsMode (mismo nombre) |
| Aislamiento a nivel de SO | Sandbox explícito (Seatbelt/bubblewrap) | Limitado a permisos del proceso de VS Code |
| Guardrail programable en ciclo de vida | Hooks | Hooks |

Recomendación práctica para operar en ambas plataformas: replicar la misma denylist de comandos destructivos en ambos formatos, nunca activar el modo sin fricción para sesiones que tocan infraestructura real, y bloquear ese modo a nivel organizacional en ambas con `disableBypassPermissionsMode` para no depender de la configuración individual de cada persona del equipo.

---

## Test Módulo 6: Control de autonomía y guardrails

**Resultado: 10/10 (100%)**

1. ¿En qué orden se evalúan las reglas de permisos allow/deny/ask en Claude Code?
   - allow, luego ask, luego deny / **deny, luego ask, luego allow — primera coincidencia gana (correcta)** / Se evalúan todas simultáneamente y gana la mayoría / Solo se evalúa allow, las demás son decorativas

2. ¿Cuál modo de permisos de Claude Code NUNCA debería usarse en corridas contra infraestructura real de producción?
   - default / plan / **bypassPermissions (correcta)** / acceptEdits

3. ¿Qué jerarquía de configuración prevalece sobre las demás en Claude Code?
   - User siempre gana sobre todo / **Managed (org, vía MDM) siempre gana sobre Project, Local y User (correcta)** / Local siempre gana sobre Managed / No existe jerarquía, todas tienen el mismo peso

4. ¿Qué hace el sandbox (Seatbelt/bubblewrap) que las reglas de permisos por sí solas no garantizan?
   - Reemplaza completamente la necesidad de hooks / **Aísla a nivel de sistema operativo el acceso a filesystem/red del proceso Bash, independientemente de una regla mal escrita (correcta)** / Aprueba automáticamente todos los comandos sin excepción / Solo funciona en Windows

5. Si un secreto pudo haber sido expuesto en un transcript, ¿qué acción es la correcta?
   - Solo cambiar la regla de permisos que lo permitió, sin más acciones / **Rotar la credencial expuesta, no alcanza con cambiar la configuración (correcta)** / Ignorarlo si no volvió a pasar / Borrar el transcript y continuar sin más acción

6. ¿Qué atributo permite correlacionar todos los eventos (tool calls, hooks, llamadas MCP) originados por un mismo prompt del usuario?
   - session.id únicamente / **prompt.id (correcta)** / user.name / model.version

7. Verdadero o falso: las métricas de OpenTelemetry son suficientes por sí solas para investigar un incidente específico.
   - Verdadero / **Falso (correcta)**

8. ¿Qué cubre la Compliance API de Anthropic que la telemetría OTel de Claude Code NO cubre?
   - Los tool calls individuales del agente / **Eventos de seguridad a nivel de cuenta/organización, como login y cambios de permisos (correcta)** / El contenido de los prompts del usuario / Nada, son exactamente lo mismo

9. ¿Qué propiedad de configuración usan TANTO Claude Code como Copilot, con el mismo nombre, para bloquear el modo sin fricción a nivel organizacional?
   - yoloMode: false / **disableBypassPermissionsMode (correcta)** / noAutoApprove / lockAgent: true

10. ¿Cuál es la diferencia principal entre Claude Code y Copilot respecto al aislamiento a nivel de sistema operativo?
    - Son idénticos, ambos tienen sandbox explícito documentado igual de formalmente / **Claude Code tiene un sandbox explícito (Seatbelt/bubblewrap); Copilot documenta el aislamiento como limitado a los permisos del proceso de VS Code, de forma menos explícita (correcta)** / Copilot tiene sandbox y Claude Code no tiene ninguno / Ninguno de los dos ofrece ningún tipo de aislamiento

---

## Módulo 7: Caso integrador — Sistema completo de validación multiplataforma

Cierre del curso: ensamblaje de todo lo visto en los Módulos 1-6 en un sistema real y completo.

### Instrucción inicial y contexto

```
Instrucción: "Validá que todos los hosts del inventario respondan correctamente
a un health-check estándar (servicio activo, conectividad, uptime). Si algo
falla, investigá la causa antes de reportar. Generá un reporte consolidado."

Contexto: inventario Ansible con 3 grupos (linux, windows, network), repo
compartido por el equipo, ejecución tanto en Claude Code (validación local/CI)
como en Copilot (arreglos de código derivados de hallazgos).
```

### Arquitectura completa

Orquestador (sesión principal de Claude Code, con hooks y reglas de permisos) delega en 3 workers especializados (`linux-worker`, `windows-worker`, `network-worker`), cada uno invocando el servidor MCP `ansible-ops`. Un observador de excepciones (patrón blackboard) lee los resultados de los 3 workers buscando correlaciones no anticipadas, y produce el reporte consolidado final.

### Estructura del repo

```
ansible-multiplatform-validation/
├── CLAUDE.md                          # Módulo 2: contexto de proyecto
├── AGENTS.md                          # Módulo 4: reconocido por Copilot y Claude Code
├── .mcp.json                          # Módulo 3: servidor ansible-ops, scope project
├── .claude/
│   ├── agents/
│   │   ├── linux-worker.md
│   │   ├── windows-worker.md
│   │   └── network-worker.md
│   ├── skills/validate-platform/SKILL.md
│   └── settings.json                  # Módulo 6: permission rules
├── .github/
│   ├── copilot-instructions.md
│   ├── agents/ansible-fixer.agent.md  # Módulo 4: Custom Agent para arreglos de código
│   └── hooks/block-destructive-ansible.sh
├── mcp_servers/ansible_ops/
│   ├── server.py                      # Módulo 3: FastMCP, tools + resources sanitizados
│   └── ansible_vault_password_file     # nunca en git
├── inventory/{linux,windows,network}.yml
└── reports/{linux,windows,network}.json  # Módulo 5: schema híbrido por grupo
```

### Recorrido end-to-end

1. Instrucción llega al orquestador (Claude Code, modo `default` — nada se ejecuta sin aprobación, Módulo 6).
2. El orquestador consulta CLAUDE.md y auto memory por corridas anteriores (Módulo 2), delega en los 3 subagents en paralelo — orchestrator-worker (Módulo 1).
3. Cada worker arranca con contexto aislado (Módulo 2/5), invoca el skill `validate-platform` con `context: fork`, usando `` !`ansible-inventory --graph` `` para inventario real actualizado.
4. El skill llama al tool MCP `run_adhoc_command`. Un hook `PreToolUse` valida que no sea destructivo; las reglas `deny` de settings.json son la segunda barrera (Módulo 2/6).
5. El worker reporta en schema híbrido (`status`, `rc`, `diagnostic_notes`, Módulo 5) a `reports/{grupo}.json`.
6. El observador de excepciones (blackboard, Módulo 1) lee los 3 reportes buscando correlaciones no anticipadas entre plataformas, visibles en `diagnostic_notes`.
7. Si detecta algo, dispara investigación adicional; si no, se genera el reporte consolidado.
8. Todo el recorrido queda correlacionado por `prompt.id` vía OTel (Módulo 6) para auditoría posterior.
9. Si el reporte revela que hace falta un cambio de código, se deriva a Copilot cloud agent vía issue etiquetado — no a los workers de validación, que no tienen permisos de escritura sobre código de producción (Módulo 4).

### Guía de decisión: qué plataforma para qué

| Necesidad | Herramienta |
|---|---|
| Validación interactiva contra infraestructura real, supervisada | Claude Code / Copilot agent mode |
| Arreglo de código derivado de un hallazgo, sin supervisión paso a paso | Copilot cloud agent |
| Paralelizar tareas de código independientes (no infraestructura real) | Fleet mode (Copilot) o agent teams (Claude Code, experimental) |
| Integración con un agente de otra organización/stack | A2A (Módulo 5) |

### Checklist final antes de producción

- [ ] bypassPermissions/--yolo bloqueado a nivel Managed en ambas plataformas
- [ ] Vault password nunca expuesta al modelo, solo vía variable de entorno del servidor MCP
- [ ] Cada worker reporta en schema híbrido, validado por hook antes del consolidador
- [ ] Sandbox de SO activado en Claude Code para corridas contra infraestructura real
- [ ] Estrategia explícita de fallos parciales definida en el orquestador
- [ ] Rollback decidido de antemano: git restore -p, rotación de credenciales si hubo exposición
- [ ] Telemetría OTel activada con prompt.id para trazabilidad end-to-end

---

## Examen final de certificación (20 preguntas, integra los 7 módulos)

**Resultado: 19/20 (95%)**

| Módulo | Resultado |
|---|---|
| M1 Arquitecturas | 2/2 |
| M2 Claude Code | 2/3 |
| M3 MCP | 3/3 |
| M4 Copilot | 3/3 |
| M5 Comunicación | 3/3 |
| M6 Autonomía | 4/4 |
| M7 Integrador | 2/2 |

**Pregunta fallada y repaso**: "¿Qué mecanismo garantiza que una regla se cumpla siempre, sin depender del razonamiento del modelo?" — respuesta correcta: **un hook command con PreToolUse**, no CLAUDE.md ni un prompt más detallado.

Distinción clave: CLAUDE.md y auto memory son *contexto*, no configuración forzada — el modelo puede leerlos y aun así no seguirlos al 100%, porque siguen dependiendo de su razonamiento. Un prompt más detallado tiene el mismo problema. Los hooks `command` con evento `PreToolUse` corren automáticamente antes de la tool call, sin pasar por el modelo — si el script devuelve exit code 2, la acción se bloquea sin importar qué "pensó" Claude. Es el único de los cuatro mecanismos de permisos (hooks → reglas → modo → sandbox) que no depende del razonamiento del modelo en ningún punto.

---

## Cierre del curso

7 módulos completados, 8 tests aprobados (diagnóstico + 6 mini-tests de módulo + examen final), con un promedio consistente de dominio alto en todos los temas. El curso cubrió, aplicado al caso de validación multiplataforma de Ansible (Linux, Windows, IOS/Nexus):

- Elección de arquitectura de orquestación (Módulo 1)
- Implementación concreta con Claude Code: subagents, memoria, hooks, skills (Módulo 2)
- Diseño e implementación de un servidor MCP propio con seguridad de vaults (Módulo 3)
- El ecosistema equivalente en GitHub Copilot, con sus diferencias clave (Módulo 4)
- Comunicación robusta entre agentes, incluyendo el estándar cross-vendor A2A (Módulo 5)
- Control de autonomía, guardrails y auditoría end-to-end (Módulo 6)
- Ensamblaje de todo lo anterior en un sistema production-ready (Módulo 7)

*Fin del archivo de lecciones.*
