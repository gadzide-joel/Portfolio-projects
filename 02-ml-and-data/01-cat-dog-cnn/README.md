# 01 — Cat and Dog Image Classifier (CNN)

This notebook trains a binary convolutional neural network in Keras to classify cat and dog photos and generate predictions on the test split. It is the first project of the freeCodeCamp [Machine Learning with Python](https://freecodecamp.org/certification/fcc-dc4e99ce-186e-418c-a6d9-724a9a172435/machine-learning-with-python-v7) certification ([PDF certificate](../../CERTIFICATIONS/Certificate%20in%20Machine%20Learning%20with%20Python_FreeCodeCamp_GADZIDE%20Komi%20Jo%C3%ABl.pdf)).

Author: Komi Joël Gadzide — École Polytechnique de Lomé.

## Implementation

- **Notebook:** [`fcc_cat_dog.ipynb`](./fcc_cat_dog.ipynb) (12 cells).
- **Data loading:** Downloads and unzips `cats_and_dogs.zip` from the freeCodeCamp CDN (`!wget`, `!unzip`), using `IMG_HEIGHT = 150`, `IMG_WIDTH = 150`, `batch_size = 128`, and `epochs = 15`.
- **Preprocessing & augmentation:** Uses `ImageDataGenerator(rescale=1./255)` for validation/test and augments training images with `rotation_range=40`, `width_shift_range=0.2`, `height_shift_range=0.2`, `shear_range=0.2`, `zoom_range=0.2`, `horizontal_flip=True`, and `fill_mode='nearest'`.
- **Model:** `Sequential` network with four `Conv2D` + `MaxPooling2D(2, 2)` blocks (`32`, `64`, `128`, `128` filters, kernel size `3`, `relu`), followed by `Flatten()`, `Dropout(0.5)`, `Dense(512, activation='relu')`, and `Dense(1, activation='sigmoid')`, compiled with `optimizer='adam'`, `loss='binary_crossentropy'`, and `metrics=['accuracy']`.
- **Test image loading:** Cell 9 checks test images with `PIL.Image`, filters for `.jpg`/`.jpeg`/`.png`, and note that it also contains a re-download/cleanup block (`!rm -rf cats_and_dogs`, `!wget`, `!unzip -o`) kept from notebook debugging.

## Running and limits

```bash
jupyter notebook 02-ml-and-data/01-cat-dog-cnn/fcc_cat_dog.ipynb
```

Local limit: `tensorflow` is not installed in this environment, and the notebook relies on `!wget`, `!unzip`, and `!rm -rf` shell commands (Linux/Colab-oriented). It was not re-executed locally, and it requires internet access to fetch the dataset. Note also that the `requirements.txt` in [`02-ml-and-data/`](../requirements.txt) covers `tensorflow`, `numpy`, and `matplotlib` but does not list `Pillow` (used in cell 9).

[← Back to 02-ml-and-data](../README.md) · [Portfolio root](../../README.md)

---

## Version française

Ce notebook entraîne un CNN binaire avec Keras pour distinguer des images de chats et de chiens dans le cadre de la certification freeCodeCamp *Machine Learning with Python*.

- Architecture dans [`fcc_cat_dog.ipynb`](./fcc_cat_dog.ipynb) : 4 blocs `Conv2D` (`32`, `64`, `128`, `128`) + `MaxPooling2D(2, 2)`, `Flatten`, `Dropout(0.5)`, `Dense(512, relu)`, `Dense(1, sigmoid)`, optimiseur `adam`, perte `binary_crossentropy`, `epochs = 15`, images `150×150`.
- Augmentation à la volée sur le train via `ImageDataGenerator` (rotation, translation, cisaillement, zoom, flip horizontal).
- Limite locale : `tensorflow` est absent ici et le notebook utilise `!wget`, `!unzip` et `!rm -rf` (format Linux/Colab, téléchargement requis). Il n'a pas été relancé localement.
