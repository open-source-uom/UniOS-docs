<p align="center">
  <img src="../../img/uni-backpack.png" alt="Λογότυπο UniBackpack" width="200">
</p>

# UniBackpack

Το UniBackpack είναι μια ελαφριά εφαρμογή σε C++ και Qt που αυτοματοποιεί την εγκατάσταση των βασικών προγραμμάτων και εργαλείων ανάπτυξης που χρειάζονται οι φοιτητές. Διαλέγεις πανεπιστήμιο και τμήμα, και η εφαρμογή εντοπίζει αυτόματα τον διαχειριστή πακέτων της διανομής σου (`apt` ή `pacman`) και εγκαθιστά ό,τι χρειάζεται.

## Εγκατάσταση στο UniOS

Το UniBackpack υπάρχει στο `unios-repo` ως πακέτο `unibackpack`:

```bash
sudo pacman -S unibackpack
```

## Προαπαιτούμενα

Πριν κάνεις build το UniBackpack, σιγουρέψου ότι έχεις εγκατεστημένα τα παρακάτω:

* Έναν compiler συμβατό με C++17 (`gcc` ή `clang`)
* CMake (έκδοση 3.10 ή νεότερη)
* Τις βιβλιοθήκες ανάπτυξης του Qt6
* Polkit (`pkexec`) για τα δικαιώματα εγκατάστασης

### Εγκατάσταση των εξαρτήσεων

**Για Arch Linux / Manjaro / EndeavourOS:**

```bash
sudo pacman -S base-devel cmake qt6-base qt6-tools polkit
```
**Για Debian / Ubuntu / Linux Mint:**
```bash
sudo apt install build-essential cmake qt6-base-dev qt6-tools-dev-tools policykit-1
```

## Δομή του project

* `src/` - Αρχεία πηγαίου κώδικα C++ (`.cpp`)
* `include/` - Αρχεία κεφαλίδας C++ (`.hpp`)
* `ui/` - Φόρμες του Qt Designer (`.ui`)
* `resources/lists/` - Αρχεία ρυθμίσεων με τις λίστες προγραμμάτων για κάθε ακαδημαϊκό τμήμα.
* `resources/icons/` - Εικονίδια για κάθε ακαδημαϊκό τμήμα.
