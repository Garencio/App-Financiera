# 📉 Radar de Cuotas — Plan de 0 a 100 en 90 días

> Tu primera app real, escrita por ti, línea por línea.
> Guarda este archivo en tu repo como `PLAN.md` y ve marcando cada sesión con una `[x]`.

---

## 0. Las reglas del juego (releer cuando flaquees)

1. **45 minutos, lunes a viernes, apenas llegues a casa.** Antes de acostarte con el teléfono. Sábado: 1 bloque antes de almuerzo.
2. **4 de 5 días = semana ganada.** La sesión cuenta si te sentaste, no si fue brillante.
3. **Toda sesión termina con algo corriendo**, aunque sea una línea nueva que imprime algo.
4. **Tú escribes el código. La IA explica, da esqueletos y revisa.** Nunca pegas nada sin entenderlo. Si copias, transcribes a mano.
5. Al terminar cada sesión: **1 línea en `BITACORA.md`** → fecha, qué hice, qué me trabó.
6. Música de fondo: permitida. Teléfono: en otra parte durante los 45 minutos.
7. Después de la sesión: anime, juegos, lo que quieras. **Sin culpa.** Ya pagaste el día.

---

## 1. La decisión técnica (léela una vez y confía)

Tu idea de "app móvil con base de datos embebida para no tener backend" tiene buen instinto: menos infraestructura = menos fricción. Pero la cumplimos por otro camino:

- **Partimos con Python**, no con React Native. Razones: (a) aprender a programar desde cero en React Native significa aprender JavaScript + TypeScript + React + tooling móvil **al mismo tiempo** — es la receta para abandonar en la semana 2; (b) tu meta a 3 años es ML/AI, y ese mundo vive en Python; (c) Python ya corre en tu PC: ComfyUI, que usas los sábados, está hecho en Python.
- **Las primeras 5 semanas no hay backend ni servidor**: todo corre local en tu PC, primero con un archivo JSON y después con SQLite (una base de datos embebida, exactamente lo que pedías — viene incluida en Python, no se instala nada).
- **El teléfono no lo pierdes**: en la Fase 4 el dashboard queda accesible desde tu celular a través de tu VM de Oracle con Cloudflare Tunnel (el mismo patrón que ya usas con el bazar) y lo agregas a la pantalla de inicio. Se ve y se usa como app.
- **La versión React Native será tu proyecto 2**: reescribir una app que ya conoces de memoria es la mejor forma de aprender un segundo lenguaje.

---

## 2. Protocolo "estoy trabado" (memorízalo)

Cuando algo no funcione — y va a pasar todos los días, es parte del oficio:

1. **Lee el error COMPLETO.** La **última línea** dice el tipo de error (`NameError`, `TypeError`...). Las líneas de arriba dicen **en qué archivo y línea** ocurrió.
2. Busca el tipo de error en la **tabla de la sección 12.1** de este documento.
3. Intenta solo **10–15 minutos**: cambia algo, vuelve a correr, observa. Eso ES programar.
4. ¿Sigues trabado? Usa el **prompt P3** (pista, no solución).
5. ¿Todavía nada? Pide la solución, pero la **transcribes a mano** y le pones un comentario tuyo a cada línea explicando qué hace. Luego usa el **prompt P6** para verificar que entendiste.
6. Anótalo en `BITACORA.md`. Lo que te traba hoy es lo que dominarás en 2 semanas.

**Nunca** cierres una sesión en estado roto sin anotar exactamente dónde quedaste. Tu yo de mañana te lo agradece.

---

## 3. Prompts para tu IA-profesor (cópialos literal)

Aquí inviertes el rol que usas en el trabajo: allá la IA programa y tú decides; acá **la IA enseña y tú programas**.

- **P1 — Explicar:** "Explícame [concepto] en español simple, con un ejemplo sobre cuotas de tarjetas de crédito en pesos chilenos. Máximo 15 líneas, sin tecnicismos innecesarios."
- **P2 — Esqueleto:** "Dame solo el esqueleto de [programa/función] con comentarios `# TODO` que indiquen qué va en cada parte. NO escribas la lógica, la escribo yo."
- **P3 — Pista:** "Este es mi código y este es el error: [pegar ambos]. NO me des la solución. Dame UNA pista de dónde mirar y por qué."
- **P4 — Revisión:** "Revisa este código como profesor exigente pero justo: 1) qué está bien, 2) qué mejorarías y por qué, 3) qué concepto me conviene repasar. No lo reescribas."
- **P5 — Quiz:** "Hazme 5 preguntas sobre [temas de la semana], una por una. Evalúa mis respuestas con honestidad brutal y dime qué repasar."
- **P6 — Verificar comprensión:** "Transcribí este código que me diste. Te explico línea por línea lo que creo que hace: [tu explicación]. Corrígeme donde esté equivocado."

---

## 4. DÍA 0 — Setup (60–90 min, hazlo un sábado o tu primer día)

### 4.1 Instalar Python

**Windows:**
1. Ve a `python.org` → Downloads → descarga la última versión.
2. Al instalar, **marca la casilla "Add Python to PATH"** (crítico, no la saltes).
3. Verifica: abre PowerShell y escribe `python --version`. Si no funciona, prueba `py --version`.

**Ubuntu:**
1. Ya viene instalado. Verifica: `python3 --version`.
2. Instala lo que falta: `sudo apt install python3-pip python3-venv -y`

> 📌 En Windows el comando es `python`; en Ubuntu es `python3`. En este plan escribo `python` — tradúcelo según tu máquina.

### 4.2 Instalar VS Code

1. Descarga de `code.visualstudio.com` e instala.
2. Abre VS Code → pestaña de extensiones (icono de cuadraditos) → instala **"Python"** (de Microsoft).
3. Aprende UN atajo: **Ctrl+`** (o Ctrl+ñ en teclado latino) abre la terminal integrada. Ahí vivirás.

### 4.3 Mini-curso de terminal (10 minutos, en la terminal de VS Code)

```bash
pwd        # (Ubuntu) muestra en qué carpeta estás | en Windows PowerShell también funciona
ls         # lista los archivos de la carpeta (en Windows también sirve: dir)
mkdir prueba   # crea una carpeta
cd prueba      # entra a la carpeta
cd ..          # retrocede una carpeta
```

Truco vital: **flecha arriba** repite el último comando. Lo usarás mil veces al día.

### 4.4 Git y GitHub

1. Instala Git → Windows: `git-scm.com` (siguiente, siguiente, todo por defecto). Ubuntu: `sudo apt install git -y`.
2. Configúralo (una sola vez):
```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu@correo.com"
```
3. Crea tu cuenta en `github.com` (si no tienes) y crea un repositorio nuevo llamado **`radar-cuotas`**, público, **sin** README ni .gitignore (los harás tú).
4. En tu terminal, en la carpeta donde guardas proyectos:
```bash
mkdir radar-cuotas
cd radar-cuotas
git init
```

### 4.5 El archivo MÁS importante del repo: `.gitignore`

Tu repo será **público**, pero tus datos financieros son **privados**. Este archivo le dice a git qué NO subir jamás. Créalo **antes que cualquier código** (en VS Code: File → New File → guardar como `.gitignore`):

```
# Datos personales — NUNCA suben a GitHub
datos.json
*.db

# Entorno y basura de Python
.venv/
__pycache__/
.env
```

(Esto te va a sonar de tu kit de seguridad del trabajo: es la versión doméstica de "no filtrar secretos". Mismo principio, ahora lo aplicas tú a mano.)

### 4.6 Prueba de vida

Crea `hola.py` en VS Code:

```python
print("Hola, soy Benjamín y este es mi primer programa")
```

En la terminal: `python hola.py` → si ves el mensaje, estás vivo. Ahora el primer commit:

```bash
git add .
git commit -m "Día 0: setup completo"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/radar-cuotas.git
git push -u origin main
```

Si GitHub te pide credenciales y la contraseña no funciona, pregúntale a la IA: "cómo crear un personal access token de GitHub para hacer push" — son 3 minutos.

5. Por último crea `BITACORA.md` con tu primera línea: `Día 0: instalé todo, corrí mi primer programa. Me trabó: ___`.

✅ **DONE del Día 0:** ves "Hola..." en tu terminal Y el repo existe en GitHub con `.gitignore`, `hola.py` y `BITACORA.md`.

---

## 5. Mapa del viaje

| Fase | Semanas | Aprendes | Al final tienes |
|---|---|---|---|
| **1. Fundamentos** | 1–3 | variables, listas, diccionarios, funciones, condicionales, bucles, JSON, fechas, errores | CLI v1: tus 6 cuotas reales, con guardado de datos |
| **2. Base de datos** | 4–5 | SQLite, SQL básico, módulos, migraciones | CLI v2 sobre una base de datos de verdad |
| **3. Interfaz** | 6–8 | venv, pip, Streamlit | Dashboard web con métricas, tabla y gráficos |
| **4. Deploy** | 9–10 | servidor Linux, servicios, Cloudflare Tunnel | La app corriendo 24/7, accesible desde tu teléfono |
| **5. Automatización** | 11–13 | APIs, requests, cron, manejo de secretos | Bot de Telegram que te avisa los vencimientos + repo presentable |

Cada fase termina con un **checkpoint**: un quiz (prompt P5) y un tag en git (`git tag v1`, `v2`...). Si el quiz sale mal, la semana siguiente parte repasando. No es castigo, es el sistema funcionando.

---

## 6. FASE 1 — Fundamentos (Semanas 1–3)

### 🗓 Semana 1 — El programa que ya entiende tu plata

#### Sesión 1 — Variables y print `[ ]`

**Concepto (5 min):** usa P1 con "variables y f-strings". Idea central: una variable es una caja con nombre; una f-string es un texto con huecos donde metes variables.

**Manos al teclado:** crea `cuotas.py` y escribe (con TUS montos reales):

```python
# cuotas.py — versión 0.1
sueldo = 920000

cuota_falabella = 45990
cuota_paris = 32500
cuota_dentista = 80000

total_mes = cuota_falabella + cuota_paris + cuota_dentista

print(f"Este mes pago {total_mes} pesos en cuotas")
print(f"Del sueldo me queda {sueldo - total_mes}")
```

Córrelo: `python cuotas.py`. Cambia montos, vuelve a correr, mira cómo cambia.

**Ejercicio de romper (obligatorio):** borra una letra de `total_mes` en el `print` y corre. Acabas de conocer tu primer `NameError`. Léelo completo con calma: te dice el archivo, la línea y el nombre que no existe. Arréglalo. Felicitaciones: ya sabes depurar.

✅ **DONE:** imprime el total del mes y lo que te queda del sueldo. Commit: `git add . && git commit -m "S1: variables y f-strings"`.

#### Sesión 2 — Listas y el bucle `for` `[ ]`

**Concepto:** P1 con "listas y bucle for". Una lista es una caja con varias cosas en orden; `for` es "para cada cosa de la lista, haz esto".

```python
montos = [45990, 32500, 80000, 25990, 15000, 39990]  # tus 6 cuotas

total = 0
for monto in montos:
    total = total + monto
    print(f"Sumando {monto}... voy en {total}")

print(f"Total del mes: {total}")
```

Luego descubre el atajo: `print(sum(montos))` hace lo mismo. Así funciona Python: primero entiendes el mecanismo, después usas el atajo.

✅ **DONE:** tu programa suma las 6 cuotas con un `for` Y con `sum()`.

#### Sesión 3 — Diccionarios `[ ]`

**Concepto:** P1 con "diccionarios en Python". Un diccionario es una ficha con campos con nombre — perfecto para describir UNA cuota:

```python
cuota = {
    "comercio": "Falabella",
    "monto": 45990,
    "pagadas": 3,
    "totales": 12,
}

print(f"{cuota['comercio']}: voy en la cuota {cuota['pagadas']} de {cuota['totales']}")
restante = cuota["monto"] * (cuota["totales"] - cuota["pagadas"])
print(f"Me falta pagar {restante} de esta compra")
```

**Ejercicio de romper:** pide `cuota["color"]` → conoce el `KeyError`. Significa: esa llave no existe en la ficha.

✅ **DONE:** calculas cuánto te falta pagar de una cuota usando sus campos.

#### Sesión 4 — Lista de diccionarios: tu primera "base de datos" `[ ]`

Junta las dos ideas: una **lista** de **fichas**. Escribe TUS 6 cuotas reales:

```python
cuotas = [
    {"comercio": "Falabella", "monto": 45990, "pagadas": 3, "totales": 12},
    {"comercio": "Paris",     "monto": 32500, "pagadas": 1, "totales": 6},
    {"comercio": "Dentista",  "monto": 80000, "pagadas": 2, "totales": 4},
    # ... agrega las otras 3
]

total_mes = 0
deuda_restante = 0

for c in cuotas:
    total_mes += c["monto"]                                  # += es "súmale a lo que ya hay"
    deuda_restante += c["monto"] * (c["totales"] - c["pagadas"])
    print(f"{c['comercio']}: ${c['monto']} — cuota {c['pagadas']}/{c['totales']}")

print(f"\nPago del mes:   ${total_mes}")
print(f"Deuda restante: ${deuda_restante}")
```

Cuando corra, mírala bien: **esa cifra de "deuda restante" es tu fecha de libertad en construcción.** El día que llegue a 0, este programa te lo va a mostrar.

✅ **DONE:** ves tus 6 cuotas reales listadas con el total del mes y la deuda restante.

#### Sesión 5 — Funciones `[ ]`

**Concepto:** P1 con "funciones, parámetros y return". Una función es una máquina con nombre: entra algo, sale algo. Sirve para no repetir código y para pensar en piezas.

Refactoriza lo de ayer (refactorizar = reordenar sin cambiar lo que hace):

```python
def total_del_mes(cuotas):
    total = 0
    for c in cuotas:
        total += c["monto"]
    return total

def deuda_restante(cuotas):
    # TODO tú: igual que arriba, pero con monto * (totales - pagadas)
    ...

print(f"Pago del mes:   ${total_del_mes(cuotas)}")
print(f"Deuda restante: ${deuda_restante(cuotas)}")
```

El `TODO` lo llenas tú. Si te trabas 15 min → protocolo de la sección 2.

✅ **DONE:** el programa hace lo mismo que ayer pero organizado en funciones.

#### Sábado S6 — Juego dirigido `[ ]`

1. Agrega a cada cuota el campo `"dia_pago"` (el día del mes en que vence: 5, 12, 25...).
2. Escribe una función `proxima_a_vencer(cuotas, dia_de_hoy)` que diga cuál cuota vence más pronto. Pista: por ahora compara solo números de día, sin fechas reales — eso viene en la S11.
3. Pide P4 (revisión de profesor) con todo tu código.
4. Commit + agrega al README: "Semana 1: aprendí variables, listas, diccionarios, bucles y funciones".

---

### 🗓 Semana 2 — Que recuerde y converse

#### Sesión 7 — `input()`: el programa te escucha `[ ]`

```python
comercio = input("¿Dónde compraste? ")
monto = int(input("¿Monto de cada cuota? "))   # int() convierte texto a número
totales = int(input("¿Cuántas cuotas? "))

nueva = {"comercio": comercio, "monto": monto, "pagadas": 0, "totales": totales, "dia_pago": 5}
cuotas.append(nueva)        # .append() agrega al final de la lista
```

**Ejercicio de romper:** cuando pida el monto, escribe "hola" → conoce el `ValueError`. Lo arreglarás en la S16; por ahora solo entiéndelo.

✅ **DONE:** agregas una cuota escribiendo por teclado y aparece en la lista.

#### Sesión 8 — `while` + menú: el esqueleto de toda app de consola `[ ]`

Este patrón lo verás en mil programas:

```python
while True:                          # repite para siempre...
    print("\n=== RADAR DE CUOTAS ===")
    print("1. Ver cuotas")
    print("2. Agregar cuota")
    print("3. Salir")
    opcion = input("Elige: ")

    if opcion == "1":
        mostrar(cuotas)              # TODO tú: función que imprime la tabla de la S4
    elif opcion == "2":
        agregar(cuotas)              # TODO tú: lo de la S7 convertido en función
    elif opcion == "3":
        break                        # ...hasta que break lo rompe
    else:
        print("Esa opción no existe, intenta de nuevo")
```

✅ **DONE:** un menú que no muere hasta que eliges salir.

#### Sesión 9 — Guardar en JSON: tu programa ahora tiene memoria 💾 `[ ]`

Hasta hoy, al cerrar el programa todo se borraba. Eso se acaba:

```python
import json   # librería incluida en Python para leer/escribir JSON

def guardar(cuotas):
    with open("datos.json", "w", encoding="utf-8") as archivo:
        json.dump(cuotas, archivo, indent=2, ensure_ascii=False)
```

Llama a `guardar(cuotas)` cada vez que agregues algo. Corre el programa, agrega una cuota, ciérralo, y abre `datos.json` en VS Code: **ahí están tus datos.** Ese momento — cerrar y que siga existiendo — es el primer hito grande. Anótalo en la bitácora.

(¿Te fijaste que `datos.json` no aparece en GitHub? Es tu `.gitignore` del Día 0 haciendo su trabajo.)

✅ **DONE:** los datos sobreviven al cierre del programa.

#### Sesión 10 — Cargar JSON + tu primer `try/except` `[ ]`

```python
def cargar():
    try:
        with open("datos.json", "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []    # primera vez que corres la app: no hay archivo, parte vacía
```

Acabas de aprender el patrón **cargar → modificar → guardar**, que está detrás de casi todo software que usas, desde WhatsApp hasta tu banco.

✅ **DONE:** el programa parte cargando lo guardado, y no explota si el archivo no existe.

#### Sesión 11 — Fechas con `datetime` `[ ]`

```python
from datetime import date

hoy = date.today()
print(f"Hoy es {hoy.day} del mes {hoy.month}")

def dias_para_pago(dia_pago):
    if hoy.day <= dia_pago:
        return dia_pago - hoy.day
    return (30 - hoy.day) + dia_pago   # aproximación; los meses reales vienen después
```

Úsala para mostrar, en el menú "ver cuotas", cuántos días faltan para cada vencimiento.

✅ **DONE:** cada cuota muestra "vence en X días".

#### Sábado S12 — Integración: nace la v1 🎉 `[ ]`

1. Junta todo: menú con **ver / agregar / marcar pagada / salir**, datos persistentes en JSON, días para vencer. "Marcar pagada" = sumarle 1 a `pagadas` de la cuota elegida y guardar.
2. Quiz P5 con los temas de las semanas 1–2.
3. Celebra con un tag: `git commit -m "v1: CLI funcional" && git tag v1 && git push --tags`.

---

### 🗓 Semana 3 — Orden y oficio

- **S13 — CRUD completo `[ ]`:** agrega "editar cuota" y "borrar cuota" al menú (`del lista[i]` borra por posición). Pide P1 con "patrón CRUD": acabas de implementar el patrón más común de la industria — Create, Read, Update, Delete. Toda app que has hecho en el trabajo es, en el fondo, CRUDs con ropa elegante.
- **S14 — Plata chilena `[ ]`:** escribe `def plata(n):` que convierta `45990` en `"$45.990"`. Pista: `f"${n:,}"` pone comas; `.replace(",", ".")` las cambia por puntos. Úsala en TODOS los prints. Detalle pequeño, app que de repente se ve profesional.
- **S15 — Módulos `[ ]`:** separa el código en dos archivos: `logica.py` (todas las funciones de cálculo y datos) y `app.py` (el menú). En `app.py` arriba: `from logica import cargar, guardar, total_del_mes, ...`. ¿Por qué? Lo verás en la Fase 3: la misma lógica servirá para la web sin tocarla. Esto se llama **separar capas** y es el corazón de la arquitectura que ya decides en tu trabajo.
- **S16 — Bordes amables `[ ]`:** envuelve los `int(input(...))` en `try/except ValueError` para que escribir "hola" donde va un número muestre "eso no es un número, intenta de nuevo" en vez de reventar. Regla de oficio: **valida lo que entra del usuario, siempre.**
- **S17 — Limpieza `[ ]`:** nombres descriptivos, borrar código muerto, comentarios que expliquen el *porqué* (el *qué* ya lo dice el código). Pide P4 final de fase.
- **Sábado S18 — CHECKPOINT FASE 1 `[ ]`:** quiz P5 con TODO lo visto. README con una captura de la terminal corriendo tu app. Si algo del quiz salió flojo, anótalo: la semana 4 parte con 1 sesión de repaso antes de seguir.

---

## 7. FASE 2 — Base de datos de verdad: SQLite (Semanas 4–5)

**¿Por qué cambiar el JSON por una base de datos?** El JSON funciona, pero una DB te da consultas ("dame solo las que vencen esta semana"), integridad y el lenguaje SQL que usarás toda tu carrera. SQLite es **embebida**: es un solo archivo en tu PC, viene incluida en Python, cero servidores. Justo lo que pedías.

- **S19 — SQL a mano `[ ]`:** instala **DB Browser for SQLite** (gratis, sqlitebrowser.org) para VER tus datos como tabla. Pide P1 con "CREATE TABLE, INSERT y SELECT explicados simple". Juega 20 min creando una tabla de prueba en DB Browser.
- **S20 — SQLite desde Python `[ ]`:**

```python
import sqlite3

con = sqlite3.connect("radar.db")    # crea el archivo si no existe
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS cuotas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    comercio TEXT NOT NULL,
    monto INTEGER NOT NULL,
    pagadas INTEGER NOT NULL,
    totales INTEGER NOT NULL,
    dia_pago INTEGER
)
""")
con.commit()    # commit = "guarda los cambios de verdad"
```

- **S21 — Insertar con parámetros `[ ]`:**

```python
def insertar_cuota(comercio, monto, pagadas, totales, dia_pago):
    cur.execute(
        "INSERT INTO cuotas (comercio, monto, pagadas, totales, dia_pago) VALUES (?, ?, ?, ?, ?)",
        (comercio, monto, pagadas, totales, dia_pago),
    )
    con.commit()
```

⚠️ Esos `?` no son flojera: son la defensa contra **inyección SQL**. Nunca armes una consulta pegando texto del usuario con `f-strings`. Esto conecta directo con el escaneo de seguridad de tu kit del trabajo — ahora sabes QUÉ detectaba.

- **S22 — Leer `[ ]`:** `cur.execute("SELECT * FROM cuotas")` → `filas = cur.fetchall()` → recórrelas con `for` y muéstralas con tu función `plata()`.
- **S23 — Actualizar y borrar `[ ]`:** `UPDATE cuotas SET pagadas = pagadas + 1 WHERE id = ?` y `DELETE FROM cuotas WHERE id = ?`. Fíjate: el `WHERE` es lo que evita pagarle la cuota a todo Chile.
- **Sábado S24 — Migración `[ ]`:** escribe `migrar.py`: carga tu `datos.json` viejo y mete cada cuota a la DB con un `for`. Acabas de hacer una **migración de datos**, patrón 100% real de la industria. Agrega `radar.db` corre por `.gitignore` (ya está, del Día 0 — verifica).
- **Semana 5 (S25–S29) `[ ]`:** reescribe el menú completo sobre la DB (mismo `app.py`, ahora `logica.py` habla con SQLite en vez de JSON — y como separaste capas en la S15, el menú casi no cambia: esa es la recompensa de la arquitectura). Checkpoint: quiz P5 de SQL + `git tag v2`.

---

## 8. FASE 3 — Interfaz: Streamlit (Semanas 6–8)

Streamlit convierte Python puro en una página web. Sin HTML, sin JavaScript, sin React. Es la herramienta favorita del mundo ML/data para hacer dashboards — o sea, estás aprendiendo doble.

- **S30 — venv + pip (ahora sí) `[ ]`:** hasta ahora usaste solo lo incluido en Python. Para instalar librerías externas, primero un entorno virtual (una burbuja para que las librerías de este proyecto no contaminen tu PC):

```bash
# en la carpeta del proyecto:
python -m venv .venv

# activarlo — Ubuntu:
source .venv/bin/activate
# activarlo — Windows PowerShell:
.venv\Scripts\activate

# verás (.venv) al inicio de la línea. Ahora sí:
pip install streamlit
```

Crea `app_web.py` con dos líneas — `import streamlit as st` y `st.title("📉 Radar de Cuotas")` — y corre `streamlit run app_web.py`. Se abre el navegador con TU página. Hito grande: anótalo.

- **S31 — Métricas `[ ]`:**

```python
import streamlit as st
from logica import cuotas_desde_db, total_del_mes, deuda_restante, plata

st.title("📉 Radar de Cuotas")
cuotas = cuotas_desde_db()

col1, col2 = st.columns(2)
col1.metric("Pago este mes", plata(total_del_mes(cuotas)))
col2.metric("Deuda restante", plata(deuda_restante(cuotas)))
```

Tu `logica.py` de la S15 acaba de servir para una interfaz completamente nueva sin tocarlo. **Eso** es separar capas.

- **S32 — Tabla `[ ]`:** `st.dataframe(cuotas)` muestra tus cuotas como tabla ordenable. Una línea.
- **S33 — Formulario `[ ]`:** con `st.form`, `st.text_input` y `st.number_input`, agrega cuotas desde la web. Pide P2 (esqueleto) y rellena los TODO.
- **S34 — Botones `[ ]`:** un botón "✓ pagué esta" por cuota (`st.button` con `key=fila_id`) que llame a tu `UPDATE` de la S23.
- **Sábado S35 — El gráfico de tu libertad `[ ]`:** calcula cuánto pagarás cada mes futuro y grafícalo:

```python
def compromisos_futuros(cuotas):
    meses = max(c["totales"] - c["pagadas"] for c in cuotas)
    return [
        sum(c["monto"] for c in cuotas if (c["totales"] - c["pagadas"]) > m)
        for m in range(meses)
    ]

st.bar_chart(compromisos_futuros(cuotas))
```

Vas a ver las barras bajando hasta cero, mes a mes. Ese gráfico es la foto de tu fecha de libertad financiera.

- **Semana 7 `[ ]`:** calcula y muestra la **fecha exacta de "deuda cero"**; pinta en rojo lo que vence en menos de 5 días (`st.warning`); pule textos y orden.
- **Semana 8 `[ ]`:** refactor general con P4, screenshot al README, quiz de fase, `git tag v3`. También crea `requirements.txt` (`pip freeze > requirements.txt`): la lista de ingredientes para instalar tu app en otra máquina — lo usarás en la fase siguiente.

---

## 9. FASE 4 — A tu teléfono (Semanas 9–10)

⚠️ Cambio de modo: esto es *operaciones*, no fundamentos. Aquí **sí** deja que la IA te guíe paso a paso con comandos — tu trabajo es entender el mapa, no memorizar cada flag. El mapa es:

1. **Subir el código a tu VM de Oracle:** `git clone` de tu repo dentro de la VM (¿ves? GitHub no era solo vitrina, es tu sistema de distribución). Crear el venv allá e instalar con `pip install -r requirements.txt`.
2. **Probar:** `streamlit run app_web.py` en la VM y verificar que corre.
3. **Mantenerlo vivo:** opción simple para partir: `tmux`. Opción correcta para quedarse: un servicio **systemd** (pide a la IA: "créame un unit file de systemd para correr streamlit con este venv y esta ruta" — y haz que te explique cada línea con P6).
4. **Exponerlo con tu Cloudflare Tunnel** en un subdominio, igual que el bazar. **Y protégelo**: tus finanzas no pueden quedar abiertas a internet — ponle Cloudflare Access con tu correo (gratis para uso personal) o como mínimo la autenticación simple de Streamlit. Pídele a la IA las dos opciones y elige.
5. **En tu teléfono:** abre la URL → menú del navegador → **"Agregar a pantalla de inicio"**. Listo: icono, pantalla completa, tu app móvil. Sin React Native, tal como querías — solo que llegamos por el camino que además te enseñó a programar.

✅ **Checkpoint fase 4:** la abres desde la micro camino al trabajo y funciona. (Y de paso: la micro también es tu sala de inglés — audio en inglés mientras revisas tus cuotas. Doble uso del trayecto.)

---

## 10. FASE 5 — Que te hable sola (Semanas 11–13)

- **S? — Bot de Telegram `[ ]`:** en Telegram busca **@BotFather** → `/newbot` → te da un **token**. Luego mándale un mensaje a tu bot y abre en el navegador `https://api.telegram.org/bot<TU_TOKEN>/getUpdates` para encontrar tu `chat_id`.
- **S? — Secretos fuera del código `[ ]`:** el token NUNCA va en el código ni en git (tu kit del trabajo escanea exactamente esto). Va en una variable de entorno o archivo `.env` (que ya está en tu `.gitignore`):

```python
import os
import requests   # pip install requests

TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

def avisar(texto):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": texto})
```

Acabas de usar tu primera **API externa**. Así conversan los sistemas entre sí; es la misma idea de los endpoints que tu equipo consume en el trabajo.

- **S? — El avisador `[ ]`:** `avisador.py`: lee la DB, y si algo vence en ≤3 días, manda `avisar(f"⚠️ {comercio}: ${monto} vence en {dias} días")`.
- **S? — cron `[ ]`:** en la VM, `crontab -e` y agrega:

```
0 9 * * * /home/ubuntu/radar-cuotas/.venv/bin/python /home/ubuntu/radar-cuotas/avisador.py
```

Todos los días a las 9:00, tu programa trabaja sin ti. **Esa es la automatización que buscabas desde el primer mensaje.**

- **Semana 12 — Features a tu gusto `[ ]`:** ideas: registrar gastos del mes / gráfico de torta por comercio / exportar a CSV / simulador "¿me conviene comprar esto en N cuotas?" que muestre cómo cambiaría tu gráfico de libertad.
- **Semana 13 — Cierre `[ ]`:** README final bilingüe (qué es, screenshot, stack, cómo correrlo, **qué aprendí** — esa sección es oro para tu LinkedIn). Limpieza final con P4. Relee tu `BITACORA.md` desde el día 0: esa distancia es tu prueba de que sí mejoras. Y decide el proyecto 2: **(a)** reescribir Radar en React Native (aprendes JavaScript con un dominio que ya conoces de memoria) o **(b)** pandas + análisis de tus gastos (primer paso firme del camino ML/AI).

---

## 11. ¿Y si me pierdo del plan una semana entera?

Pasa. No se "recupera" estudiando el doble (esa culpa es la que mata los planes). Se retoma así: relees tu última línea de `BITACORA.md`, corres tu app para recordar dónde ibas, y haces la sesión que tocaba. El plan no tiene fechas fijas a propósito: tiene secuencia. Una semana perdida corre todo una semana, y no pasa nada.

---

## 12. Referencia rápida (vuelve aquí cada vez que algo truene)

### 12.1 Errores comunes — qué significan de verdad

| Error | Traducción | Primera cosa que revisar |
|---|---|---|
| `SyntaxError` | Escribiste algo que Python no puede leer | ¿Falta un `:` al final del if/for/def? ¿Paréntesis o comillas sin cerrar? |
| `IndentationError` | La sangría está mal | Lo de adentro de un if/for/def va corrido 4 espacios. Mezclar tab y espacios también lo causa |
| `NameError` | Usaste un nombre que no existe | Typo en el nombre, o lo usaste antes de crearlo |
| `TypeError` | Mezclaste tipos incompatibles | ¿Estás sumando texto con número? `int()` convierte |
| `ValueError` | El tipo era correcto pero el valor no | `int("hola")` — texto que no es número |
| `KeyError` | Esa llave no existe en el diccionario | Typo en la llave, o la ficha no tiene ese campo |
| `IndexError` | Pediste una posición que la lista no tiene | Las listas parten en 0; una lista de 6 llega hasta el índice 5 |
| `FileNotFoundError` | El archivo no está donde lo buscas | ¿Estás corriendo el programa desde la carpeta correcta? |
| `ModuleNotFoundError` | La librería no está instalada... aquí | ¿Activaste el venv? ¿Hiciste `pip install`? |
| `AttributeError` | Ese objeto no tiene esa función/campo | Typo, o el objeto no es del tipo que crees: imprímelo con `print(type(x))` |

### 12.2 Glosario mínimo

**variable**: caja con nombre · **string**: texto entre comillas · **int/float**: número entero / con decimales · **booleano**: `True`/`False` · **lista**: varias cosas en orden, `[a, b, c]` · **diccionario**: ficha de campos con nombre, `{"llave": valor}` · **función**: máquina con nombre — entra algo (`parámetros`), sale algo (`return`) · **condicional**: `if/elif/else`, decide caminos · **bucle**: `for`/`while`, repite · **import**: traer herramientas de otra parte · **módulo**: un archivo .py que se importa · **excepción**: un error que puedes atrapar con `try/except` · **librería**: código de otros listo para usar (se instala con pip) · **venv**: burbuja de librerías por proyecto · **commit**: foto del proyecto en un momento · **repo**: la carpeta del proyecto con todo su historial · **query**: pregunta que le haces a una base de datos.

### 12.3 Patrones que verás toda tu carrera

1. **Cargar → transformar → guardar.** Casi todo programa es esto con distintos disfraces.
2. **CRUD** (crear, leer, actualizar, borrar). Toda app de gestión es CRUDs apilados.
3. **Separar capas**: lógica en un lado, interfaz en otro. Por eso `logica.py` sirvió para la consola Y para la web.
4. **Funciones chicas que hacen UNA cosa**, con nombre que dice la verdad.
5. **Validar todo lo que entra** (del usuario, de un archivo, de internet). La confianza ciega revienta programas.
6. **Errores en los bordes**: `try/except` donde el mundo exterior toca tu código, no regado por todas partes.
7. **DRY** (don't repeat yourself): si copiaste y pegaste lo mismo 2 veces, ahí va una función.
8. **Secretos fuera del código**: tokens y claves en variables de entorno, jamás en git.
9. **Commits chicos y frecuentes** con mensajes que expliquen el porqué.

### 12.4 Chuleta de comandos

```bash
# Terminal
cd carpeta / cd ..       # entrar / retroceder
ls  (o dir)              # listar archivos
python archivo.py        # correr un programa

# Git (el ciclo de todos los días)
git status               # ¿qué cambió?
git add .                # preparar todo lo cambiado
git commit -m "mensaje"  # foto con descripción
git push                 # subir a GitHub
git tag v1               # marcar un hito

# venv
python -m venv .venv                 # crear (una vez)
source .venv/bin/activate            # activar (Ubuntu)
.venv\Scripts\activate               # activar (Windows)
pip install libreria                 # instalar dentro de la burbuja
pip freeze > requirements.txt        # anotar los ingredientes
```

---

## 13. El día 90

Si seguiste esto — aunque hayas perdido semanas en el camino — el día 90 tienes: una app que usas todos los días corriendo en tu propio servidor, un bot que te avisa antes de cada vencimiento, un repo público con historia real, y algo más valioso que todo eso: **cuando la IA te escriba código en el trabajo, vas a entender lo que estás aprobando.** Ese es el salto de "el que le pide a la IA" a "el que dirige a la IA" — y es el que te cambia el sueldo, el techo profesional, y lo que puedes construir para los tuyos.

Primera sesión: mañana, apenas llegues. Sección 4, Día 0. 🚀
