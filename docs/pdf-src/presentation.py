"""ARCHiVES, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Ouvrir et créer des archives sur Mac depuis le Finder.",
         "Open and create archives on your Mac from the Finder."))
d.toc()

d.opener("1", ("Pourquoi ARCHiVES", "Why ARCHiVES"),
         ("Ouvrir une archive ne devrait demander qu'un double-clic. ARCHiVES extrait à côté du fichier, puis se ferme.",
          "Opening an archive should take one double-click. ARCHiVES extracts next to the file, then quits."),
         "why.jpg", ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Ce que fait ARCHiVES", "What ARCHiVES does")) +
      cards([("Extraction au double-clic", "ZIP, RAR, 7z, TAR, GZ, BZ2, XZ et d'autres. Le contenu arrive dans un dossier qui porte le nom de l'archive.",
              "Double-click to extract", "ZIP, RAR, 7z, TAR, GZ, BZ2, XZ and more. The content lands in a folder named after the archive."),
             ("Création par les Services", "Clic droit, menu Services : une archive ZIP ou 7z des fichiers choisis, posée à côté d'eux.",
              "Create from Services", "Right-click, Services menu: a ZIP or 7z archive of the selected files, placed next to them."),
             ("Mots de passe", "Extraction des ZIP, 7z et RAR protégés. Création de ZIP et de 7z chiffrés en AES-256.",
              "Passwords", "Extracts protected ZIP, 7z and RAR files. Creates ZIP and 7z archives encrypted with AES-256."),
             ("Discrète", "Pas d'icône dans le Dock pendant un travail. La fenêtre de progression ne s'affiche que si c'est long et ne prend pas le focus.",
              "Quiet", "No Dock icon while it works. The progress window only shows up for long jobs and does not take focus.")]),
      ("Présentation", "Overview"))

d.opener("2", ("Comment ça marche", "How it works"),
         ("Trois gestes dans le Finder, sans fenêtre principale à gérer.",
          "Three gestures in the Finder, with no main window to manage."),
         "how.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("Du clic au dossier", "From click to folder")) +
      steps([("<b>Extraire.</b> Double-cliquez sur une archive, ou clic droit › Services › Extraire ARCHiVE.",
              "<b>Extract.</b> Double-click an archive, or right-click › Services › Extract ARCHiVE."),
             ("<b>Compresser.</b> Sélectionnez des fichiers, puis Services › Créer une ARCHiVE.",
              "<b>Compress.</b> Select files, then Services › Create an ARCHiVE."),
             ("<b>Protéger.</b> Services › Créer une ARCHiVE protégée…, choisissez le format et le mot de passe.",
              "<b>Protect.</b> Services › Create a protected ARCHiVE…, then pick a format and a password.")]) +
      shot("progress", ("La fenêtre de progression, avec le bouton d'annulation.", "The progress window, with its cancel button."), width="92mm"),
      ("Fonctionnement", "How it works"))

d.add(title(("Réglages", "Settings"), ("Une seule fenêtre", "A single window")) +
      shot("settings", ("Extraction, intégration au Finder, compression et mises à jour. La fenêtre s'ouvre quand vous lancez l'appli sans fichier.",
                        "Extraction, Finder integration, compression and updates. The window opens when you launch the app without a file.")),
      ("Réglages", "Settings"))

d.opener("3", ("En bref", "At a glance"),
         ("La fiche technique et les limites.", "Specs and limits."),
         "brief.jpg", ("En bref", "At a glance"))

d.add(title(("En bref", "At a glance"), ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "1.0.3 · licence MIT"], ["Version", "1.0.3 · MIT license"]),
             (["Système", "macOS 15 ou plus · Apple Silicon"], ["System", "macOS 15 or later · Apple Silicon"]),
             (["Langues", "français, anglais, espagnol, italien"], ["Languages", "French, English, Spanish, Italian"]),
             (["Moteurs", "libarchive du système et 7zz (7-Zip) embarqué"], ["Engines", "the system libarchive and a bundled 7zz (7-Zip)"]),
             (["Apparence", "thème sombre"], ["Appearance", "dark theme"])]) +
      h3(("Ce qu'ARCHiVES ne fait pas", "What ARCHiVES does not do")) +
      bullets([("Elle ne crée pas d'archive RAR, un format propriétaire.", "It does not create RAR archives, a proprietary format."),
               ("Elle n'écrase aucun dossier ni aucune archive : un numéro est ajouté au nom.", "It never overwrites a folder or an archive: a number is added to the name."),
               ("Elle n'est pas liée aux auteurs de The Unarchiver, dont elle s'inspire.", "It has no link to the authors of The Unarchiver, which inspired it.")]),
      ("En bref", "At a glance"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("ARCHiVES fait partie du DESKTOP MAC TOOLKIT.", "ARCHiVES is part of the DESKTOP MAC TOOLKIT.") +
      text(["ARCHiVES est publié sous <b>licence MIT</b>, en l'état et sans garantie. Le code source est sur <b>github.com/starbudweiser/ARCHiVES</b>."],
           ["ARCHiVES is released under the <b>MIT license</b>, as is and without warranty. The source code is at <b>github.com/starbudweiser/ARCHiVES</b>."], tags=True) +
      note(("<b>Soutenir le projet</b> (facultatif, sans contrepartie) : github.com/sponsors/starbudweiser.",
            "<b>Support the project</b> (optional, no reward expected): github.com/sponsors/starbudweiser.")) +
      stats([("4", ("langues", "languages")), ("2", ("formats de création", "formats you can create")), ("3", ("commandes dans Services", "Services commands"))]),
      ("Licence", "License"))
