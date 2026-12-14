# Interacciones con el LLM

Como parte de la documentación del proyecto (y siguiendo la instrucción de Fintual: *"Important: If you use LLMs that’s ok, but you must share the conversations"*), se registran las interacciones realizadas con el asistente de IA durante el desarrollo.

---

## Prompt 1: Entendiendo la lógica de rebalanceo con el Método Feynman
**Usuario:**
> ayudame a entender mejor con metodo feynman esta parte:
> Provide a portfolio rebalance method to know which Stocks should be sold and which ones should be bought to have a balanced Portfolio based on the portfolio’s allocation

**Resumen de la respuesta del Asistente:**
- Explicó el rebalanceo de un portafolio usando una analogía sencilla de una canasta de frutas y un ejemplo numérico de 4 pasos (portafolio total de $1,000 con objetivo de 40% META y 60% AAPL):
  1. Calcular el valor total actual del portafolio: $V = \sum (\text{acciones}_i \times \text{precio}_i)$
  2. Calcular el valor ideal (objetivo) para cada acción: $\text{ValorObjetivo}_i = V \times \text{porcentaje}_i$
  3. Calcular la diferencia monetaria: $\Delta V_i = \text{ValorObjetivo}_i - \text{ValorActual}_i$ ($\Delta V_i > 0 \Rightarrow \text{COMPRAR (BUY)}$, $\Delta V_i < 0 \Rightarrow \text{VENDER (SELL)}$)
  4. Convertir esa diferencia de dinero en cantidad de acciones: $\Delta \text{acciones}_i = |\Delta V_i| / \text{precio}_i$
- Identificó los casos borde principales:
  1. Acciones que están en el portafolio actual pero tienen 0% en la distribución objetivo (deben venderse por completo).
  2. Acciones que están en la distribución objetivo pero de las cuales aún se tienen 0 acciones (deben comprarse desde cero).
  3. Portafolios que ya están balanceados (no requieren órdenes de compra ni venta).

---

## Prompt 2: Dockerización del proyecto en `tarea-fintual`
**Usuario:**
> dockeriza la aplicacion en /Users/carlosrubio/Documents/workspace/my-playground/tarea-fintual

**Resumen de la respuesta del Asistente:**
- Creó los archivos `Dockerfile`, `docker-compose.yml` y `.dockerignore` en `/Users/carlosrubio/Documents/workspace/my-playground/tarea-fintual` utilizando la imagen oficial `ghcr.io/astral-sh/uv:python3.11-bookworm-slim` para sincronizar dependencias con `uv` y ejecutar `uv run main.py`.
