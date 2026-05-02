import tkinter as tk

fenetre = tk.Tk()

fenetre.title("library") #titre de l'appli
fenetre.geometry("400x500") #largeur et hauteur


# creer un label (texte statique)
label = tk.Label(fenetre, text='Titre du livre :', font=('Arial', 12))
label.pack(pady=5) #le pack() place le widget dans la fenetre

# creer un champ de saisie
champ_titre = tk.Entry(fenetre, width=30)
champ_titre.pack(pady=5)

#pour lire ce que l'utilisateur a tapé:
valeur = champ_titre.get()

#pour effacer le contenu du champ
champ_titre.delete(0, tk.END)

#definir la fonction a appeler lors du clic
def ma_fonction():
    print('cliqué!!!')

#creer le bouton
bouton = tk.Button(
    fenetre,
    text='cliquez ici',
    command=ma_fonction, #fonction appelle au clic
    bg='purple',           # couleur de fond
    fg='white'           # couleur du texte
)

bouton.pack(pady=10)

fenetre.mainloop() #demarrer la boucle d'evenements
