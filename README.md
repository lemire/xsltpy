# xsltpy

Un outil simple en ligne de commande pour appliquer une transformation XSLT à un fichier XML.

## Installation

### Prérequis : Python

xsltpy nécessite Python 3.8 ou supérieur.

#### Sous Windows
1. Téléchargez Python depuis le site officiel : [python.org](https://www.python.org/downloads/).
2. Lors de l'installation, cochez l'option "Add Python to PATH" pour rendre Python accessible depuis la ligne de commande.
3. Ouvrez une invite de commande (cmd) ou PowerShell et vérifiez l'installation :
   ```cmd
   python --version
   ```

#### Sous macOS/Linux
Python est généralement préinstallé. Si nécessaire, installez-le via votre gestionnaire de paquets (par exemple, `brew install python` sur macOS ou `apt install python3` sur Ubuntu).

### Installation d'uv

uv est un gestionnaire de paquets Python rapide.

#### Sous Windows
Ouvrez PowerShell en tant qu'administrateur et exécutez :
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```
Ajoutez `uv` à votre PATH si nécessaire (il devrait l'être automatiquement).

#### Sous macOS/Linux
Exécutez dans un terminal :
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Vérifiez l'installation :
```bash
uv --version
```

Clonez ou [téléchargez ce dépôt](https://github.com/lemire/xsltpy/archive/refs/heads/main.zip), puis naviguez vers le répertoire du projet.

## Usage

Pour appliquer une transformation XSLT à un fichier XML, utilisez la commande suivante :

```bash
uv run --with=lxml xsltpy.py <fichier_xml> <fichier_xslt> [fichier_sortie]
```

- `<fichier_xml>` : Chemin vers le fichier XML d'entrée.
- `<fichier_xslt>` : Chemin vers le fichier XSLT.
- `[fichier_sortie]` : (Optionnel) Chemin vers le fichier de sortie. Si omis, la sortie est affichée sur la console.

## Exemples

### Exemple 1 : Sortie sur la console

```bash
uv run --with=lxml xsltpy.py exemple.xml exemple.xslt
```

### Exemple 2 : Sauvegarde dans un fichier

```bash
uv run --with=lxml xsltpy.py exemple.xml exemple.xslt sortie.html
```

## Dépendances

- `lxml` : Bibliothèque pour le traitement XML et XSLT.

`uv` gère automatiquement l'installation de `lxml` lors de l'exécution avec `--with=lxml`.

## Notes

- Assurez-vous que les fichiers XML et XSLT sont valides.
- Le fichier de sortie sera créé ou écrasé si spécifié.
