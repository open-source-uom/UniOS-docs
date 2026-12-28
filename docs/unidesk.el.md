<p align="center">
  <img src="../../img/uni-desk.png" alt="Λογότυπο UniDesk" width="200">
</p>

# UniDesk

Το UniDesk είναι η εφαρμογή υποδοχής του UniOS, της διανομής Linux που φτιάχνουμε για τους φοιτητές και το προσωπικό όλων των ελληνικών πανεπιστημίων. Είναι ένα φιλικό σημείο εκκίνησης για όποιον μπαίνει στο σύστημα, με γρήγορη πρόσβαση σε πληροφορίες για το project, χρήσιμους συνδέσμους και τους ανθρώπους πίσω από αυτό.

## Τι κάνει

Ανοίγοντας το UniDesk βλέπεις μια απλή οθόνη με δύο στήλες. Αριστερά είναι οι εισαγωγικές σελίδες, όπως Features, Links και FAQ. Δεξιά είναι οι σελίδες για την κοινότητα, όπως Source Code, Contribute και Credits. Κάθε κουμπί σε πάει στη δική του σελίδα και το κουμπί επιστροφής σε φέρνει πάντα στην αρχική.

## Εγκατάσταση στο UniOS

Το UniDesk υπάρχει στο `unios-repo` ως πακέτο `unidesk`:

```bash
sudo pacman -S unidesk
```

## Απαιτήσεις

Python 3.10 ή νεότερη και PyQt6.

```
pip install -r requirements.txt
```

## Εκτέλεση

Φτιάξε ένα virtual environment και εγκατάστησε το πακέτο:

```bash
python3 -m venv .venv
source .venv/bin/activate  # Σε Windows: .venv\Scripts\activate
pip install -e .
```

Μετά τρέξε:

```bash
unidesk
```

## Δομή του project

```
src/unidesk/
    main.py                   σημείο εκκίνησης
    helpers/
        text_data.py          φορτώνει τα παρακάτω κείμενα από τα JSON
        academic_config.py    διαβάζει/γράφει το κοινό ακαδημαϊκό προφίλ
        autostart.py          ρυθμίζει αν το UniDesk ανοίγει στη σύνδεση
    ui/
        main_window.py        κεντρικό παράθυρο και όλη η λογική πλοήγησης
        widgets.py            κοινές βοηθητικές συναρτήσεις για widgets
        pages/                φτιάχνουν κάθε σελίδα (κείμενο, σύνδεσμοι, credits, ακαδημαϊκό προφίλ)
    styles/
        loader.py             φορτώνει τα .qss stylesheets και τα assets
        check.svg             εικονίδιο επιλογής για τα checkboxes
        widgets/
            controls.qss      κουμπιά, checkboxes και combo boxes
            labels.qss        στυλ κειμένου για τα labels
            layout.qss        φόντα για παράθυρα, μπάρες, κάρτες και διαχωριστικά
    assets/text_data/
        pages.json            κείμενο για κάθε ενημερωτική σελίδα
        faq.json              ερωτήσεις και απαντήσεις του FAQ
        credits.json          λίστα με τους contributors
        links.json            εξωτερικοί σύνδεσμοι της σελίδας Links
        navigation.json       κείμενα κουμπιών πλοήγησης και σύνδεσμοι του footer
        ui_strings.json       κουμπιά, τίτλοι και άλλα κείμενα του περιβάλλοντος
        academic_institutions.json  γνωστά πανεπιστήμια και τα τμήματά τους
```

Όλα τα κείμενα που βλέπει ο χρήστης βρίσκονται στο `assets/text_data/`. Για να αλλάξεις το περιεχόμενο μιας σελίδας επεξεργάσου το `pages.json`, για να προσθέσεις contributor το `credits.json`. Για αλλαγές στα κείμενα δεν χρειάζεται να πειράξεις Python.

## Ακαδημαϊκό προφίλ

Στο κάτω μέρος της αρχικής οθόνης υπάρχει το κουμπί **Configure UniOS**. Ανοίγει μια σελίδα όπου διαλέγεις πανεπιστήμιο και τμήμα από λίστες, και η επιλογή σου αποθηκεύεται στο `~/.unios/academicConfig.json`. Αυτό το αρχείο το διαβάζουν και άλλες εφαρμογές του UniOS (όπως το UniBackpack), οπότε οι διαθέσιμες επιλογές στο `assets/text_data/academic_institutions.json` πρέπει να συμφωνούν με αυτές των εφαρμογών. Αν το UniBackpack προσθέσει νέα πανεπιστήμια ή τμήματα, πρόσθεσέ τα και εκεί.

## Συνεισφορά

Κάθε συνεισφορά είναι ευπρόσδεκτη. Αν θέλεις να βελτιώσεις το UI, να διορθώσεις ένα τυπογραφικό ή να προσθέσεις μια σελίδα, άνοιξε pull request στο GitHub. Αν βρεις bug, άνοιξε issue. Καμία συνεισφορά δεν είναι πολύ μικρή.

Φτιαγμένο από την Open Source UoM, 2026
