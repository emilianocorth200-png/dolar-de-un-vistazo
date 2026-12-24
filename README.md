# Dólar de un vistazo

Dice en una frase si el dólar está caro, normal o barato frente a los últimos 3 meses, o frente a tu última compra. Usa el tipo de cambio FIX del Banco de México, solo como referencia.

## Ponerla en línea
1. Saca un token gratuito en https://www.banxico.org.mx/SieAPIRest/service/v1/token
2. En el repositorio: Settings > Secrets and variables > Actions > New repository secret. Nombre: `BANXICO_TOKEN`. Valor: el token.
3. Settings > Pages > Source: **GitHub Actions**.
4. Actions > Actualizar y publicar > Run workflow.

El precio se actualiza de lunes a viernes después de las 12:00. Si un día falla, la app conserva el último dato y muestra su fecha.

El token nunca va en el código: solo en el secreto.
