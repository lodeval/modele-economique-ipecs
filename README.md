'''# Modèle IPEC-S & Fonds Mutuel Contracyclique
**De la rente de rareté à la puissance productive collective : modélisation économique et simulation financière d'un système alternatif de financement de l'innovation.**

[![License: MIT](https://shields.io)](https://opensource.org)
[![Python 3.9+](https://shields.io)](https://python.org)
[![Status: Research Prototype](https://shields.io)]()

---

## 🎯 Résumé du projet

Les systèmes contemporains de financement de l'innovation reposent sur un paradoxe : pour rémunérer la R&D, ils organisent juridiquement et techniquement la rareté (brevets exclusifs, secret industriel, verrouillage d'écosystèmes) autour de la connaissance, qui est pourtant un bien non-rival.

Ce dépôt contient **le Livre Blanc théorique** et **le moteur de simulation Python** d'une architecture institutionnelle alternative articulant **marché libre**, **mutualisation contracyclique** et **non-appropriation des interfaces** :

1. **Mesurer** la contribution nette d'une technologie à la puissance productive collective via l'**IPEC-S**.
2. **Allouer** le capital en amont vers les projets offrant le plus grand surplus productif actualisé (tout en protégeant la recherche fondamentale).
3. **Mutualiser** le risque scientifique en protégeant l'échec documenté.
4. **Rémunérer** les innovateurs en aval selon les gains réels et leur diffusion libre.
5. **Recycler** une fraction des gains de productivité via un **Dividende Productif Sociétal (DPS)** dans un **Fonds mutuel autonome**.
6. **Restituer** l'excédent capacitaire sous forme de temps libéré (**Droit de vacance capacitaire**), encadré par une gouvernance anti-captation (séparation des 5 fonctions et droit de *fork*).

---

## 📐 Fondements mathématiques

### 1. L'Indice de Performance Économique et Capacitaire Sociétal (IPEC-S)
Calculé au sein d'une même **classe fonctionnelle** (service rendu identique, à qualité et durée de vie équivalentes) et normalisé autour de 1,00 :

\[\text{IPEC-S}_i = \frac{S_i}{R_i \times K_i}\]

Avec \(K_i = 1 + K_{\text{substitution}} + K_{\text{évolutif}}\) intégrant l'inertie de remplacement statique et le verrouillage des métacapacités (fermeture des interfaces).

### 2. Règle d'allocation amont (\(\text{Priorité}_i\))
Sélection des projets appliqués (60 % du budget, complétés par 25 % pour la recherche fondamentale et 15 % par loterie pondérée après filtre scientifique) :

\[\text{Priorité}_i = \frac{\left(\sum_k \Delta \text{IPEC-S}_{i,k} \times V_{i,k}\right) \times P_i}{\text{Budget}_i \times (1 + r)^{t_i}}\]

### 3. Dividende Productif Sociétal (DPS) & Droit de vacance
* **Auto-alimentation du Fonds :** Les entreprises adoptant une innovation libre financée par le Fonds conservent 75 % à 85 % de leurs économies nettes et reversent un DPS contracyclique pendant 5 ans à compter du seuil d'adoption effective :

\[\text{DPS} = \tau_{\text{DPS}} \times G_{\text{additionnel vérifié}} \quad (\tau_{\text{DPS}} \in [15\%, 25\%])\]

* **Restitution temporelle (Droit de vacance) :** Déclenchée uniquement au-delà d'un seuil tampon θ d'excédent capacitaire vérifié (\(E_{c,j}\)) à couverture des besoins sociaux constante (\(S_{t,j} \ge S_{\text{seuil},j}\)) :

\[\Delta T_{\text{vacance}, j} = \lambda_t \times \max\left(0, E_{c,j} - \theta\right) \times H_{0,j}\]

---

## 📊 Aperçu des résultats de simulation (Horizon 15 ans)

Le script `src/simulation_15ans.py` modélise un Fonds doté de **100 M€** initiaux (réserve de sécurité plancher à **30 M€**) répartis sur 4 cohortes d'horizons différents (rapide, industriel, rupture, infrastructure).

| Scénario | Hypothèses clés | Point bas du capital | Capital en An 15 | Verdict institutionnel |
| :--- | :--- | :---: | :---: | :--- |
| **Nominal** | Taux de succès standards, délivrance nominale | 46,09 M€ *(An 5)* | **61,91 M€** | Autofinancé dès l'An 5, régime stationnaire stable. |
| **Crise (Non-stabilisé)** | Succès ÷ 2, retards +2 ans, taux fixes | 22,84 M€ *(An 15)* | **22,84 M€** | Érosion lente sous la réserve de sécurité. |
| **Crise (Stabilisé)** | Succès ÷ 2, retards +2 ans + **Régulation contracyclique** | 45,36 M€ *(An 6)* | **42,66 M€** | **Réserve de 30 M€ préservée**, rebond autonome. |

---

## 🚀 Installation et exécution

### Prérequis
* Python 3.9 ou supérieur
* `numpy` et `pandas`

### Lancement rapide

```bash
# 1. Cloner le dépôt
git clone https://github.com
cd ipec-s-mutual-fund-model

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Lancer l'audit des trajectoires sur 15 ans
python src/simulation_15ans.py
```

---

## 📂 Structure du dépôt

```text
├── README.md                  # Présentation générale et synthèse des résultats
├── docs/
│   └── livre_blanc_ipecs.md   # Doctrine complète (Critique, IPEC-S, Fonds, Gouvernance anti-captation)
├── src/
│   └── simulation_15ans.py    # Modèle déterministe multi-cohortes (Nominal vs Crise)
└── requirements.txt           # Dépendances Python
```

---

## 🤝 Contributions & Pistes d'audit

Ce travail est un prototype de recherche ouverte. Les contributions, critiques méthodologiques et extensions sont les bienvenues, notamment sur :
* L'implémentation d'une **simulation Monte-Carlo** (1 000 tirages stochastiques) pour tester les queues de distribution.
* La calibration empirique des protocoles sectoriels ($S, R, K$) sur un bac à sable **Logiciel & IA**.
* La formalisation juridique des statuts de séparation des cinq fonctions (définition, application, allocation, contrôle, révision).

---
*Document et code placés sous licence libre (MIT / CC-BY-4.0) conformément au principe d'inappropriabilité de l'interface.*
 '''
