# Robotic-Arm-Linkage
Design and FE analysis in SolidWorks and Abaqus of an AISI 17-4 PH H1100 robotic arm link (DAE-014). Comparison of Full, Lightweight, and Ribbed configurations to minimize mass while meeting stress and deflection constraints.

# Robotic-Arm-Linkage-FEA-AISI-17-4PH / Progettazione e Analisi FEM Link Robotico

[Versione Italiana](#versione-italiana) | [English Version](#english-version)

---
# Design and Finite Element Analysis of a Robotic Arm Linkage Segment (DAE-014)

This project was created for the second assignment (**DAE-014**) of **Digital Multiphysics Simulation for Machine Design** (Master's Degree in Digital Automation Engineering) by **Antonio Iodice**. The primary objective is to minimize the mass of a robotic arm link while comparing three structural iterations based on mechanical performance, stress levels, and stiffness.

The selected material is **AISI 17-4 PH H1100** precipitation-hardened stainless steel (`rho = 7900 kg/m^3 = 7.9e-9 t/mm^3`, `E = 210 GPa`, `nu = 0.30`, yield strength `sigma_y = 876 MPa`), with a minimum thickness `>= 1.0 mm` and minimum local radius of curvature `>= 2.0 mm`. The layout features a `300 mm` longitudinal center-to-center distance between the four constrained holes and the load hole, with a `1000 N` static load applied at the Reference Point at `75°` clockwise from the horizontal axis (`F2 ~ -965.93 N`, `F3 ~ -258.85 N` via kinematic coupling). Design targets require a yield safety factor `n_y = sigma_y / sigma_vM,max >= 1.5` (hence `sigma_vM,max <= 584 MPa`) and a resultant Reference Point deflection `u_RP <= 2.0 mm`.

### Structural Iterations and Model Comparison

Starting from a preliminary hand sketch, CAD geometry built in SolidWorks (exported as STEP), and finite element simulations in Abaqus, three main iterations were evaluated:

* **Configuration #1 (Solid / Full):** `10 mm` extrusion with edge fillets; mass of `1050.97 g`, peak von Mises stress of `107.0 MPa` (`n_y = 8.19`), Reference Point deflection `u_RP = 0.622 mm`, and stiffness of `1607.9 N/mm`. Structurally safe, though limited by its higher mass.
* **Configuration #2 (Lightweight):** material removed along the longitudinal direction where stresses were lower; mass drops to `713.25 g` (`-32.13%` vs. Solid), but peak stress rises to `567.24 MPa` (`n_y = 1.54`) and `u_RP` reaches `2.642 mm` (`> 2.0 mm`), making it infeasible due to excessive deflection and lower stiffness (`378.5 N/mm`).
* **Configuration #3 (Ripped):** material retained in highly stressed zones while lightening lower-stress regions; mass of `736.26 g` (`-29.94%` vs. Solid), peak stress of `132.98 MPa` (`n_y = 6.59`), deflection `u_RP = 0.8795 mm` (`<= 2.0 mm`), stiffness of `1137.0 N/mm`, and consistent reaction force balance (`RF1` negligible, `RF2` and `RF3` balancing the applied load components).

### Final Selection and Mesh Convergence Check

The **Ripped** configuration (`736.26 g`) was chosen as the lightest feasible design, cutting mass by `314.71 g` (`-29.94%`) compared to the Solid baseline while achieving much better stiffness and deflection control than the Lightweight variant.

A mesh refinement study was performed on this selected model by increasing mesh density around the holes (element size `2`) and along the edges (element size `30`). Reference Point deflection changes by only `+0.07%` (from `0.8795 mm` to `0.8802 mm`, with stiffness essentially unchanged at `1136.2 N/mm`), confirming global stiffness convergence, while peak stress increases from `132.98 MPa` to `146.26 MPa` (`+9.99%`) with a generous safety margin (`n_y = 5.99 >= 1.5`).

<a name="versione-italiana"></a>
## Versione Italiana

# Progettazione e Analisi agli Elementi Finiti di un Link di Braccio Robotico (DAE-014)

Questo progetto è stato sviluppato per il secondo assignment (**DAE-014**) del corso di **Digital Multiphysics Simulation for Machine Design** (Laurea Magistrale in Digital Automation Engineering) ed è firmato da **Antonio Iodice**. L'obiettivo principale è ridurre la massa del componente strutturale del braccio robotico confrontando tre iterazioni progettuali in termini di comportamento meccanico, tensioni e rigidezza.

Il materiale adottato è l'acciaio inossidabile indurito per precipitazione **AISI 17-4 PH H1100** (`rho = 7900 kg/m^3 = 7.9e-9 t/mm^3`, `E = 210 GPa`, `nu = 0.30`, tensione di snervamento `sigma_y = 876 MPa`), con spessore minimo `>= 1.0 mm` e raggio minimo di curvatura locale `>= 2.0 mm`. La geometria presenta un interasse longitudinale di `300 mm` tra i 4 fori di vincolo e il foro di carico, con un carico statico di `1000 N` applicato al Reference Point a `75°` in senso orario rispetto all'asse orizzontale (`F2 ~ -965.93 N`, `F3 ~ -258.85 N` tramite accoppiamento cinematico). I requisiti di progetto impongono un coefficiente di sicurezza a snervamento `n_y = sigma_y / sigma_vM,max >= 1.5` (quindi `sigma_vM,max <= 584 MPa`) e uno spostamento risultante sul Reference Point `u_RP <= 2.0 mm`.

### Iterazioni Strutturali e Confronto tra Configurazioni

A partire dallo schizzo preliminare, dal modello CAD in SolidWorks (esportato in formato STEP) e dalle analisi FEM in Abaqus, sono state esaminate tre varianti principali:

* **Configurazione #1 (Solid / Full):** estrusione di `10 mm` con raccordi sui bordi; massa pari a `1050.97 g`, tensione massima di von Mises `107.0 MPa` (`n_y = 8.19`), spostamento `u_RP = 0.622 mm` e rigidezza `1607.9 N/mm`. Strutturalmente valida ma penalizzata dalla massa elevata.
* **Configurazione #2 (Lightweight):** alleggerimento lungo la direzione longitudinale dove le sollecitazioni risultavano più contenute; la massa scende a `713.25 g` (`-32.13%` rispetto al modello pieno), ma la tensione sale a `567.24 MPa` (`n_y = 1.54`) e lo spostamento `u_RP` raggiunge `2.642 mm` (`> 2.0 mm`), risultando non ammissibile per eccessiva deformazione e minore rigidezza (`378.5 N/mm`).
* **Configurazione #3 (Ripped / Nervata):** mantenimento del materiale nelle zone più sollecitate e alleggerimento mirato dove le tensioni sono inferiori; massa pari a `736.26 g` (`-29.94%` rispetto al modello pieno), tensione massima `132.98 MPa` (`n_y = 6.59`), spostamento `u_RP = 0.8795 mm` (`<= 2.0 mm`), rigidezza `1137.0 N/mm` e corretto equilibrio delle reazioni vincolari (`RF1` trascurabile, `RF2` e `RF3` in equilibrio con i carichi applicati).

### Selezione Finale e Verifica di Convergenza della Mesh

La configurazione **Ripped** (`736.26 g`) è stata selezionata come soluzione ammissibile più leggera, riducendo la massa di `314.71 g` (`-29.94%`) rispetto al modello pieno e migliorando nettamente rigidezza e spostamento rispetto alla variante Lightweight.

Su questa configurazione è stata condotta una verifica di sensibilità della mesh infittendo gli elementi intorno ai fori (taglia `2`) e sui bordi (taglia `30`): lo spostamento sul Reference Point varia solo dello `+0.07%` (da `0.8795 mm` a `0.8802 mm`, con rigidezza praticamente invariata a `1136.2 N/mm`), confermando un'ottima convergenza globale, mentre la tensione massima passa da `132.98 MPa` a `146.26 MPa` (`+9.99%`), mantenendo un ampio margine di sicurezza (`n_y = 5.99 >= 1.5`).

### Repository Structure

```text
├── docs/                # Assignment DAE-014 presentation (PPTX / PDF)
├── cad/                 # CAD models and STEP files
├── models/              # Abaqus FE models and simulation inputs
└── README.md            # Complete project documentation
