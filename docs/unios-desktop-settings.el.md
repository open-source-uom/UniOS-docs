<p align="center">
  <img src="../../img/favicon.ico" alt="Λογότυπο UniOS" width="200">
</p>

# unios-desktop-settings

Το unios-desktop-settings είναι το πακέτο που δίνει στο UniOS την εμφάνισή του στο KDE Plasma. Φέρνει τα wallpapers και το λογότυπο του UniOS, ορίζει το Breeze Dark ως προεπιλεγμένο θέμα και τον Firefox ως προεπιλεγμένο browser, βάζει τη δική μας ρύθμιση πρώτης σύνδεσης στη θέση του Plasma Welcome Center και το λογότυπο του UniOS στο μενού εφαρμογών.

Δεν έχει δικό του κώδικα για build. Τα αρχεία ρυθμίσεων βρίσκονται στο `files/`, στις ίδιες διαδρομές όπου εγκαθίστανται, και το `PKGBUILD` τα αντιγράφει στη θέση τους μαζί με τα wallpapers και το λογότυπο.

## Πώς δουλεύει

1. Στην εγκατάσταση, κάθε wallpaper μπαίνει στον δικό του φάκελο στο `/usr/share/wallpapers/`, οπότε στις επιλογές wallpaper του Plasma εμφανίζονται τα **UniOS**, **UniOS Patterns** και **UniOS Dense Patterns**. Το λογότυπο εγκαθίσταται ως εικονίδιο `unios` και `distributor-logo`.
2. Οι προεπιλογές για όλο το σύστημα στο `/etc/xdg` ορίζουν το Breeze Dark ως εμφάνιση, χρωματικό σχήμα, θέμα εικονιδίων και θέμα Plasma, και τον Firefox ως προεπιλεγμένο browser.
3. Το Plasma Welcome Center κλείνει με απενεργοποίηση του kded module που το ανοίγει. Αν παρ' όλα αυτά φορτωθεί, το `plasma-welcomerc` του λέει ότι δεν είναι η πρώτη εκτέλεση και ότι δεν πρέπει να δείξει τη σελίδα ενημέρωσης.
4. Στην πρώτη σύνδεση ενός χρήστη, το autostart script `unios-plasma-setup.sh` περιμένει να ξεκινήσει το Plasma, βάζει το wallpaper **UniOS** σε κάθε επιφάνεια εργασίας και το λογότυπο του UniOS ως εικονίδιο του μενού εφαρμογών σε κάθε panel. Μετά δεν ξανατρέχει, οπότε ο χρήστης μπορεί να τα αλλάξει και τα δύο.
5. Ο Firefox ξεκινάει με τις δικές μας συντομεύσεις στη σελίδα νέας καρτέλας: [UniOS](https://unios-project.eu), [Docs](https://docs.unios-project.eu), [UniMate](https://unimate.unios-project.eu) και [Discord](https://discord.gg/QA9AxTdppX). Είναι απλά προεπιλογή, οπότε ο χρήστης μπορεί να τις αλλάξει ή να τις αφαιρέσει.

Όλα όσα γίνονται στα βήματα 2 και 3 είναι προεπιλογές για όλο το σύστημα, οπότε ισχύουν στο live session και για κάθε χρήστη, νέο ή παλιό, εκτός αν έχει αλλάξει ο ίδιος τη ρύθμιση στο `~/.config` του. Αυτά τα αρχεία είναι και στο array `backup`: αν επεξεργαστείς κάποιο, οι αναβαθμίσεις δεν πειράζουν το δικό σου και βάζουν το νέο δίπλα του ως `.pacnew`.

## Εγκατάσταση

### Ως χρήστης

**Στο UniOS**, το unios-desktop-settings είναι προεγκατεστημένο. Αν το έχεις αφαιρέσει, εγκατάστησέ το ξανά από το `unios-repo`:

```bash
sudo pacman -S unios-desktop-settings
```

**Σε άλλες διανομές βασισμένες στο Arch** με KDE Plasma, χτίσε το πακέτο από το `PKGBUILD` του repository:

```bash
git clone https://github.com/open-source-uom/unios-desktop-settings.git
cd unios-desktop-settings
makepkg -si
```

Μετά αποσυνδέσου και συνδέσου ξανά, για να τρέξει το script ρύθμισης.

### Ως developer

Χρειάζεσαι μόνο το `base-devel` και ένα KDE Plasma session για να δοκιμάσεις το αποτέλεσμα:

```bash
sudo pacman -S base-devel
```

Το `PKGBUILD` χτίζει από το checkout, οπότε τρέξε το `makepkg` από τη ρίζα του repository. Χτίσε το πακέτο χωρίς να το εγκαταστήσεις και δες τι θα εγκαθιστούσε:

```bash
makepkg -f
tar -tf unios-desktop-settings-*.pkg.tar.zst
```

Όταν είσαι ευχαριστημένος με το αποτέλεσμα, εγκατάστησέ το με `makepkg -si` και συνδέσου ξανά. Το script ρύθμισης τρέχει μόνο μία φορά ανά χρήστη, οπότε αν έχεις ήδη συνδεθεί με το πακέτο εγκατεστημένο, σβήσε πρώτα το `~/.local/state/unios/plasma-setup.done`.

Κάθε push και pull request στο `main` χτίζεται και σε ένα Arch container στο GitHub Actions. Εκεί τρέχει το `shellcheck` στο script ρύθμισης, το `desktop-file-validate` στο αρχείο autostart και το `jq` στα `metadata.json` των wallpapers, και μετά χτίζεται το πακέτο με `makepkg`. Τελευταίο τρέχει το `namcap`, αλλά μόνο ενημερωτικά: επισημαίνει εξαρτήσεις που δεν βλέπει να χρησιμοποιούνται, όπως το `qt6-tools` για το `qdbus6`.

Για να το χτίσεις για το `unios-repo`, ανέβασε το `pkgrel` και ακολούθησε τη διαδικασία του `pkgbuilder` στα docs για τον [build server μας](build.unios-project.eu.md).

## Δομή του project

```
unios-desktop-settings/
├── PKGBUILD                  η συνταγή του πακέτου
├── files/                    εγκαθίστανται στην ίδια διαδρομή στο σύστημα
│   ├── etc/xdg/
│   │   ├── autostart/
│   │   │   └── unios-plasma-setup.desktop
│   │   ├── kded5rc
│   │   ├── kdeglobals
│   │   ├── mimeapps.list
│   │   ├── plasma-welcomerc
│   │   └── plasmarc
│   └── usr/lib/
│       ├── firefox/browser/defaults/preferences/
│       │   └── unios.js
│       └── unios/
│           └── unios-plasma-setup.sh
├── resources/
│   ├── logos/
│   │   └── unios.png         το λογότυπο του UniOS
│   └── wallpapers/           ένα πακέτο wallpaper του KDE ανά φάκελο
│       ├── UniOS/            το wallpaper που μπαίνει στην πρώτη σύνδεση
│       │   ├── metadata.json
│       │   └── contents/images/3840x2160.jpg
│       ├── UniOS-Dense-Patterns/
│       └── UniOS-Patterns/
└── .github/workflows/
    └── build.yml             ελέγχει και χτίζει το πακέτο
```

### Αρχεία που εγκαθιστά το πακέτο

| Διαδρομή | Τι είναι |
| --- | --- |
| `/usr/share/wallpapers/UniOS/` | το wallpaper **UniOS**, που μπαίνει στην πρώτη σύνδεση |
| `/usr/share/wallpapers/UniOS-Patterns/` | το wallpaper **UniOS Patterns** |
| `/usr/share/wallpapers/UniOS-Dense-Patterns/` | το wallpaper **UniOS Dense Patterns** |
| `/usr/share/pixmaps/unios.png` | το λογότυπο του UniOS |
| `/usr/share/icons/hicolor/256x256/apps/` | το λογότυπο ως `unios` και `distributor-logo` |
| `/etc/xdg/kdeglobals` | εμφάνιση, χρωματικό σχήμα και εικονίδια Breeze Dark, ο Firefox ως browser |
| `/etc/xdg/plasmarc` | το θέμα Plasma Breeze Dark |
| `/etc/xdg/mimeapps.list` | ο Firefox ως προεπιλογή για συνδέσμους web |
| `/usr/lib/firefox/browser/defaults/preferences/unios.js` | οι συντομεύσεις μας στη σελίδα νέας καρτέλας του Firefox |
| `/etc/xdg/kded5rc` | εμποδίζει τη φόρτωση του kded module του Welcome Center |
| `/etc/xdg/plasma-welcomerc` | λέει στο Welcome Center ότι δεν έχει κάτι να δείξει, αν τυχόν ανοίξει |
| `/usr/lib/unios/unios-plasma-setup.sh` | το script ρύθμισης της πρώτης σύνδεσης |
| `/etc/xdg/autostart/unios-plasma-setup.desktop` | τρέχει το script όταν ένας χρήστης συνδέεται στο Plasma |

Για παράδειγμα, το `/etc/xdg/kdeglobals` είναι έτσι:

```ini
[KDE]
LookAndFeelPackage=org.kde.breezedark.desktop

[General]
ColorScheme=BreezeDark
BrowserApplication=firefox.desktop

[Icons]
Theme=breeze-dark
```

### Οι συντομεύσεις του Firefox

Το `unios.js` ορίζει την προεπιλεγμένη τιμή του `browser.newtabpage.pinned`, δηλαδή τη λίστα με τις καρφιτσωμένες συντομεύσεις. Για να προσθέσεις ή να αλλάξεις κάποια, επεξεργάσου τα ζευγάρια `url` και `label`. Δεν είναι policy του Firefox, οπότε δεν εμφανίζεται το "managed by your organization". Όσοι έχουν ήδη καρφιτσώσει ή αφαιρέσει συντομεύσεις κρατάνε τη δική τους λίστα.

### Το script ρύθμισης

Το `unios-plasma-setup.sh` μιλάει με το `plasmashell` μέσω του `qdbus6` (ή του `qdbus`, αν υπάρχει μόνο αυτό). Προσπαθεί για έως 15 δευτερόλεπτα μέχρι να απαντήσει το Plasma και μετά τρέχει ένα Plasma script που:

* βάζει το πακέτο wallpaper **UniOS**, `/usr/share/wallpapers/UniOS/`, σε κάθε επιφάνεια εργασίας
* βρίσκει κάθε widget Kickoff ή Kicker σε κάθε panel και βάζει το `/usr/share/pixmaps/unios.png` ως εικονίδιό του

Μόλις το τρέξει το Plasma, το script αφήνει πίσω του το `~/.local/state/unios/plasma-setup.done`. Σε κάθε επόμενη σύνδεση βρίσκει το αρχείο και τερματίζει αμέσως, οπότε το wallpaper και το εικονίδιο που διάλεξε ο χρήστης μένουν. Αν το Plasma δεν απαντήσει, δεν γράφεται τίποτα και το script ξαναδοκιμάζει στην επόμενη σύνδεση. Σβήσε το αρχείο για να ξανατρέξει.

Τρέχει μόνο σε Plasma sessions, στη φάση 2 του autostart, αφού φορτώσουν η επιφάνεια εργασίας και τα panels, και δεν γράφει πουθενά εκτός από τις ρυθμίσεις του ίδιου του Plasma και αυτό το αρχείο.

## Προσθήκη wallpaper

Κάθε φάκελος στο `resources/wallpapers/` είναι ένα ξεχωριστό πακέτο wallpaper του KDE και εγκαθίσταται στο `/usr/share/wallpapers/` με το ίδιο όνομα.

1. Φτιάξε έναν νέο φάκελο στο `resources/wallpapers/`.
2. Αντίγραψε το `metadata.json` από κάποιον άλλο και βάλε στο `Id` το όνομα του φακέλου και στο `Name` αυτό που θέλεις να φαίνεται στις επιλογές wallpaper.
3. Βάλε την εικόνα στο `contents/images/` του φακέλου, με όνομα την ανάλυσή της, π.χ. `3840x2160.jpg`. Το Plasma διαλέγει την εικόνα από αυτό το όνομα και αγνοεί αρχεία που λέγονται αλλιώς.
4. Ανέβασε το `pkgrel` στο `PKGBUILD` (ή το `pkgver`, και γύρνα το `pkgrel` στο `1`) για να πάρουν οι χρήστες την ενημέρωση.

Για να αλλάξεις το wallpaper που μπαίνει στην πρώτη σύνδεση, αντικατάστησε την εικόνα στο `resources/wallpapers/UniOS/contents/images/`, αφού το script ρύθμισης δείχνει στο πακέτο `UniOS`.

## Αλλαγή λογότυπου

Αντικατάστησε το `resources/logos/unios.png`. Εγκαθίσταται ως `/usr/share/pixmaps/unios.png`, που το script ρύθμισης βάζει στο μενού εφαρμογών, και ως εικονίδιο `unios` και `distributor-logo`.

## Πρόσφατες αλλαγές

* Οι σύνδεσμοί μας προστέθηκαν στις συντομεύσεις νέας καρτέλας του Firefox στο [#14](https://github.com/open-source-uom/unios-desktop-settings/pull/14).
* Έγινε refactor στο πακετάρισμα στο [#13](https://github.com/open-source-uom/unios-desktop-settings/pull/13):
    * Τα αρχεία ρυθμίσεων και το script ρύθμισης βγήκαν από το `PKGBUILD` και μπήκαν στο `files/`, και το `PKGBUILD` χτίζει κατευθείαν από το checkout.
    * Κάθε wallpaper είναι πλέον ξεχωριστό πακέτο wallpaper του KDE, με όνομα εικόνας την ανάλυσή της, γιατί έτσι τη βρίσκει το Plasma. Πριν ήταν όλα σε ένα πακέτο χωρίς εικόνα που να μπορεί να χρησιμοποιήσει το Plasma, οπότε δεν μπορούσες να διαλέξεις τα patterns. Επίσης μίκρυναν από 8001x4501 σε 3840x2160, με τα ίδια χρώματα.
    * Το script ρύθμισης τρέχει μία φορά ανά χρήστη και όχι σε κάθε σύνδεση, οπότε οι χρήστες μπορούν να αλλάξουν το wallpaper και το εικονίδιο του μενού και να τα κρατήσουν. Επίσης τρέχει πλέον μόνο σε Plasma.
    * Το λογότυπο δεν εγκαθίσταται πια ως wallpaper ούτε ως εικονίδιο `start-here-kde`, αφού το Breeze Dark έχει δικό του.
    * Στις εξαρτήσεις προστέθηκαν τα `qt6-tools` (για το `qdbus6`) και `hicolor-icon-theme`, και στις προαιρετικές το `firefox`.
    * Τα αρχεία ρυθμίσεων του `/etc/xdg` είναι στο array `backup`, οπότε οι τοπικές αλλαγές επιβιώνουν από τις αναβαθμίσεις.
    * Το `publish_to_PPA.yml`, που δεν μπορούσε να χτίσει τίποτα χωρίς το `debian/`, αντικαταστάθηκε από ένα CI build σε Arch.
* Ο Firefox είναι ο προεπιλεγμένος browser.
* Το Plasma Welcome Center κλείνει μέσω του kded module του και όχι μέσω του `/etc/skel`, οπότε είναι κλειστό και στο live session και για τους υπάρχοντες χρήστες.
* Το UniOS πέρασε στο Arch, οπότε το πακετάρισμα για Debian και το Launchpad PPA αντικαταστάθηκαν από ένα `PKGBUILD`, και τα wallpapers και το λογότυπο μεταφέρθηκαν στο `resources/`.

## Contributors

Συντηρείται από την [Open Source UoM](https://github.com/open-source-uom), με συνεισφορές από:

<a href="https://github.com/open-source-uom/unios-desktop-settings/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=open-source-uom/unios-desktop-settings" />
</a>

Το unios-desktop-settings είναι μέρος του [UniOS project](https://unios-project.eu). Ο πηγαίος κώδικας βρίσκεται στο [GitHub](https://github.com/open-source-uom/unios-desktop-settings) και οι αλλαγές ακολουθούν τη [Γενική ροή ανάπτυξης](generalworkflow.md).
