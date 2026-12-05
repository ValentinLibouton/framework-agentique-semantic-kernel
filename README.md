# framework-agentique-semantic-kernel
Projet informatique pour mon mémoire sur les frameworks agentiques dans le développement logiciel.
Implémentation du framework agentique Microsoft Semantic Kernel. Ici je le teste sur des outils de requêtes Xquery sur des fichiers XML.
Cette première version requiert de lancer manuellement `server_basex.py` avant l'exécution de `main.py`. Les versions ultérieures seront mieux réimplémentées.


# Dépendances
```shell
sudo apt install -y basex
```

```shell
pip install semantic-kernel[mcp]
pip install mistralai
```

# Exemple d'échanges avec Microsoft Semantic Kernel
## Question 1
Welcome to the chat bot!
  Type 'exit' to exit.

User:> liste moi les xml

Mosscap:> Voici la liste des fichiers XML disponibles dans la base :

- athletes.xml
- books.xml
- courses.xml
- films.xml
- fruits.xml
- listedes_.xml
- parts.xml
- personnes.xml
- plantes.xml
- recette1.xml
- recette2.xml

Sur quel fichier souhaitez-vous effectuer une opération ou une requête ?

## Question 2
User:> donne moi la structure de plantes.xml

Mosscap:> Voici la structure du fichier **plantes.xml** :

```
CATALOG
├── PLANT
    ├── COMMON
    ├── BOTANICAL
    ├── ZONE
    ├── LIGHT
    ├── PRICE
    └── AVAILABILITY
```

Si vous souhaitez explorer davantage ce fichier (par exemple, compter le nombre de plantes, extraire des valeurs spécifiques ou exécuter une requête XQuery), faites-le-moi savoir !

## Question 3
User:> donne moi le nombre de plantes

Mosscap:> Le fichier **plantes.xml** contient **36 plantes**. 🌱

Si vous souhaitez obtenir plus d'informations ou effectuer une autre opération, n'hésitez pas à me le demander !

## Question 4
User:> plantes.xml est il un xml valide ?

Mosscap:> Oui, le fichier **plantes.xml** est un **XML valide**. Son élément racine est **CATALOG**. ✅

Si vous avez besoin d'autres vérifications ou d'analyses, je suis là pour vous aider !

## Question 5
User:> donne moi les métadonnée de fruits.xml

Mosscap:> Voici les métadonnées du fichier **fruits.xml** :

- **Élément racine** : `VenteDeFruits`
- **Nombre total d'éléments** : 44
- **Nombre total d'attributs** : 32

Si vous souhaitez explorer davantage ce fichier ou effectuer une requête, faites-le-moi savoir ! 🍎🍌

## Question 6
User:> donne moi les valeurs se trouvant dans plantes.xml

Mosscap:> Voici les **valeurs distinctes** présentes dans le fichier **plantes.xml** pour chaque élément (`COMMON`, `BOTANICAL`, `ZONE`, `LIGHT`, `PRICE`, `AVAILABILITY`) :

---

### **1. Valeurs pour `COMMON` (Nom commun de la plante)**
Bloodroot, Columbine, Marsh Marigold, Cowslip, Dutchman's-Breeches, Ginger, Wild, Hepatica, Liverleaf, Jack-In-The-Pulpit, Mayapple, Phlox, Woodland, Phlox, Blue, Spring-Beauty, Trillium, Wake Robin, Violet, Dog-Tooth, Trout Lily, Adder's-Tongue, Anemone, Grecian Windflower, Bee Balm, Bergamot, Black-Eyed Susan, Buttercup, Crowfoot, Butterfly Weed, Cinquefoil, Primrose, Gentian, Blue Gentian, Jacob's Ladder, Greek Valerian, California Poppy, Shooting Star, Snakeroot, Cardinal Flower

---

### **2. Valeurs pour `BOTANICAL` (Nom botanique)**
Sanguinaria canadensis, Aquilegia canadensis, Caltha palustris, Dicentra cucullaria, Asarum canadense, Hepatica americana, Arisaema triphyllum, Podophyllum peltatum, Phlox divaricata, Claytonia Virginica, Trillium grandiflorum, Erythronium americanum, Anemone blanda, Monarda didyma, Rudbeckia hirta, Ranunculus, Asclepias tuberosa, Potentilla, Oenothera, Gentiana, Polemonium caeruleum, Eschscholzia californica, Dodecatheon, Cimicifuga, Lobelia cardinalis

---

### **3. Valeurs pour `ZONE` (Zone de rusticité)**
2, 3, 3 - 5, 4, 5, 6, 7, Annual

---
### **4. Valeurs pour `LIGHT` (Exposition lumineuse)**
Mostly Shady, Mostly Sunny, Shade, Sun or Shade, Sunny

---
### **5. Valeurs pour `PRICE` (Prix)**
2.44, 2.57, 2.78, 2.80, 2.98, 3.02, 3.20, 3.23, 3.90, 3.99, 4.36, 4.45, 4.59, 5.59, 5.63, 6.44, 6.56, 6.59, 6.81, 6.94, 7.06, 7.16, 7.81, 7.89, 8.56, 8.60, 8.86, 9.03, 9.04, 9.16, 9.26, 9.34, 9.37, 9.58, 9.80, 9.90

---
### **6. Valeurs pour `AVAILABILITY` (Disponibilité)**
010299, 012099, 012299, 012699, 013099, 020199, 021699, 022199, 022299, 030699, 031599, 032499, 032799, 040399, 041399, 041899, 042799, 042999, 050299, 050399, 051399, 051799, 051899, 052599, 060599, 061099, 061899, 063099, 071099, 071199, 071499, 122698

---
Si vous souhaitez une analyse plus spécifique ou une requête particulière, n'hésitez pas à me le demander ! 🌿

## Question 7
User:> combiens d'éléments LIGHT y a t'il dans plantes.xml ?

Mosscap:> Il y a **36 éléments `LIGHT`** dans le fichier **plantes.xml**. 🌞🌿

Si vous avez besoin d'autres informations, je suis à votre disposition !
