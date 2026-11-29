# Plan d'aménagement — jardin familial ~320 m²

Plan de principe pour un jardin familial de 320 m² autour d'une maison à 3 corps,
avec dépendance, sur la base du plan de levé et de la vue aérienne fournis.

![Plan d'aménagement](plan-amenagement-320m2.png)

## Zones

| Zone | Surface |
|---|---|
| Maison (3 corps) | ~72 m² au sol |
| Terrasse + voile d'ombrage | ~18 m² |
| Pelouse centrale (jeux) | ~60 m² |
| Coin enfants (balançoire + bac à sable) | ~12 m² |
| Potager (3 planches surélevées + serre) | 8–10 m² |
| Parking gravier stabilisé | ~25 m² |
| Dépendance (atelier / vélos) | ~11 m² |
| Bande de service (citerne, compost, étendoir) | ~10 m² |
| Fruitier palissé + arbre existant conservé | limites |

## Points à confirmer

- Orientation réelle (flèche du Nord) — l'ensoleillement du potager et de la terrasse en dépend.
- Emprise au sol exacte de la maison et de la dépendance.
- Règles locales (PLU/RNU) pour les abris, claustras et plantations en limite.

## Régénération du plan

Le plan est généré par script :

```bash
pip install matplotlib
python3 generate_plan.py
```

Sortie : `plan-amenagement-320m2.png`.
