# Guide utilisateur d'ARCHiVES

Version 1.0.3 · macOS 15 ou plus (Apple Silicon) · DESKTOP MAC TOOLKIT

ARCHiVES extrait et crée des archives depuis le Finder. L'appli n'a pas de fenêtre principale : elle fait son travail à côté de vos fichiers, puis se ferme.

## Installation

1. Téléchargez `ARCHiVES-<version>-macOS-arm64.zip` depuis la page [Releases](https://github.com/starbudweiser/ARCHiVES/releases).
2. Décompressez-le et glissez `ARCHiVES.app` dans Applications. L'appli est signée et notarisée par Apple.
3. Lancez-la : la fenêtre Réglages s'ouvre.
4. Cliquez sur « DÉFINIR PAR DÉFAUT » pour que le double-clic ouvre les archives avec ARCHiVES.

Si les commandes manquent dans le menu Services, activez-les dans Réglages Système › Clavier › Raccourcis clavier › Services.

L'interface est en français, anglais, espagnol ou italien selon la langue du Mac, et en anglais sinon.

## Extraire

Double-cliquez sur une archive, ou sélectionnez-en une ou plusieurs puis choisissez clic droit › Services › Extraire ARCHiVE.

Le contenu arrive dans un dossier placé à côté de l'archive. Si ce dossier existe déjà, le nouveau reçoit un numéro (« Photos 2 »).

- Formats : ZIP, RAR, 7z, TAR, GZ, BZ2, XZ, ZST, LZ, LZMA, CAB, CPIO, XAR.
- Archives en plusieurs volumes (`.part1.rar`, `.r00`, `.001`) : ouvrez l'un d'eux, les autres suivent.
- Les fichiers `__MACOSX`, `.DS_Store` et `._*` sont écartés.
- Les archives sont traitées une par une, avec une jauge sur leur icône dans le Finder.

### Archive protégée

Pour un ZIP, un 7z ou un RAR protégé, ARCHiVES demande le mot de passe, puis le redemande s'il est faux.

![Demande de mot de passe](img/password-fr.png)

## Compresser

1. Sélectionnez des fichiers ou des dossiers dans le Finder.
2. Choisissez clic droit › Services › Créer une ARCHiVE.

L'archive utilise le format et le niveau choisis dans les réglages. Un fichier ou un dossier seul donne son nom à l'archive ; plusieurs éléments donnent `Archive.zip` ou `Archive.7z`. Une archive existante n'est pas remplacée.

### Avec un mot de passe

Choisissez « Créer une ARCHiVE protégée… », puis le format et le mot de passe, saisi deux fois. Le contenu est chiffré en AES-256. En 7z, les noms de fichiers sont chiffrés aussi ; en ZIP, ils restent lisibles. Un mot de passe oublié ne peut pas être retrouvé. La création de RAR n'est pas possible (format propriétaire).

![Création d'une archive protégée](img/create-fr.png)

## Progression

Quand un travail dure, une petite fenêtre indique le fichier, le rang dans la file et le pourcentage. Elle ne prend pas le focus. « ANNULER » arrête le travail en cours. Les erreurs sont affichées à la fin.

![Fenêtre de progression](img/progress-fr.png)

## Réglages

Lancez ARCHiVES sans fichier pour les ouvrir.

![Fenêtre Réglages](img/settings-fr.png)

| Option | Effet |
| --- | --- |
| Mettre l'archive à la corbeille | Après l'extraction, tous volumes compris. Décoché au départ. |
| Simplifier le nom du dossier | Retire les étiquettes entre crochets ou parenthèses, les longs identifiants numériques de fin et les `_` ou points superflus. Coché au départ. |
| Longueur maximale du nom | De 15 à 80 caractères, 40 au départ. |
| Ne pas doubler le dossier | Si l'archive ne contient qu'un dossier, pas de second niveau. Coché au départ. |
| Afficher dans le Finder | Sélectionne le dossier extrait. Décoché au départ. |
| Format par défaut | ZIP (au départ) ou 7z. |
| Niveau de compression | Aucune, Rapide, Normale (au départ), Maximale. |
| Mises à jour | Case cochée : recherche au plus une fois par jour, puis installation automatique et relance ; si vous n'étiez pas sur l'appli, elle ne prend pas le focus. Pendant une extraction ou une compression, rien n'est installé et la mise à jour vous est proposée. « RECHERCHER MAINTENANT » lance la recherche à la demande. |

## Licence et soutien

Licence MIT, en l'état et sans garantie. ARCHiVES s'inspire de The Unarchiver, sans lien avec ses auteurs, et utilise libarchive et 7-Zip. Soutien facultatif : [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
