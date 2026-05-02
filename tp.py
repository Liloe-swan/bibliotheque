import tkinter as tk
fenetre = tk.Tk()

fenetre.title= ("bonjour")
fenetre.geometry('400x500')

label_instruction= tk.Label(fenetre, text="Entrez votre prénom :")
label_instruction.pack(pady=10)


champ_titre = tk.Entry(fenetre, width=30)
champ_titre.pack(pady=5)

label2_resultat = tk.Label(fenetre, text='')
label2_resultat.pack(pady=10)

def valider():
    prenom = champ_titre.get()
    label2_resultat.config(text=(f"bonjour {prenom}"))


champ_titre.delete(0, tk.END)


bouton = tk.Button(
    fenetre,
    text='valider',
    command=valider, #fonction appelle au clic
    bg='purple',           # couleur de fond
    fg='white'           # couleur du texte
)

bouton.pack(pady=10)

    
fenetre.mainloop()
