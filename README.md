# Cashflow Boncer

Calculadora de flujo de fondos para Boncer y Lecer (cupón cero, ajuste por CER).
Cargás bono, fecha de liquidación, precio por 1 VN y nominales, y devuelve:

- TIR real (TEA), monto invertido, cobro al vencimiento, TIR nominal, paridad y plazo.
- Flujo de fondos en pesos y en términos reales (unidades de CER).
- Devengamiento mensual a TIR efectiva: precio devengado, devengado del mes, ajuste CER, intereses y saldo.

Solo usa CER publicado: no proyecta inflación. Si el CER del vencimiento todavía no salió, el cobro figura como pendiente.

## Metodología

- **CER aplicable**: el de 10 días hábiles antes de cada fecha (compra, cierres de mes, emisión y vencimiento).
- **Días hábiles**: no cuentan los feriados nacionales ni los días que BYMA marca como "con negociación, sin liquidación"
  (puentes turísticos, Día del Bancario, 24/12, 31/12). Verificado con el pago del TZXD6 (324,04 cada 100 VN, CER del 27/11/2026).
- **CER base**: el de 10 hábiles antes de la fecha de emisión de cada bono (se calcula solo; se puede pisar a mano).
- **TIR real**: flujos divididos por el CER de su fecha. Pagás `precio / CER compra`, cobrás `1 / CER base`.
- **Devengamiento**: `precio × (CER_t / CER compra) × (1 + TIR)^(días / 365)`.
  Ajuste CER del mes = saldo anterior × suba del CER; intereses = devengado − ajuste.

## Datos

| Archivo | Qué es | Cómo se actualiza |
|---|---|---|
| `cer.csv` | Serie diaria de CER desde 2023 | La página intenta primero la API del BCRA; este archivo es el respaldo. Lo actualiza solo la GitHub Action. |
| `feriados.csv` | Días no hábiles 2025–2029 | Se suma a los feriados de ArgentinaDatos. 2027 en adelante: estimados, sin puentes. Agregá los días sin liquidación de BYMA cuando se publiquen. |

Los bonos (emisión y vencimiento) están en la lista `B` al principio del script de `index.html`.

## Publicar en GitHub Pages

1. Subí al repo `index.html`, `README.md`, `cer.csv`, `feriados.csv` y `actualizar_cer.py` (todos en la raíz).
2. **Add file → Create new file**, nombre `.github/workflows/actualizar-cer.yml`, y pegá el contenido de `actualizar-cer.yml`.
3. **Settings → Pages**: Deploy from a branch, rama `main`, carpeta `/ (root)`.
4. **Settings → Actions → General → Workflow permissions**: Read and write permissions.
5. **Actions → Actualizar CER → Run workflow** para la primera actualización. Después corre sola todos los días.

Para probarla en tu compu: `python -m http.server` dentro de la carpeta y abrí `http://localhost:8000`.
