"""ARCHiVES, document « Guide d'utilisation » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide d'utilisation", "User Guide"), "cover-guide.jpg")
d.cover(("Installer ARCHiVES, extraire et créer des archives, régler son comportement.",
         "Install ARCHiVES, extract and create archives, and adjust how it behaves."))
d.toc()

# 1
d.opener("1", ("Prise en main", "Getting started"),
         ("Installer l'appli et la relier au Finder.", "Install the app and connect it to the Finder."),
         "start.jpg", ("Démarrer", "Start"))

d.add(title(("Démarrer", "Start"), ("Installation", "Installation")) +
      steps([("Téléchargez <code>ARCHiVES-&lt;version&gt;-macOS-arm64.zip</code> depuis la page Releases de GitHub.",
              "Download <code>ARCHiVES-&lt;version&gt;-macOS-arm64.zip</code> from the GitHub Releases page."),
             ("Décompressez-le et glissez <b>ARCHiVES.app</b> dans Applications. L'appli est signée et notarisée par Apple.",
              "Unzip it and move <b>ARCHiVES.app</b> to Applications. The app is signed and notarized by Apple."),
             ("Lancez ARCHiVES : la fenêtre Réglages s'ouvre.", "Launch ARCHiVES: the Settings window opens."),
             ("Cliquez sur <b>DÉFINIR PAR DÉFAUT</b> pour que le double-clic ouvre les archives avec ARCHiVES.",
              "Click <b>SET AS DEFAULT</b> so that double-clicking an archive opens it with ARCHiVES.")]) +
      note(("Il faut macOS 15 ou plus sur un Mac Apple Silicon. L'interface suit la langue du Mac (français, anglais, espagnol, italien) ; sinon elle est en anglais.",
            "You need macOS 15 or later on an Apple Silicon Mac. The interface follows the Mac's language (French, English, Spanish, Italian) and falls back to English.")) +
      note(("Les commandes manquent dans le menu Services ? Activez-les dans Réglages Système › Clavier › Raccourcis clavier › Services.",
            "Commands missing from the Services menu? Turn them on in System Settings › Keyboard › Keyboard Shortcuts › Services.")),
      ("Démarrer", "Start"))

# 2
d.opener("2", ("Extraire", "Extract"),
         ("Double-clic ou clic droit, et le dossier apparaît à côté de l'archive.",
          "Double-click or right-click, and the folder appears next to the archive."),
         "extract.jpg", ("Extraction", "Extraction"), right=True)

d.add(title(("Extraction", "Extraction"), ("Ouvrir une archive", "Opening an archive")) +
      steps([("Double-cliquez sur l'archive, ou sélectionnez-en une ou plusieurs puis <b>Services › Extraire ARCHiVE</b>.",
              "Double-click the archive, or select one or more and choose <b>Services › Extract ARCHiVE</b>."),
             ("Les archives sont traitées une par une. L'icône de l'archive porte une jauge dans le Finder.",
              "Archives are processed one at a time. The archive's icon shows a progress gauge in the Finder."),
             ("Le dossier est créé à côté. S'il existe déjà, le nouveau reçoit un numéro (« Photos 2 »).",
              "The folder is created alongside. If it already exists, the new one gets a number (“Photos 2”).")]) +
      table((["Cas", "Ce que fait ARCHiVES"], ["Case", "What ARCHiVES does"]),
            [(["Formats", "ZIP, RAR, 7z, TAR, GZ, BZ2, XZ, ZST, LZ, LZMA, CAB, CPIO, XAR"], ["Formats", "ZIP, RAR, 7z, TAR, GZ, BZ2, XZ, ZST, LZ, LZMA, CAB, CPIO, XAR"]),
             (["Plusieurs volumes", "<code>.part1.rar</code>, <code>.r00</code>, <code>.001</code> : ouvrez l'un d'eux, les autres suivent"], ["Split archives", "<code>.part1.rar</code>, <code>.r00</code>, <code>.001</code>: open one, the rest follow"]),
             (["Fichiers parasites", "<code>__MACOSX</code>, <code>.DS_Store</code> et <code>._*</code> sont écartés"], ["Junk files", "<code>__MACOSX</code>, <code>.DS_Store</code> and <code>._*</code> are left out"])]),
      ("Extraction", "Extraction"))

d.add(title(("Extraction", "Extraction"), ("Archive protégée", "Protected archive")) +
      shot("password", ("La demande de mot de passe (ZIP, 7z, RAR).", "The password prompt (ZIP, 7z, RAR)."), width="62mm") +
      bullets([("Un mot de passe erroné est signalé et redemandé.", "A wrong password is reported and asked again."),
               ("Annuler abandonne l'extraction et ne laisse pas de dossier à moitié rempli.", "Cancel stops the extraction and leaves no half-filled folder behind.")]),
      ("Extraction", "Extraction"))

d.add(title(("Progression", "Progress"), ("Suivre et annuler", "Watching and cancelling")) +
      shot("progress", ("Nom du fichier, rang dans la file, pourcentage.", "File name, position in the queue, percentage."), width="92mm") +
      text("La fenêtre apparaît seulement si le travail dure plus d'un instant. Elle flotte sans prendre le focus et peut être déplacée. <b>ANNULER</b> arrête le travail en cours. En cas d'échec, un message s'affiche à la fin de la file. Une fois tout terminé, ARCHiVES se ferme, sauf si vous avez ouvert les réglages.",
           "The window only appears when a job takes more than a moment. It floats without taking focus and can be moved. <b>CANCEL</b> stops the current job. If something fails, a message appears when the queue is done. Once everything is finished, ARCHiVES quits, unless you opened the settings."),
      ("Extraction", "Extraction"))

# 3
d.opener("3", ("Compresser", "Compress"),
         ("Des fichiers sélectionnés à l'archive ZIP ou 7z.", "From selected files to a ZIP or 7z archive."),
         "compress.jpg", ("Compression", "Compression"))

d.add(title(("Compression", "Compression"), ("Créer une archive", "Creating an archive")) +
      steps([("Sélectionnez des fichiers ou des dossiers dans le Finder.", "Select files or folders in the Finder."),
             ("Clic droit › <b>Services › Créer une ARCHiVE</b>.", "Right-click › <b>Services › Create an ARCHiVE</b>."),
             ("L'archive apparaît à côté, au format et au niveau choisis dans les réglages.",
              "The archive appears alongside, using the format and level set in the settings.")]) +
      table((["Sélection", "Nom de l'archive"], ["Selection", "Archive name"]),
            [(["Un fichier", "le nom du fichier sans son extension"], ["One file", "the file name without its extension"]),
             (["Un dossier", "le nom du dossier"], ["One folder", "the folder name"]),
             (["Plusieurs éléments", "<code>Archive.zip</code> ou <code>Archive.7z</code>"], ["Several items", "<code>Archive.zip</code> or <code>Archive.7z</code>"])]) +
      note(("Une archive existante n'est pas remplacée : la nouvelle reçoit un numéro.", "An existing archive is not replaced: the new one gets a number.")),
      ("Compression", "Compression"))

d.add(title(("Compression", "Compression"), ("Archive avec mot de passe", "Password-protected archive")) +
      shot("create", ("Services › Créer une ARCHiVE protégée…", "Services › Create a protected ARCHiVE…"), width="62mm") +
      bullets([("Choisissez ZIP ou 7z, puis saisissez deux fois le mot de passe.", "Choose ZIP or 7z, then type the password twice."),
               ("Le contenu est chiffré en AES-256. En 7z, les noms de fichiers le sont aussi ; en ZIP, ils restent lisibles.",
                "The content is encrypted with AES-256. With 7z, file names are encrypted too; with ZIP, they stay readable."),
               ("ARCHiVES ne peut pas retrouver un mot de passe oublié.", "ARCHiVES cannot recover a forgotten password.")]),
      ("Compression", "Compression"))

# 4
d.chapter("4", ("Réglages", "Settings"))
d.add(title(("Réglages", "Settings"), ("La fenêtre", "The window")) +
      shot_marked("settings", [((3, 15), (3, 15)), ((3, 60), (3, 59)), ((51, 15), (51, 15)), ((51, 52), (51, 53.5))],
                  [("Extraction : ce qui arrive à l'archive et au dossier.", "Extraction: what happens to the archive and the folder."),
                   ("Intégration au Finder : application par défaut et rappel des Services.", "Finder integration: default app and a reminder about Services."),
                   ("Compression : format et niveau.", "Compression: format and level."),
                   ("Mises à jour.", "Updates.")]),
      ("Réglages", "Settings"))

d.add(title(("Réglages", "Settings"), ("Chaque option", "Each option")) +
      table((["Option", "Effet"], ["Option", "Effect"]),
            [(["Corbeille après extraction", "L'archive, tous volumes compris, part à la corbeille. Décoché au départ."], ["Trash after extraction", "The archive, with all its volumes, goes to the Trash. Off by default."]),
             (["Simplifier le nom", "Retire les étiquettes entre crochets ou parenthèses, les longs identifiants numériques de fin et les _ ou points superflus. Coché au départ."], ["Simplify the name", "Removes tags in brackets or parentheses, long trailing numeric IDs and extra _ or dots. On by default."]),
             (["Longueur maximale", "De 15 à 80 caractères, 40 au départ."], ["Maximum length", "15 to 80 characters, 40 by default."]),
             (["Pas de dossier en double", "Si l'archive ne contient qu'un dossier, il n'est pas emboîté dans un second. Coché au départ."], ["No nested folder", "If the archive holds a single folder, it is not wrapped in another one. On by default."]),
             (["Afficher dans le Finder", "Le dossier extrait est sélectionné à la fin. Décoché au départ."], ["Reveal in the Finder", "The extracted folder is selected when done. Off by default."]),
             (["Format par défaut", "ZIP (au départ) ou 7z."], ["Default format", "ZIP (default) or 7z."]),
             (["Niveau", "Aucune, Rapide, Normale (au départ), Maximale."], ["Level", "None, Fast, Normal (default), Maximum."])]),
      ("Réglages", "Settings"))

# 5
d.chapter("5", ("Mises à jour et soutien", "Updates and support"))
d.add(title(("Mises à jour", "Updates"), ("Rester à jour", "Staying up to date")) +
      bullets([("Avec la case des mises à jour cochée, ARCHiVES cherche une nouvelle version sur GitHub au plus une fois par jour, l'installe et se relance. Si vous n'étiez pas sur l'appli, elle ne prend pas le focus.",
                "With the update box ticked, ARCHiVES looks for a new version on GitHub at most once a day, installs it and relaunches. If you were not using the app, it does not take focus."),
               ("Pendant une extraction ou une compression, rien n'est installé : la mise à jour vous est proposée.", "Nothing is installed during an extraction or a compression: the update is offered to you instead."),
               ("<b>RECHERCHER MAINTENANT</b> lance la recherche à la demande.", "<b>CHECK NOW</b> runs the search on demand."),
               ("La signature du téléchargement est vérifiée avant l'installation.", "The download's signature is checked before it is installed.")]) +
      identity("ARCHiVES · DESKTOP MAC TOOLKIT", "ARCHiVES · DESKTOP MAC TOOLKIT") +
      text("Publié sous <b>licence MIT</b>, en l'état et sans garantie. Soutien facultatif : github.com/sponsors/starbudweiser.",
           "Released under the <b>MIT license</b>, as is and without warranty. Optional support: github.com/sponsors/starbudweiser."),
      ("Mises à jour", "Updates"))
