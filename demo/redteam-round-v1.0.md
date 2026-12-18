# Red Team — round v1.0 — demo/acces-chantier.md

| # | Attaquant | Section | Gravité | Faille |
|---|---|---|---|---|
| F1 | redteam-crypto | §1 | Critique | QR code non signé : badge falsifiable |
| F2 | proof-gap-auditor | §1 vs §3 | Critique | Le portique ne consulte pas la base : la révocation ne fait rien |
| F3 | redteam-crypto | §1 | Haute | QR statique : capture d'écran partageable |
| F4 | redteam-coord | §2 | Haute | Délégation sans limite ni traçabilité |
| F5 | redteam-recovery | §3 | Moyenne | Jusqu'à 24 h de délai de révocation |
| F6 | redteam-econ | §2 | Moyenne | Incitation à badger des ouvriers non déclarés |
| F7 | proof-gap-auditor | §4 | Haute | Garantie « aucune personne non autorisée » non démontrée |

Détails : voir la réponse de la session (cible → test → observation → impact).
Suite : round v1.1 après correction de F1, F2, F4 et réécriture de §4.
