



import os
import easygui
import matplotlib.pyplot as plt
import pydicom

def ouvrir_dossier():
    chemin_dossier = easygui.diropenbox(title="Sélectionner un dossier")
    if chemin_dossier:
        print("Dossier sélectionné:", chemin_dossier)
        return chemin_dossier
    else:
        print("Aucun dossier sélectionné.")
        return None
def afficher_images_dicom(chemin_dossier):
  
    if not chemin_dossier or not os.path.exists(chemin_dossier):
        print("Dossier invalide ou non sélectionné.")
        return None
    fichiers_dicom = sorted(os.listdir(chemin_dossier))
    nb_images = 0
    img1= []
    dicom_data_list=[]
    for fichier in fichiers_dicom:
        fichier_path = os.path.join(chemin_dossier, fichier) 

        try:
            
            dicom_data = pydicom.dcmread(fichier_path)
            dicom_data_list.append(dicom_data)
            img = dicom_data.pixel_array
            img1.append(img)

            nb_images += 1
        except Exception as e:
            print(f"Erreur lors de la lecture de {fichier}: {e}")
            continue 
    if nb_images == 0:
        print("Aucune image DICOM valide trouvée dans le dossier.")
        return None

    print("Le nombre d'images DICOM valides est :", nb_images)

    cols = 15  
    rows =10
    for i in range(nb_images):
        plt.subplot(rows, cols, i + 1)
        plt.imshow(img1[i], cmap=plt.cm.gray)
        plt.title(f"Image {i + 1}")
        plt.axis('off') 

   
    plt.tight_layout()
    plt.show()
    return img1,dicom_data_list
chemin_dossier = ouvrir_dossier()
if chemin_dossier:
    img,dicom_data_list = afficher_images_dicom(chemin_dossier)
    index =33
    image=img[index]
    plt.figure()
    plt.imshow(image, cmap=plt.cm.gray)
    plt.title(f"Image {index}")
    plt.axis('off')  
    plt.show()
    epaisseur_coupe = dicom_data_list[index].SliceThickness
    print(f"L'épaisseur de coupe pour l'image {index} est : {epaisseur_coupe} mm")
    modalite = dicom_data_list[index].Modality
    print(f"La modalité de l'image  {index} est : {modalite}")
    largeur =dicom_data_list[index].WindowWidth
    print(f"La largeur de la fenetre  {index} est : {largeur}")
    centre = dicom_data_list[index].WindowCenter
    print(f"Le centre de la fenetre  {index} est : {centre}")
    slope = dicom_data_list[index].RescaleSlope
    print(f"Le slop  {index} est : {slope}")
    intercept = dicom_data_list[index].RescaleIntercept
    print(f"intercept  {index} est : {intercept}")
