import numpy as np
import pandas as pd

def simuler_modele_ipecs(annees=15, scenario="nominal", seed=42):
    np.random.seed(seed)
    
    # Paramètres initiaux du Fonds Mutuel
    capital = 100.0
    reserve_securite = 30.0
    frais_gestion_taux = 0.015
    
    # Paramètres initiaux de l'économie réelle (pour Droit de vacance)
    H_ref = 100.0          # Temps humain de référence (base 100)
    K_ref = 1.60           # Traînée capacitaire initiale de l'économie
    S_seuil = 100.0        # Besoin social de référence
    theta = 0.10           # Seuil tampon d'excédent capacitaire (10%)
    
    # Historique pour moyenne glissante sur 4 ans (t0)
    historique_HK = [H_ref * K_ref] * 4
    
    # Définition des 4 poches du portefeuille :
    # (part, proba_succes_nom, delai_nom, mult_gain_nom, duree_dps)
    poches = {
        "rapide":      (0.35, 0.70, 1, 2.0, 5),
        "industriel":  (0.35, 0.50, 2, 2.6, 5),
        "rupture":     (0.20, 0.30, 4, 3.5, 7),
        "infra":       (0.10, 0.80, 3, 1.8, 7),
    }
    
    # Ajustement si scénario de crise sévère
    facteur_succes = 0.5 if scenario == "crise" else 1.0
    retard_sup = 2 if scenario == "crise" else 0
    facteur_gain = 0.75 if scenario == "crise" else 1.0
    
    # Registre des flux futurs de gains additionnels nets générés par les cohortes
    gains_economie_annuels = np.zeros(annees + 15)
    reduction_HK_cumulee = 0.0
    
    resultats = []
    
    for t in range(1, annees + 1):
        cap_debut = capital
        
        # 1. Régulation contracyclique (Taux engagement, Taux DPS, Clé lambda vacance)
        if cap_debut >= 70.0:
            taux_eng, taux_dps, lam = 0.25, 0.15, 0.50
        elif cap_debut >= 50.0:
            taux_eng, taux_dps, lam = 0.20, 0.18, 0.45
        elif cap_debut >= 38.0:
            taux_eng, taux_dps, lam = 0.16, 0.22, 0.30
        else:
            taux_eng, taux_dps, lam = 0.12, 0.25, 0.15  # Mode sauvegarde réserve
            
        # Protection absolue du plancher de 30 M€
        investissement = min(cap_debut * taux_eng, max(0.0, cap_debut - reserve_securite))
        frais = cap_debut * frais_gestion_taux
        
        # Taxe d'amorçage dégressive sur les dépendances existantes
        taxe_dep = max(1.5, 7.5 * (0.85 ** (t - 1)))
        
        # 2. Lancement des nouvelles cohortes de l'année t
        for nom, (part, p_nom, d_nom, m_nom, duree) in poches.items():
            mise = investissement * part
            p_eff = p_nom * facteur_succes
            delai_eff = d_nom + retard_sup
            gain_annuel = mise * p_eff * m_nom * facteur_gain
            
            for k in range(delai_eff, delai_eff + duree):
                if t + k - 1 < len(gains_economie_annuels):
                    gains_economie_annuels[t + k - 1] += gain_annuel
                    
        # 3. Perception du DPS sur les innovations adoptées à l'année t
        gain_additionnel_t = gains_economie_annuels[t - 1]
        dps_percu = taux_dps * gain_additionnel_t
        
        # Mise à jour du capital du Fonds
        capital = cap_debut - investissement - frais + taxe_dep + dps_percu
        
        # 4. Dynamique macroéconomique et Droit de vacance capacitaire
        # Chaque million de gain additionnel réduit progressivement le produit H * K
        reduction_HK_cumulee += gain_additionnel_t * 0.08
        HK_actuel = max(60.0, (H_ref * K_ref) - reduction_HK_cumulee)
        
        # Simulation d'un choc externe d'offre en années 7 et 8 (baisse de S_t)
        S_actuel = 92.0 if (scenario == "crise" and t in [7, 8]) else 100.0
        
        # Référence glissante sur les 4 dernières années
        HK_ref_glissant = np.mean(historique_HK[-4:])
        historique_HK.append(HK_actuel)
        
        # Calcul de l'excédent capacitaire Ec
        ratio_couverture = min(1.0, S_actuel / S_seuil)
        Ec = max(0.0, (1.0 - (HK_actuel / HK_ref_glissant)) * ratio_couverture)
        
        # Temps libéré (Droit de vacance en % du temps de travail)
        vacance_pct = lam * max(0.0, Ec - theta) * 100.0
        
        resultats.append({
            "Année": f"An {t}",
            "Cap_Début": round(cap_debut, 2),
            "Invest": round(investissement, 2),
            "Taux_DPS": f"{int(taux_dps*100)}%",
            "DPS_Perçu": round(dps_percu, 2),
            "Taxe_Dép": round(taxe_dep, 2),
            "Cap_Fin": round(capital, 2),
            "Excédent_Ec": f"{round(Ec*100, 1)}%",
            "Lambda": round(lam, 2),
            "Droit_Vacance": f"{round(vacance_pct, 2)}%"
        })
        
    return pd.DataFrame(resultats)

# Exécution comparative
print("=== SCÉNARIO NOMINAL ===")
print(simuler_modele_ipecs(scenario="nominal").to_string(index=False))

print("\n=== SCÉNARIO DE CRISE + CHOC D'OFFRE (AN 7-8) ===")
print(simuler_modele_ipecs(scenario="crise").to_string(index=False))

