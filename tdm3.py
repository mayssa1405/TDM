
import os
import easygui
import matplotlib.pyplot as plt
import pydicom
import numpy as np
def ouvrir_dossier():
    chemin_dossier = easygui.diropenbox(title="Sélectionner un dossier")
    if chemin_dossier:
        print("Dossier sélectionné:", chemin_dossier)
        return chemin_dossier
    else:
        print("Aucun dossier sélectionné.")
        return None
def window_image(img, window_center, window_width, intercept, slope, rescale=False):
    img2 = (img * slope + intercept)  
    img1 = img2.copy()  

    img_min = window_center - window_width // 2
    img_max = window_center + window_width // 2

    img1[img1 < img_min] = img_min
    img1[img1 > img_max] = img_max

   
    if rescale:
        img1 = (img1 - img_min) / (img_max - img_min) * 255.0
        img1 = img1.astype(np.uint8)

    return img1, img2


def afficher_images_dicom_interactif(chemin_dossier):
    if not chemin_dossier or not os.path.exists(chemin_dossier):
        print("Dossier invalide ou non sélectionné.")
        return None

    fichiers_dicom = sorted(os.listdir(chemin_dossier))
    nb_images = 0
    images_fenetrees = []
    images_hu = []

    for fichier in fichiers_dicom:
        fichier_path = os.path.join(chemin_dossier, fichier)
        try:
            dicom_data = pydicom.dcmread(fichier_path)

            img = dicom_data.pixel_array
            window_center = dicom_data.WindowCenter if hasattr(dicom_data, 'WindowCenter') else np.mean(img)
            window_width = dicom_data.WindowWidth if hasattr(dicom_data, 'WindowWidth') else np.ptp(img)
            intercept = dicom_data.RescaleIntercept if hasattr(dicom_data, 'RescaleIntercept') else 0
            slope = dicom_data.RescaleSlope if hasattr(dicom_data, 'RescaleSlope') else 1

            if isinstance(window_center, pydicom.multival.MultiValue):
                window_center = window_center[0]
            if isinstance(window_width, pydicom.multival.MultiValue):
                window_width = window_width[0]
            img_fenetree, img2 = window_image(img, window_center, window_width, intercept, slope, rescale=True)

            images_fenetrees.append(img_fenetree)
            images_hu.append(img2)

            nb_images += 1

        except Exception as e:
            print(f"Erreur lors de la lecture de {fichier}: {e}")

    if nb_images == 0:
        print("Aucune image DICOM valide trouvée dans le dossier.")
        return None

    images_fenetrees = np.array(images_fenetrees)
    images_hu = np.array(images_hu)

    def on_click(event):
        """Afficher la valeur HU réelle lorsque l'utilisateur clique sur l'image."""
        if event.inaxes:
            x, y = int(event.xdata), int(event.ydata)
            if 0 <= x < images_hu[index].shape[1] and 0 <= y < images_hu[index].shape[0]:
                hu_value = images_hu[index][y, x]
                print(f"Coordonnées: ({x}, {y}), Valeur HU: {hu_value}")
                plt.gca().set_title(f"Valeur HU : {hu_value}", fontsize=12)
                plt.draw()
    index = 68  
    if index < len(images_fenetrees):
        plt.figure(figsize=(8, 8))
        plt.imshow(images_fenetrees[index], cmap=plt.cm.gray)
        plt.title(f"Image fenêtrée {index}")
        plt.axis('off')
        plt.gcf().canvas.mpl_connect('button_press_event', on_click)
        plt.show()
    else:
        print("Index hors des limites.")

    return images_fenetrees, images_hu



chemin_dossier = ouvrir_dossier()
if chemin_dossier:
    images_fenetrees, images_hu = afficher_images_dicom_interactif(chemin_dossier)


    if images_fenetrees is not None:
        print("Nombre d'images fenêtrées :", images_fenetrees.shape[0])
