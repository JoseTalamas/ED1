# Validador de Paréntesis y Símbolos – MVC con Tkinter

Este proyecto es un **validador de paréntesis, corchetes y llaves** usando:
- Estructura **MVC** (Modelo, Vista, Controlador)
- Interfaz gráfica con **Tkinter**
- **Pilas implementadas con nodos** (estructura LIFO)

## 📂 Estructura del Proyecto

```
brace_checker_mvc/
├── controller/
│   └── checker_controller.py
├── model/
│   ├── brace_checker_model.py
│   └── stack_node.py
├── view/
│   └── brace_checker_view.py
└── main.py
```

## ▶️ Cómo Ejecutarlo

### 1. Requisitos

- Python 3.x
- Tkinter (ya viene incluido en la mayoría de instalaciones de Python)

### 2. Ejecutar

Abre una terminal en la carpeta `brace_checker_mvc` y ejecuta:

```bash
python main.py
```

### 3. Uso

1. Ingresa una expresión como:  
   ```
   {[()]} o ({[]}) o (([{}]))
   ```

2. Presiona el botón **Validar**.

3. Verás un mensaje indicando si la expresión está balanceada ✅ o no ❌.

---