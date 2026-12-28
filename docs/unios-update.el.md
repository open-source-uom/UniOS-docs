<p align="center">
  <img src="../../img/unios-update.png" alt="Λογότυπο unios-update" width="200">
</p>

# UniOS-Update

## Περιγραφή

Ένα διαδραστικό εργαλείο για το UniOS που σε ειδοποιεί για ενημερώσεις, τις εγκαθιστά και σε βοηθάει με όσα σημαντικά πρέπει να γίνουν πριν και μετά από αυτές.
Έχει εικονίδιο για το system tray, ώστε να ταιριάζει εύκολα με κάθε γραφικό περιβάλλον.
Θα δεις πολλές αναφορές στο Arch Linux, γιατί το UniOS βασίζεται σε αυτό. Το εργαλείο είναι αυτό που χρησιμοποιεί το Arch Linux, με αλλαγές στην εμφάνιση για να ταιριάζει στο λειτουργικό μας.

Το UniOS-Update ακολουθεί τα συνηθισμένα βήματα συντήρησης του συστήματος, όπως [περιγράφονται στο Arch Wiki](https://wiki.archlinux.org/title/System_maintenance).

Δυνατότητες:

- Αυτόματος έλεγχος και λίστα με τις διαθέσιμες ενημερώσεις.
- Έλεγχος για πρόσφατα νέα του Arch Linux (και, αν υπάρχουν, επιλογή να τα δεις).
- Έλεγχος για ορφανά πακέτα (και, αν υπάρχουν, επιλογή να τα αφαιρέσεις).
- Έλεγχος για παλιά και απεγκατεστημένα πακέτα στην cache (και, αν υπάρχουν, επιλογή να τα αφαιρέσεις).
- Έλεγχος για αρχεία pacnew και pacsave (και, αν υπάρχουν, επιλογή να τα επεξεργαστείς).
- Έλεγχος για ενημέρωση του kernel που χρειάζεται επανεκκίνηση (και, αν υπάρχει, επιλογή να την κάνεις).
- Έλεγχος για υπηρεσίες που χρειάζονται επανεκκίνηση μετά την αναβάθμιση (και, αν υπάρχουν, επιλογή να την κάνεις).
- Υποστήριξη για `sudo`, `sudo-rs`, `doas` και `run0`.
- Πλήρες CLI.

Προαιρετική υποστήριξη για:

- Πακέτα Flatpak (μέσω `flatpak`).
- Ειδοποιήσεις στην επιφάνεια εργασίας (μέσω `libnotify`).
- Έλεγχο της ουράς build του ALHP ή για mirrors που έχουν μείνει πίσω (μέσω `alhp-utils`).

## Εγκατάσταση

### Από τον πηγαίο κώδικα

Εγκατάστησε τις απαραίτητες εξαρτήσεις εκτέλεσης:

```bash
sudo pacman -S --needed bash systemd pacman pacman-contrib archlinux-contrib glibc libgcc curl fakeroot htmlq diffutils hicolor-icon-theme glib2 xdg-utils util-linux
```

Προαιρετικές εξαρτήσεις που ίσως θέλεις ή χρειαστείς:

- [flatpak](https://archlinux.org/packages/extra/x86_64/flatpak/): Υποστήριξη πακέτων Flatpak
- [libnotify](https://archlinux.org/packages/extra/x86_64/libnotify/): Ειδοποιήσεις στην επιφάνεια εργασίας για νέες ενημερώσεις (δες <https://wiki.archlinux.org/title/Desktop_notifications>)
- [alhp-utils](https://aur.archlinux.org/packages/alhp-utils): Έλεγχος της ουράς build του ALHP ή για mirrors που έχουν μείνει πίσω
- [vim](https://archlinux.org/packages/extra/x86_64/vim/): Προεπιλεγμένο πρόγραμμα diff για το pacdiff
- [neovim](https://archlinux.org/packages/extra/x86_64/neovim/): Προεπιλεγμένο πρόγραμμα diff για το pacdiff αν `EDITOR=nvim`
- [sudo](https://archlinux.org/packages/core/x86_64/sudo/): Απόκτηση δικαιωμάτων διαχειριστή
- [sudo-rs](https://archlinux.org/packages/extra/x86_64/sudo-rs/): Απόκτηση δικαιωμάτων διαχειριστή
- [opendoas](https://archlinux.org/packages/extra/x86_64/opendoas/): Απόκτηση δικαιωμάτων διαχειριστή

Εγκατάστησε τις εξαρτήσεις για το build και τα tests:

```bash
sudo pacman -S --asdeps make scdoc bats cargo pkgconf
```

Κατέβασε το αρχείο της [τελευταίας σταθερής έκδοσης](https://github.com/Antiz96/arch-update/releases/latest) και αποσυμπίεσέ το (εναλλακτικά, μπορείς να κάνεις clone το repository με `git`).

Για να χτίσεις και να εγκαταστήσεις το `unios-update`, μπες στον φάκελο που αποσυμπίεσες ή έκανες clone και τρέξε:

```bash
make # Προαιρετικά βάλε `WITH_TRAY=false` για να μη χτιστεί το εικονίδιο του system tray
make test
sudo make install # Προαιρετικά βάλε `WITH_TRAY=false` για να μην εγκατασταθεί το εικονίδιο του system tray
```

Μόλις τελειώσει η εγκατάσταση, μπορείς προαιρετικά να καθαρίσεις τον φάκελο από τα αρχεία που δημιουργήθηκαν:

```bash
make clean
```

Για να απεγκαταστήσεις το `unios-update`, μπες στον ίδιο φάκελο και τρέξε:

```bash
sudo make uninstall
```

## Χρήση

Σε υπολογιστές με γραφικό περιβάλλον, αρκεί να ξεκινήσεις [το εικονίδιο του system tray](#tray) και να ενεργοποιήσεις [τους αυτόματους ελέγχους](#auto-checks).
Για μηχανήματα χωρίς οθόνη, το `UniOS-Update` έχει πλήρες CLI.

### Το εικονίδιο του system tray { #tray }

Για να ξεκινήσεις το εικονίδιο και να ανοίγει αυτόματα στην εκκίνηση, τρέξε την παρακάτω εντολή (είναι ο προτεινόμενος τρόπος για τα περισσότερα περιβάλλοντα και χρησιμοποιεί το [XDG Autostart](https://wiki.archlinux.org/title/XDG_Autostart)):

```bash
unios-update --tray --enable
```

Αν το γραφικό σου περιβάλλον δεν υποστηρίζει XDG Autostart, πρόσθεσε την παρακάτω εντολή στον δικό του τρόπο αυτόματης εκκίνησης:

*Η μικρή καθυστέρηση με το `sleep 3` δεν χρειάζεται πάντα, αλλά βοηθάει να αποφύγεις τυχόν [race conditions](https://en.wikipedia.org/wiki/Race_condition) που μπορεί να εμποδίσουν το εικονίδιο να ξεκινήσει. Γι' αυτό προτείνεται για σιγουριά (με το XDG Autostart / `unios-update --tray --enable` η καθυστέρηση υπάρχει ήδη).*

```bash
sleep 3 && unios-update --tray
```

Το εικονίδιο αλλάζει ανάλογα με την κατάσταση του συστήματός σου (ενημερωμένο ή με διαθέσιμες ενημερώσεις). Όταν το πατήσεις, ανοίγει το `unios-update` σε παράθυρο τερματικού μέσω του αρχείου [unios-update.desktop](https://github.com/Antiz96/arch-update/blob/main/res/desktop/arch-update.desktop).
Το μενού του δείχνει περισσότερες πληροφορίες (τη λίστα με τις ενημερώσεις που εκκρεμούν, την ώρα του τελευταίου και του επόμενου ελέγχου κ.ά.) και σου επιτρέπει να κάνεις συγκεκριμένες ενέργειες (να τρέξεις το UniOS-Update, να ελέγξεις για ενημερώσεις κ.ά.). Δες τα [στιγμιότυπα](#screenshots) για περισσότερα.

**Σημειώσεις:**

- Το GNOME Shell δεν υποστηρίζει από μόνο του εικονίδια στο system tray. Αν έχεις GNOME, εγκατάστησε την επέκταση ["AppIndicator and KStatusNotifierItem Support"](https://extensions.gnome.org/extension/615/appindicator-support/) για να δουλέψει.

### Οι αυτόματοι έλεγχοι για ενημερώσεις { #auto-checks }

Για να ενεργοποιήσεις τους αυτόματους, περιοδικούς ελέγχους για ενημερώσεις, τρέξε:

```bash
unios-update --check --enable
```

Από προεπιλογή γίνεται έλεγχος **στην εκκίνηση και μετά μία φορά κάθε 6 ώρες**. Μπορείς να το αλλάξεις, δες [αυτή την ενότητα](#check-cycle).

### Στιγμιότυπα { #screenshots }

Μόλις ξεκινήσει, το εικονίδιο εμφανίζεται στο system tray του panel σου.
Στην παρακάτω εικόνα είναι το τρίτο από αριστερά:

![Το εικονίδιο στο system tray](img/tray-icon.png)

Αν υπάρχουν νέες ενημερώσεις, περνώντας το ποντίκι πάνω από το εικονίδιο βλέπεις πόσες είναι. Μπορείς να το πατήσεις και να τρέξεις το UniOS-Update:

![Ειδοποίηση για διαθέσιμες ενημερώσεις](img/updates-available.png)

Με αριστερό κλικ στο εικονίδιο, το `unios-update` τρέχει σε παράθυρο τερματικού:

![Το unios-update στο τερματικό](img/update-window.png)

Από εκεί, άσε το `UniOS-Update` να σε οδηγήσει στα βήματα που χρειάζονται για μια πλήρη και σωστή ενημέρωση του συστήματός σου!

Ορισμένες επιλογές ενεργοποιούνται, απενεργοποιούνται ή αλλάζουν από το αρχείο ρυθμίσεων `unios-update.conf`. Δες τη [σελίδα man του unios-update.conf(5)](https://github.com/open-source-uom/unios-update/blob/main/doc/man/unios-update.conf.5.scd) για λεπτομέρειες.

## Τεκμηρίωση

### unios-update

Δες το `unios-update --help` και τη [σελίδα man του unios-update(1)](https://github.com/open-source-uom/unios-update/blob/main/doc/man/unios-update.1.scd).

### Αρχείο ρυθμίσεων του unios-update

Δες τη [σελίδα man του unios-update.conf(5)](https://github.com/open-source-uom/unios-update/blob/main/doc/man/unios-update.conf.5.scd).

## Συμβουλές και αντιμετώπιση προβλημάτων

### Αλλαγή της συχνότητας ελέγχου { #check-cycle }

Αν ενεργοποίησες [τους αυτόματους ελέγχους](#auto-checks), γίνεται αυτόματα έλεγχος για ενημερώσεις στην εκκίνηση και μετά μία φορά κάθε 6 ώρες.

Για να αλλάξεις τη συχνότητα, τρέξε `systemctl --user edit --full unios-update.timer` και βάλε ό,τι θέλεις στην τιμή `OnUnitActiveSec`.
Για παράδειγμα, αν θέλεις το `UniOS-Update` να ελέγχει κάθε 4 ώρες:

```text
[...]
[Timer]
OnStartupSec=15
OnUnitActiveSec=4h
[...]
```

Οι μονάδες χρόνου είναι `s` για δευτερόλεπτα, `m` για λεπτά, `h` για ώρες, `d` για μέρες...
Δες <https://www.freedesktop.org/software/systemd/man/latest/systemd.time.html#Parsing%20Time%20Spans> για λεπτομέρειες.

Αν θέλεις το `UniOS-Update` να ελέγχει μόνο μία φορά, στην εκκίνηση, σβήσε εντελώς τη γραμμή `OnUnitActiveSec`.

## Συνεισφορά

Μπορείς να συνεισφέρεις [εδώ](https://github.com/open-source-uom/unios-update). Προτείνουμε να ακολουθήσεις τις [οδηγίες συνεισφοράς](https://github.com/Antiz96/arch-update/blob/main/CONTRIBUTING.md) του Arch Linux.

## Άδεια

Το UniOS-Update διανέμεται με την [άδεια GPL-3.0](https://github.com/Antiz96/arch-update/blob/main/LICENSE) (ή οποιαδήποτε νεότερη έκδοσή της).
