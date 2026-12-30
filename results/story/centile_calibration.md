# Held-out centile calibration (review item C198)

Fraction of held-out observations below each model-predicted centile. A calibrated model puts the observed value on the nominal one. Bands are patient-clustered bootstrap 95% CIs.

**internal held-out normals** — max |observed − nominal| = **9.2 points** (median 1.1); 42,631 observations, 1,454 patients.

**external no-slowing (SAI-100)** — max |observed − nominal| = **8.7 points** (median 2.0); 1,841 observations, 53 patients.

## Per-stage coverage and discrepancy

| arm | stage | observations | patients | median \|observed − nominal\| | max |
|---|---|---|---|---|---|
**Reference denominator.** The norm-fitting reference is every clean-normal, cleanly paired recording with a known age: **10,216**. That is not the 10,189 clean-normal count in Table 1, which is additionally restricted by the recording-level inclusion filter that defines the 25,536-recording analysis cohort; norm fitting is deliberately not gated on it, since a wider normal reference is the conservative choice. The difference is 27 recordings.

**Held-out split.** The norms are fitted on a seeded **3,000**-recording sample of the clean-normal reference; the remaining **7,216** clean-normal recordings (**6,779** patients) are held out and are what this page scores.

| internal held-out normals | W | 42,631 | 1,454 | 0.9 | 5.4 |
| internal held-out normals | N1 | 14,113 | 1,275 | 0.6 | 3.2 |
| internal held-out normals | N2 | 17,820 | 1,086 | 1.1 | 2.6 |
| internal held-out normals | N3 | 4,836 | 420 | 3.7 | 9.2 |
| internal held-out normals | REM | 8,629 | 1,155 | 0.8 | 4.0 |
| external no-slowing (SAI-100) | W | 1,841 | 53 | 3.0 | 7.1 |
| external no-slowing (SAI-100) | N1 | 298 | 43 | 1.7 | 7.2 |
| external no-slowing (SAI-100) | N2 | 402 | 33 | 2.0 | 7.8 |
| external no-slowing (SAI-100) | REM | 433 | 49 | 1.6 | 8.7 |

| stage | feature | arm | nominal | observed | 95% CI |
|---|---|---|---|---|---|
| W | relative delta | internal held-out normals | 3 | 2.08 | 1.7–2.51 |
| W | relative delta | internal held-out normals | 10 | 9.61 | 8.67–10.66 |
| W | relative delta | internal held-out normals | 25 | 25.76 | 24.31–27.57 |
| W | relative delta | internal held-out normals | 50 | 50.77 | 49.02–52.77 |
| W | relative delta | internal held-out normals | 75 | 73.68 | 72.14–75.31 |
| W | relative delta | internal held-out normals | 90 | 89.17 | 88.18–90.15 |
| W | relative delta | internal held-out normals | 97 | 97.43 | 97.0–97.86 |
| W | relative delta | external no-slowing (SAI-100) | 3 | 1.41 | 0.11–3.6 |
| W | relative delta | external no-slowing (SAI-100) | 10 | 7.17 | 3.08–12.26 |
| W | relative delta | external no-slowing (SAI-100) | 25 | 21.02 | 13.84–28.64 |
| W | relative delta | external no-slowing (SAI-100) | 50 | 46.61 | 36.08–57.26 |
| W | relative delta | external no-slowing (SAI-100) | 75 | 70.72 | 62.06–79.93 |
| W | relative delta | external no-slowing (SAI-100) | 90 | 86.09 | 78.95–92.24 |
| W | relative delta | external no-slowing (SAI-100) | 97 | 95.98 | 93.09–98.16 |
| W | log TAR | internal held-out normals | 3 | 1.71 | 1.21–2.21 |
| W | log TAR | internal held-out normals | 10 | 8.69 | 7.44–10.12 |
| W | log TAR | internal held-out normals | 25 | 24.95 | 22.97–27.0 |
| W | log TAR | internal held-out normals | 50 | 50.3 | 48.2–52.49 |
| W | log TAR | internal held-out normals | 75 | 74.79 | 73.22–76.53 |
| W | log TAR | internal held-out normals | 90 | 90.22 | 89.29–91.08 |
| W | log TAR | internal held-out normals | 97 | 98.45 | 98.14–98.74 |
| W | log TAR | external no-slowing (SAI-100) | 3 | 0.38 | 0.0–0.84 |
| W | log TAR | external no-slowing (SAI-100) | 10 | 5.05 | 1.69–8.77 |
| W | log TAR | external no-slowing (SAI-100) | 25 | 19.07 | 12.34–26.04 |
| W | log TAR | external no-slowing (SAI-100) | 50 | 45.68 | 34.88–56.17 |
| W | log TAR | external no-slowing (SAI-100) | 75 | 71.27 | 61.39–79.27 |
| W | log TAR | external no-slowing (SAI-100) | 90 | 87.72 | 80.05–93.53 |
| W | log TAR | external no-slowing (SAI-100) | 97 | 98.1 | 95.81–99.52 |
| W | log DAR | internal held-out normals | 3 | 0.32 | 0.23–0.43 |
| W | log DAR | internal held-out normals | 10 | 4.61 | 3.96–5.4 |
| W | log DAR | internal held-out normals | 25 | 21.94 | 20.33–23.76 |
| W | log DAR | internal held-out normals | 50 | 48.59 | 46.45–50.7 |
| W | log DAR | internal held-out normals | 75 | 73.43 | 71.72–75.01 |
| W | log DAR | internal held-out normals | 90 | 88.88 | 87.79–89.86 |
| W | log DAR | internal held-out normals | 97 | 97.09 | 96.72–97.44 |
| W | log DAR | external no-slowing (SAI-100) | 3 | 0.05 | 0.0–0.18 |
| W | log DAR | external no-slowing (SAI-100) | 10 | 2.93 | 0.67–6.23 |
| W | log DAR | external no-slowing (SAI-100) | 25 | 17.93 | 11.43–24.85 |
| W | log DAR | external no-slowing (SAI-100) | 50 | 48.67 | 37.64–57.31 |
| W | log DAR | external no-slowing (SAI-100) | 75 | 73.49 | 62.42–81.52 |
| W | log DAR | external no-slowing (SAI-100) | 90 | 89.35 | 80.22–94.22 |
| W | log DAR | external no-slowing (SAI-100) | 97 | 99.19 | 98.55–99.7 |
| N1 | relative delta | internal held-out normals | 3 | 2.78 | 2.32–3.3 |
| N1 | relative delta | internal held-out normals | 10 | 9.45 | 8.4–10.37 |
| N1 | relative delta | internal held-out normals | 25 | 24.97 | 23.22–26.51 |
| N1 | relative delta | internal held-out normals | 50 | 49.22 | 47.19–50.97 |
| N1 | relative delta | internal held-out normals | 75 | 73.43 | 71.75–74.97 |
| N1 | relative delta | internal held-out normals | 90 | 89.24 | 88.04–90.32 |
| N1 | relative delta | internal held-out normals | 97 | 96.45 | 95.51–97.24 |
| N1 | relative delta | external no-slowing (SAI-100) | 3 | 2.68 | 0.56–5.66 |
| N1 | relative delta | external no-slowing (SAI-100) | 10 | 10.74 | 5.49–16.94 |
| N1 | relative delta | external no-slowing (SAI-100) | 25 | 29.19 | 19.34–40.1 |
| N1 | relative delta | external no-slowing (SAI-100) | 50 | 51.34 | 40.99–62.63 |
| N1 | relative delta | external no-slowing (SAI-100) | 75 | 78.86 | 70.1–86.18 |
| N1 | relative delta | external no-slowing (SAI-100) | 90 | 92.62 | 87.07–97.24 |
| N1 | relative delta | external no-slowing (SAI-100) | 97 | 97.99 | 96.0–99.6 |
| N1 | log TAR | internal held-out normals | 3 | 2.86 | 2.32–3.42 |
| N1 | log TAR | internal held-out normals | 10 | 8.83 | 7.75–9.85 |
| N1 | log TAR | internal held-out normals | 25 | 23.47 | 21.7–25.45 |
| N1 | log TAR | internal held-out normals | 50 | 48.76 | 46.2–51.01 |
| N1 | log TAR | internal held-out normals | 75 | 74.56 | 72.41–76.78 |
| N1 | log TAR | internal held-out normals | 90 | 90.0 | 88.3–91.8 |
| N1 | log TAR | internal held-out normals | 97 | 96.78 | 95.77–97.86 |
| N1 | log TAR | external no-slowing (SAI-100) | 3 | 2.01 | 0.32–4.43 |
| N1 | log TAR | external no-slowing (SAI-100) | 10 | 6.38 | 3.43–10.45 |
| N1 | log TAR | external no-slowing (SAI-100) | 25 | 17.79 | 11.84–25.09 |
| N1 | log TAR | external no-slowing (SAI-100) | 50 | 43.96 | 32.79–54.32 |
| N1 | log TAR | external no-slowing (SAI-100) | 75 | 73.49 | 63.12–82.15 |
| N1 | log TAR | external no-slowing (SAI-100) | 90 | 91.95 | 86.33–95.95 |
| N1 | log TAR | external no-slowing (SAI-100) | 97 | 98.32 | 96.3–99.72 |
| N1 | log DAR | internal held-out normals | 3 | 2.39 | 1.91–2.91 |
| N1 | log DAR | internal held-out normals | 10 | 8.47 | 7.53–9.66 |
| N1 | log DAR | internal held-out normals | 25 | 22.99 | 21.26–25.09 |
| N1 | log DAR | internal held-out normals | 50 | 46.82 | 44.58–49.27 |
| N1 | log DAR | internal held-out normals | 75 | 73.22 | 71.27–75.11 |
| N1 | log DAR | internal held-out normals | 90 | 89.51 | 88.02–90.77 |
| N1 | log DAR | internal held-out normals | 97 | 96.38 | 95.4–97.26 |
| N1 | log DAR | external no-slowing (SAI-100) | 3 | 2.01 | 0.0–5.75 |
| N1 | log DAR | external no-slowing (SAI-100) | 10 | 8.05 | 3.98–12.73 |
| N1 | log DAR | external no-slowing (SAI-100) | 25 | 22.48 | 17.05–28.79 |
| N1 | log DAR | external no-slowing (SAI-100) | 50 | 50.67 | 40.61–61.6 |
| N1 | log DAR | external no-slowing (SAI-100) | 75 | 76.51 | 65.24–86.51 |
| N1 | log DAR | external no-slowing (SAI-100) | 90 | 92.28 | 87.68–96.18 |
| N1 | log DAR | external no-slowing (SAI-100) | 97 | 98.66 | 96.52–100.0 |
| N2 | relative delta | internal held-out normals | 3 | 2.86 | 2.11–3.59 |
| N2 | relative delta | internal held-out normals | 10 | 8.52 | 7.28–9.69 |
| N2 | relative delta | internal held-out normals | 25 | 22.36 | 20.47–24.13 |
| N2 | relative delta | internal held-out normals | 50 | 48.11 | 45.77–50.5 |
| N2 | relative delta | internal held-out normals | 75 | 74.93 | 73.0–77.04 |
| N2 | relative delta | internal held-out normals | 90 | 90.45 | 89.16–91.67 |
| N2 | relative delta | internal held-out normals | 97 | 97.37 | 96.75–98.07 |
| N2 | relative delta | external no-slowing (SAI-100) | 3 | 1.99 | 0.46–3.72 |
| N2 | relative delta | external no-slowing (SAI-100) | 10 | 9.7 | 4.76–15.56 |
| N2 | relative delta | external no-slowing (SAI-100) | 25 | 29.6 | 19.48–40.24 |
| N2 | relative delta | external no-slowing (SAI-100) | 50 | 56.22 | 43.92–67.57 |
| N2 | relative delta | external no-slowing (SAI-100) | 75 | 81.09 | 74.43–87.73 |
| N2 | relative delta | external no-slowing (SAI-100) | 90 | 93.78 | 90.11–96.96 |
| N2 | relative delta | external no-slowing (SAI-100) | 97 | 98.76 | 97.42–100.0 |
| N2 | log TAR | internal held-out normals | 3 | 5.06 | 3.91–6.35 |
| N2 | log TAR | internal held-out normals | 10 | 11.89 | 10.21–13.64 |
| N2 | log TAR | internal held-out normals | 25 | 25.38 | 23.34–27.4 |
| N2 | log TAR | internal held-out normals | 50 | 48.78 | 46.35–51.17 |
| N2 | log TAR | internal held-out normals | 75 | 75.31 | 73.25–77.35 |
| N2 | log TAR | internal held-out normals | 90 | 91.64 | 90.41–92.88 |
| N2 | log TAR | internal held-out normals | 97 | 98.06 | 97.46–98.59 |
| N2 | log TAR | external no-slowing (SAI-100) | 3 | 2.99 | 0.8–5.8 |
| N2 | log TAR | external no-slowing (SAI-100) | 10 | 11.69 | 5.62–18.12 |
| N2 | log TAR | external no-slowing (SAI-100) | 25 | 21.39 | 13.79–29.99 |
| N2 | log TAR | external no-slowing (SAI-100) | 50 | 51.24 | 36.92–64.72 |
| N2 | log TAR | external no-slowing (SAI-100) | 75 | 74.63 | 61.99–85.92 |
| N2 | log TAR | external no-slowing (SAI-100) | 90 | 89.3 | 82.35–95.33 |
| N2 | log TAR | external no-slowing (SAI-100) | 97 | 97.01 | 94.66–99.07 |
| N2 | log DAR | internal held-out normals | 3 | 3.27 | 2.6–4.05 |
| N2 | log DAR | internal held-out normals | 10 | 9.44 | 8.21–10.76 |
| N2 | log DAR | internal held-out normals | 25 | 22.9 | 21.22–24.81 |
| N2 | log DAR | internal held-out normals | 50 | 47.96 | 45.51–50.41 |
| N2 | log DAR | internal held-out normals | 75 | 74.42 | 72.17–76.68 |
| N2 | log DAR | internal held-out normals | 90 | 89.2 | 87.67–90.66 |
| N2 | log DAR | internal held-out normals | 97 | 95.92 | 94.99–96.75 |
| N2 | log DAR | external no-slowing (SAI-100) | 3 | 4.98 | 1.82–8.71 |
| N2 | log DAR | external no-slowing (SAI-100) | 10 | 12.44 | 6.67–18.12 |
| N2 | log DAR | external no-slowing (SAI-100) | 25 | 29.85 | 18.56–41.07 |
| N2 | log DAR | external no-slowing (SAI-100) | 50 | 55.47 | 42.38–66.81 |
| N2 | log DAR | external no-slowing (SAI-100) | 75 | 82.84 | 74.22–90.32 |
| N2 | log DAR | external no-slowing (SAI-100) | 90 | 92.79 | 87.43–97.23 |
| N2 | log DAR | external no-slowing (SAI-100) | 97 | 98.51 | 96.7–100.0 |
| N3 | relative delta | internal held-out normals | 3 | 0.97 | 0.53–1.5 |
| N3 | relative delta | internal held-out normals | 10 | 4.86 | 3.41–6.7 |
| N3 | relative delta | internal held-out normals | 25 | 20.41 | 17.4–24.13 |
| N3 | relative delta | internal held-out normals | 50 | 56.74 | 52.54–60.99 |
| N3 | relative delta | internal held-out normals | 75 | 84.24 | 80.49–87.71 |
| N3 | relative delta | internal held-out normals | 90 | 94.56 | 91.37–96.84 |
| N3 | relative delta | internal held-out normals | 97 | 98.14 | 96.17–99.44 |
| N3 | log TAR | internal held-out normals | 3 | 6.2 | 4.46–8.41 |
| N3 | log TAR | internal held-out normals | 10 | 14.41 | 11.72–17.65 |
| N3 | log TAR | internal held-out normals | 25 | 28.72 | 24.79–32.8 |
| N3 | log TAR | internal held-out normals | 50 | 52.38 | 48.05–57.01 |
| N3 | log TAR | internal held-out normals | 75 | 76.92 | 72.54–80.86 |
| N3 | log TAR | internal held-out normals | 90 | 92.97 | 90.86–94.96 |
| N3 | log TAR | internal held-out normals | 97 | 98.22 | 97.45–98.91 |
| N3 | log DAR | internal held-out normals | 3 | 3.45 | 2.38–4.64 |
| N3 | log DAR | internal held-out normals | 10 | 12.1 | 9.79–14.38 |
| N3 | log DAR | internal held-out normals | 25 | 30.46 | 26.54–34.4 |
| N3 | log DAR | internal held-out normals | 50 | 56.7 | 52.54–61.23 |
| N3 | log DAR | internal held-out normals | 75 | 80.27 | 76.71–83.72 |
| N3 | log DAR | internal held-out normals | 90 | 94.35 | 92.62–95.97 |
| N3 | log DAR | internal held-out normals | 97 | 98.88 | 98.23–99.41 |
| REM | relative delta | internal held-out normals | 3 | 2.76 | 2.13–3.3 |
| REM | relative delta | internal held-out normals | 10 | 9.13 | 7.93–10.3 |
| REM | relative delta | internal held-out normals | 25 | 23.02 | 21.04–25.33 |
| REM | relative delta | internal held-out normals | 50 | 46.04 | 43.49–48.46 |
| REM | relative delta | internal held-out normals | 75 | 72.53 | 70.09–74.7 |
| REM | relative delta | internal held-out normals | 90 | 89.27 | 87.76–90.74 |
| REM | relative delta | internal held-out normals | 97 | 97.09 | 96.48–97.69 |
| REM | relative delta | external no-slowing (SAI-100) | 3 | 2.31 | 0.83–4.35 |
| REM | relative delta | external no-slowing (SAI-100) | 10 | 11.78 | 7.06–20.27 |
| REM | relative delta | external no-slowing (SAI-100) | 25 | 29.79 | 19.96–42.77 |
| REM | relative delta | external no-slowing (SAI-100) | 50 | 58.66 | 45.82–72.0 |
| REM | relative delta | external no-slowing (SAI-100) | 75 | 76.21 | 65.48–87.16 |
| REM | relative delta | external no-slowing (SAI-100) | 90 | 90.99 | 85.96–95.1 |
| REM | relative delta | external no-slowing (SAI-100) | 97 | 98.61 | 96.56–99.78 |
| REM | log TAR | internal held-out normals | 3 | 2.84 | 2.24–3.47 |
| REM | log TAR | internal held-out normals | 10 | 9.7 | 8.3–11.07 |
| REM | log TAR | internal held-out normals | 25 | 23.92 | 21.75–26.28 |
| REM | log TAR | internal held-out normals | 50 | 46.62 | 43.66–49.61 |
| REM | log TAR | internal held-out normals | 75 | 73.88 | 70.99–76.58 |
| REM | log TAR | internal held-out normals | 90 | 90.71 | 88.57–92.48 |
| REM | log TAR | internal held-out normals | 97 | 97.09 | 95.75–98.18 |
| REM | log TAR | external no-slowing (SAI-100) | 3 | 1.85 | 0.53–4.2 |
| REM | log TAR | external no-slowing (SAI-100) | 10 | 9.01 | 4.26–16.89 |
| REM | log TAR | external no-slowing (SAI-100) | 25 | 24.94 | 16.0–34.77 |
| REM | log TAR | external no-slowing (SAI-100) | 50 | 56.12 | 39.93–69.59 |
| REM | log TAR | external no-slowing (SAI-100) | 75 | 77.83 | 66.4–88.82 |
| REM | log TAR | external no-slowing (SAI-100) | 90 | 91.69 | 85.68–97.28 |
| REM | log TAR | external no-slowing (SAI-100) | 97 | 98.61 | 96.96–99.77 |
| REM | log DAR | internal held-out normals | 3 | 3.07 | 2.48–3.8 |
| REM | log DAR | internal held-out normals | 10 | 9.5 | 8.57–10.87 |
| REM | log DAR | internal held-out normals | 25 | 23.15 | 21.43–25.42 |
| REM | log DAR | internal held-out normals | 50 | 46.65 | 44.01–49.68 |
| REM | log DAR | internal held-out normals | 75 | 72.11 | 69.63–74.63 |
| REM | log DAR | internal held-out normals | 90 | 89.15 | 87.43–90.99 |
| REM | log DAR | internal held-out normals | 97 | 96.72 | 96.02–97.44 |
| REM | log DAR | external no-slowing (SAI-100) | 3 | 2.31 | 0.73–4.62 |
| REM | log DAR | external no-slowing (SAI-100) | 10 | 9.01 | 4.04–15.71 |
| REM | log DAR | external no-slowing (SAI-100) | 25 | 27.25 | 18.52–36.76 |
| REM | log DAR | external no-slowing (SAI-100) | 50 | 54.04 | 38.34–66.28 |
| REM | log DAR | external no-slowing (SAI-100) | 75 | 75.52 | 63.89–85.54 |
| REM | log DAR | external no-slowing (SAI-100) | 90 | 92.84 | 87.53–96.75 |
| REM | log DAR | external no-slowing (SAI-100) | 97 | 98.85 | 97.31–100.0 |
