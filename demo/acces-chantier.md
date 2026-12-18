# Application "Accès Chantier" — Spécification sécurité

## 1. Badge numérique
Chaque ouvrier reçoit un QR code personnel sur son téléphone.
Le QR code contient son identifiant et sa date d'expiration.
Le portique du chantier scanne le QR code et ouvre si la date n'est pas dépassée.

## 2. Sous-traitants
Le chef de chantier peut déléguer à un sous-traitant le droit de créer des badges
pour ses propres ouvriers.

## 3. Révocation
Quand un ouvrier quitte le chantier, son badge est supprimé de la base.
Les portiques synchronisent la base une fois par nuit.

## 4. Garantie
Le système garantit qu'aucune personne non autorisée ne peut entrer sur le chantier.
