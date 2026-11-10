# 🛒 Comparatif UX & Refonte Logicielle PDA Hypermarché (Leclerc)

> **Étude ergonomique, cartographie fonctionnelle et simulateur interactif** comparant les terminaux mobiles de saisie en hypermarché : l'ancien système hérité (**Infomil 26.01** sur Zebra MC33) face à une interface unifiée de nouvelle génération (**Grap / Smart App**).

---

## 🎯 Contexte & Enjeux Métier

Dans la grande distribution (notamment chez E.Leclerc), les employés de rayon utilisent quotidiennement des terminaux durcis (pistolets code-barres / PDA Zebra) pour gérer les stocks, le réassort et la casse :
- **Constat sur l'existant (`Leclerc.txt`)** :
  - Fragmentation des outils : l'opérateur doit jongler entre *Infomil 26.01* (inventaires purs, relevés de prix) et *Grap* (mise en rayon, réassort, analyse de rupture, casse, gestion des supports et palettes).
  - Navigation lourde : arborescences de sous-menus imbriqués sur 4 à 5 niveaux, saisies répétitives de codes gondoles, ergonomie textuelle monochrome datant des années 2000.
- **Objectif de la Refonte (`Leclerc_Comparatif.html`)** :
  - Réduire le nombre de clics par article de 80%.
  - Unifier toutes les actions au sein d'un **scan contextuel unique** : un scan d'EAN affiche immédiatement le stock gondole, le stock réserve, la prochaine livraison et propose en 1 clic les actions pertinentes (Réassort, Casse, Changement d'implantation).

---

## 🏗️ Structure du Dossier

```
Leclerc/
├── Leclerc.txt                # Relevé exhaustif des menus et arborescences Infomil & Grap
├── Leclerc_Comparatif.html    # Simulateur interactif côte-à-côte (Legacy vs Modern UX)
└── README.md                  # Documentation technique
```

---

## 💻 Simulateur Interactif (`Leclerc_Comparatif.html`)

Le fichier HTML est une application de démonstration interactive autonome :
- **À gauche** : Simulation réaliste du terminal Zebra MC33 sous Infomil (écran rétro VT323 monochrome vert/orange, pavé numérique, menus textuels 1 à 5).
- **À droite** : Maquette interactive moderne (Tailwind CSS, FontAwesome, cartes visuelles claires, indicateurs de rupture colorés).
- **Bouton d'interaction** : Un bouton **"Simuler Scan Perle de Lait"** permet d'observer en direct le contraste de fluidité entre les deux systèmes pour une même opération courante.

---

## 🚀 Utilisation

Ouvrir directement `Leclerc_Comparatif.html` dans n'importe quel navigateur web (Chrome, Edge, Firefox). Aucune dépendance ni installation requise (CDN Tailwind & FontAwesome intégrés).

---

## 🔍 Validation & Tests Effectués

| Élément | Résultat | Notes |
|---|---|---|
| Rendu HTML/CSS | ✅ Validé | Interface responsive avec simulation visuelle de terminaux physiques |
| Logique interactive JS | ✅ Validé | Fonction `simulateGlobalScan()` et `resetAll()` opérationnelles |
| Audit fonctionnel | ✅ Complet | Relevé exhaustif de tous les écrans terrain dans `Leclerc.txt` |

---

## 🤖 Guide de Reprise pour une IA

Si vous devez concevoir une véritable application mobile basée sur ce comparatif :
1. **Transformation en PWA Mobile (React / Vue ou Svelte)** :
   - Découper `Leclerc_Comparatif.html` en une Progressive Web App installable sur terminaux Android Zebra / Honeywell.
2. **Scan Code-Barres Matériel & Caméra** :
   - Intégrer l'API DataWedge (sur terminaux Zebra sous Android) via intents JavaScript, avec fallback caméra via `@zxing/library` pour les smartphones standard.
3. **Architecture Backend & Mode Hors-Ligne** :
   - Définir une API REST / GraphQL connectée à l'ERP magasin (ex: SAP, Infomil ou Gold) avec base de données locale IndexedDB pour assurer la saisie même dans les zones blanches en chambre froide ou réserve sous-sol.
