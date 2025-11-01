import tkinter as tk
from tkinter import ttk, messagebox
import pymysql
import re
from pymysql import MySQLError
from PIL import Image, ImageTk


fenetre = tk.Tk()
fenetre.title("Location d'appartement")
background_image = Image.open("background.jpg") # Open and download the image
background_image = background_image.resize((1300, 690), Image.Resampling.LANCZOS)  
bg_image = ImageTk.PhotoImage(background_image) 


label_background = tk.Label(fenetre, image=bg_image)
label_background.place(relwidth=1, relheight=1) 


label_background.configure(image=bg_image) 
label_background.image = bg_image 

fenetre.geometry("1300x695")


style = ttk.Style()
style.theme_use('default') #Combobox theme
style.configure("TCombobox", 
                fieldbackground="white",  
                background="#1743e3",  
                bordercolor="#1743e3",  
                selectbackground="#1743e3", 
                selectforeground="white"  
)


TitleLabel = tk.Label(fenetre, 
        text="Bienvenue sur l'application de location d'appartement", 
        fg="white", 
        font=("Pappins",20,"bold"),
        bg="#1743e3", 
        width=80, 
        height=2, 
        anchor="center") 
TitleLabel.grid(row=0, column=0,columnspan=4)

Label11 = tk.Label(fenetre, text="Veuillez remplir le formulaire suivant :", font=("Pappins", 15,"bold"),fg="red",bg="white")
Label11.grid(row=1, column=0,pady=10,columnspan=4)

Label1 = tk.Label(fenetre, text="Nom", font=("Pappins", 15),bg="green",fg="white",width=30)
Label1.grid(row=2, column=0,pady=10,padx=10)


entry1 = tk.Entry(fenetre,width=70, font=("Pappins", 15),bg="white",highlightthickness=2,highlightbackground="#1743e3",highlightcolor="#1743e3",bd=0) # highlightthickness سمك الاطار / # highlightbackground لون الاطار
entry1.grid(row=2, column=1,pady=10,padx=5)

Label2 = tk.Label(fenetre, text="Prenom", font=("Pappins", 15),bg="green",fg="white",width=30)
Label2.grid(row=3, column=0,pady=10,padx=10)


entry2 = tk.Entry(fenetre,width=70, font=("Pappins", 15),bg="white",highlightthickness=2,highlightbackground="#1743e3",highlightcolor="#1743e3",bd=0)
entry2.grid(row=3, column=1,pady=10,padx=10)



Label3 = tk.Label(fenetre, text="Date de naissance", font=("Pappins", 15),bg="green",fg="white",width=30)
Label3.grid(row=4, column=0,pady=10,padx=10)


entry3 = tk.Entry(fenetre,width=70, font=("Pappins", 15),bg="white",highlightthickness=2,highlightbackground="#1743e3",highlightcolor="#1743e3",bd=0)
entry3.grid(row=4, column=1,pady=10,padx=10)


Label4 = tk.Label(fenetre, text="Email", font=("Pappins", 15),bg="green",fg="white",width=30)
Label4.grid(row=5, column=0,pady=10,padx=10)


entry4 = tk.Entry(fenetre,width=70, font=("Pappins", 15),bg="white",highlightthickness=2,highlightbackground="#1743e3",highlightcolor="#1743e3",bd=0)
entry4.grid(row=5, column=1,pady=10,padx=10)


Label5 = tk.Label(fenetre, text="Num Tel", font=("Pappins", 15),bg="green",fg="white",width=30)
Label5.grid(row=6, column=0,pady=10,padx=10)


entry5 = tk.Entry(fenetre,width=70, font=("Pappins", 15),bg="white",highlightthickness=2,highlightbackground="#1743e3",highlightcolor="#1743e3",bd=0)
entry5.grid(row=6, column=1,pady=10,padx=10)


Label6 = tk.Label(fenetre, text="NIN", font=("Pappins", 15),bg="green",fg="white",width=30)
Label6.grid(row=7, column=0,pady=10,padx=10)


entry6 = tk.Entry(fenetre,width=70, font=("Pappins", 15),bg="white",highlightthickness=2,highlightbackground="#1743e3",highlightcolor="#1743e3",bd=0)
entry6.grid(row=7, column=1,pady=10,padx=10)


Label6 = tk.Label(fenetre, text="Ville", font=("Pappins", 15),bg="green",fg="white",width=30)
Label6.grid(row=8, column=0,pady=10,padx=10)

# States
options = [
    "Adrar", "Chlef", "Laghouat", "Oum El Bouaghi", "Batna", "Béjaïa", "Biskra", "Béchar", 
    "Blida", "Bouira", "Tamanrasset", "Tébessa", "Tiaret", "Tizi Ouzou", "Alger", "Djelfa", 
    "Jijel", "Sétif", "Saïda", "Skikda", "Sidi Bel Abbès", "Annaba", "Guelma", "Constantine", 
    "Médéa", "Mostaganem", "M'Sila", "Mascara", "Ouargla", "Oran", "El Bayadh", "Illizi", 
    "Bordj Bou Arreridj", "Boumerdès", "El Tarf", "Tindouf", "Tissemsilt", "El Oued", "Khenchela", 
    "Souk Ahras", "Tipaza", "Mila", "Aïn Defla", "Naâma", "Aïn Témouchent", "Ghardaïa", "Relizane",
    "Timimoun", "Bordj Badji Mokhtar", "Ouled Djellal", "Béni Abbès", "In Salah", "In Guezzam", 
    "Touggourt", "Djanet", "El Meghaier", "El Meniaa"
]



combobox1=ttk.Combobox(fenetre, values=options, state="readonly", font=("Pappins", 15),width=69, style="TCombobox")
combobox1.grid(row=8, column=1,pady=10)



# Municipalities
tab = {
    "Adrar": ["Adrar", "Aoulef", "Reggane", "Zaouiet Kounta", "Timimoun", "Tinerkouk", "Charouine", "Fenoughil", "In Zghmir", "In Belbel", "Bouda", "Tsabit", "Tamest", "Sali", "Ouled Ahmed Tammi", "Akabli", "Metarfa", "Ouled Said", "Talmine", "Aougrout", "Deldoul", "Ouled Aissa", "Tamantit", "Sebaa", "Tit", "Tamanghasset", "In Salah", "In Guezzam"],
    "Chlef": ["Chlef", "Ténès", "Bénairia", "El Karimia", "Tadjena", "Taougrite","Beni Haoua", "Sobha", "Harchoun", "Ouled Fares", "Sidi Akkacha","Boukadir", "Beni Rached", "Talassa", "Harenfa", "Oued Goussine","Dahra", "Ouled Abbes", "Sendjas", "Zeboudja", "Oued Sly","Abou El Hassan", "El Marsa", "Chettia", "Sidi Abderrahmane", "Moussadek","El Hadjadj", "Labiod Medjadja", "Oued Fodda", "Ouled Ben Abdelkader","Bouzgaia","Ain Meran"],
    "Laghouat": ["Laghouat", "Ksar El Hirane", "Bennasser Benchohra", "Sidi Makhlouf", "Hassi Delaa", "Hassi R'Mel", "Aïn Madhi", "Tadjemout", "Kheneg", "Gueltat Sidi Saad", "Aïn Sidi Ali", "Beidha", "Brida", "El Ghicha", "Hadj Mechri", "Sebgag", "Taouiala", "Tadjrouna", "Aflou", "El Assafia", "Oued Morra", "Oued M'Zi", "El Houaita", "Sidi Bouzid"],
    "Oum el Bouaghi": ["Oum el Bouaghi", "Ain Babouche", "Aïn El Bell", "Aïn Kercha", "Aïn M'lila", "Bouarfa", "Bouhmama", "Boukhadra", "El Belkacem", "El Bouaghi", "El Fedj", "Frenda", "Meskiana", "Ouled Djellal", "Sidi Amar", "Souk Ahras", "Taforit", "Taourirt El Hamra", "Timgad"],
    "Batna": ["Batna", "Arris", "Barika", "Merouana", "Fesdis", "Menaa", "Sidi Khaled", "Tazoult", "Ichemoul", "Oued El Aneb", "Timgad", "Laghrous", "Ouled Sellam", "Beidha", "Aïn Touta", "El Madher", "Kimmel", "Aïn El Hadid", "Maâiche", "Zouabi", "Berriche", "Boudoua", "Seriana", "Morsott", "Bordj Zemra", "El Hassi", "Chir", "Sidi Aïssa"],
    "Béjaïa": ["Béjaïa", "Akbou", "Amizour", "Tazmalt", "Seddouk", "El Kseur", "Azzefoun", "Chorfa", "Barbacha", "Boudjellil", "Béni Maâmi", "Souk El Tenine", "Ighil Ali", "Toudja", "Draâ El Mizan", "M'chedallah", "El Fedjoudj", "Smailia", "Sidi Naji", "Mouzaïa", "Boudouaou", "Sidi Aïssa", "Aïn Boudinar", "Amalou", "Azazga", "Akbou", "Tifra"],
    "Béchar": ["Béchar", "Abadla", "Taghit", "Igli", "Béni Abbès", "El Ouata", "Tabelbala", "Bouchoud", "Kerzaz", "El Haouza", "Megarine", "Kenadza", "Boudjebha", "Sebaa", "El Aricha", "Taharacht", "Ain Chouhada", "Tata", "Oum El Djemaa", "Boukais", "Meskhoutine", "Ouled Said"],
    "Biskra": ["Biskra", "Tolga", "El Kantara", "Ourlal", "Zeribet El Oued", "M'Chouneche", "Lakhdaria", "Ouled Djellal", "El Hassi", "Tebesbest", "Arris", "Nezla", "Tazoult", "Sidi Okba", "Hassi Labiadh", "Mekhadma", "Ain Zada", "Bouira", "Oued Fodda", "Boudoua", "Toufli", "Draa El Mizan", "El Bayadh", "Draa Toudja"],
    "Blida": ["Blida", "Bordj Menaïel", "Bouinan", "Chréa", "El Affroun", "Larbaâ", "Oued El Alleug", "Ouled Yaïch", "Sidi Moussa", "Bougara", "El Kseur", "Mouzaïa", "Aïn Taya", "Sidi Hamed", "Aïn Romane", "Tessala", "El Harrach", "Bougoudi", "Ain Benian", "Hachimia"],
    "Bouira": ["Bouira", "Aïn Bessam", "Aïn El Hadjar", "Bordj Okhriss", "Kadiria", "Khelil", "M'daourouch", "El Hakimia", "Sidi Daoud", "Bechloul", "Boudouaou", "Ouled Rached", "El Achir", "El Mechouar", "Ouled Berrahmoune", "Tazmalt", "Berriche", "Chorfa", "Aïn Toudja", "El Magra"],
    "Tamanrasset": ["Tamanrasset", "Tazrouk", "In Salah", "In Guezzam", "Ouled Ayad", "Ferkane", "Tamanrasset", "Bordj El Haouas", "Ain Salah", "Hassi Amezrou", "Zouite", "Ghoufi", "Oum Touggourt", "Tindouf"],
    "Tébessa": ["Tébessa", "El Aouinet", "Bir El Ater", "Oum Ali", "Ferkane", "Messaad", "Tebessa", "El Messaoudi", "Arris", "Dalah", "Chouifi", "Tahla", "Sidi Merouane", "Aïn Zada", "Berkine", "Boukhadra", "Sidi Khelifa", "Hassi El Ghella"],
    "Tiaret": ["Tiaret", "Frenda", "Makouda", "Larbaâ", "Djendel", "Aïn D'heb", "Tighilt", "Ain El Hadjar", "Sidi Belhaddad", "Tissemsilt", "Tiaret", "Aïn Bessam", "Gharbi", "El Mansouria", "Chréa", "Sidi Aïssa", "Menaa", "Sidi Abdelkader"],
    "Tizi Ouzou": ["Tizi Ouzou", "Azazga", "Boudjima", "Makouda", "Ait Khelifa", "Sidi M'Hamed", "Akbil", "Aïn El Hammam", "Aghribs", "Tizi Rached", "Timizart", "Koudiet Acerdoune", "Sidi Aïcha", "Boudouaou", "Iflissen", "Ighil Ali", "Bouzaréah", "Tazmalt"],
    "Alger": ["Alger", "Bab El Oued", "El Harrach", "Bir Mourad Raïs", "Kasbah", "Belouizdad", "Kouba", "Birkhadem", "El Madania", "El Achour", "Sidi M'Hamed", "Aïn Benian", "Chéraga", "Bir Mourad Raïs", "Bordj El Kiffan", "El Hammadia", "Tixeraine", "Ouled Fayet", "El Biar", "Rais Hamidou", "Tafourah", "Hydra", "Dar El Beïda", "Sidi Aïssa"],
    "Djelfa": ["Djelfa", "El Idrissia", "El Guedid", "Boudouaou", "M'Cheria", "Aïn Oussera", "Messaoud", "Bouraoui", "Aïn Lahdjar", "Boudouaou", "Hassi Bahbah", "Mekhadma", "Sidi Khelifa", "Khenchela", "Ain Djema", "Mella"],
    "Jijel": ["Jijel", "El Aouana", "Texenna", "Taher", "El Milia", "Ziama Mansouriah", "Kaous", "El Kennar", "Nouchfi", "Djemila", "Selma Benziada", "Chekfa", "Bouraoui Belhadef", "Ouled Rabah", "Boudriaa Ben Yadjis", "Ouadjana", "Erraguene", "Khiri Oued Adjoul", "Iraguene Souissi", "Beni Belaid", "Boussif Ouled Askeur", "Ghebala", "Bordj T'har", "Ouled Yahia Khedrouche", "Sidi Marouf", "El Aseri"],
    "Sétif": ["Sétif", "Aïn Arnat", "Boudouaou", "Aïn El Kebira", "Tizi Ouzou", "Tazmalt", "Aïn Ouessara", "Bechar", "Alger", "Setif", "Oum Drou", "Koudiet Acerdoune", "Aïn Lahdjar", "Mila", "Ain Azel", "Ouled Sidi El Haï", "El Eulma", "Bordj Bou Arreridj", "Salah", "Mekhadma"],
    "Saïda": ["Saïda", "Aïn El Hadjar", "El Hassasna", "Maâta", "Beni Miloud", "Sidi Ahmed", "Taza", "Aïn El Melh", "Sidi Moussa", "Ouled Khaled", "Boudraa", "Chahid Ben Haddad", "Dahmouni", "Benhar", "Moulay Lakhdar", "Hassi El Ghella", "Tiout"],
    "Skikda": ["Skikda", "Aïn Zaouia", "Bordj El Kiffan", "Aïn El Hadjar", "Collo", "El Harrouch", "El Tarf", "Zitouna", "Ouled Ziad", "M'daourouch", "Boudoua", "Gouraya", "Oum Toub", "Béni Ksila", "Sidi Rached", "El Ghedir", "Oued Cherrat", "Djebel Ouahch", "Sidi El Hani", "Tazmalt"],
    "Sidi Bel Abbès": ["Sidi Bel Abbès", "Aïn El Berd", "Tlemcen", "Sidi M'Hamed", "Chlef", "Tiaret", "Khemis El Khechna", "Mansourah", "Boudoua", "Boudouaou", "Oued El Aneb", "Tlemcen", "M'sila", "Bordj El Menaïel", "Aïn Témouchent"],
    "Annaba": ["Annaba", "El Tarf", "Ras El Ma", "Khemis El Khechna", "Sidi M'Hamed", "Ouled Yahia", "Guelma", "Boudouaou", "Zeribet", "Aïn Berda", "Messaoudi", "El Harrach", "Oued El Aneb", "Sidi Aïssa", "Ras El Aïoun"],
    "Guelma": ["Guelma", "Aïn Makhlouf", "El Hassi", "Aïn El Barda", "Toudja", "Zeribet El Oued", "Boumahra", "El Harrach", "Oued Aneb", "Sidi Bouzid", "Sidi Merouane", "Khemis El Khechna", "Sidi Khaled", "Boudouaou", "Oued Kherba", "Tazmalt"],
    "Constantine": ["Constantine", "El Khroub", "Aïn Abid", "Hamma Bouziane", "Messaoudi", "Ouled Rahmoune", "Aïn Smara", "Boudoua", "Oued El Abtal", "Zighoud Youcef", "Sidi M'Hamed", "Aïn Zénata", "Kouba", "Mefraghane", "Aïn El Turk", "El Mahmel", "Aïn El Beïda", "Boudoua"],
    "Médéa": ["Médéa", "Ksar El Boukhari", "Aïn Oussara", "Bou Saâda", "Tazoult", "Bir Lahdjel", "Messaoud", "Chougrane", "Boudouaou", "El Ouaret", "Sidi Aïssa", "Khémis El Khechna", "Messaoudi", "El Hammadia", "Bordj El Menaïel"],
    "Mostaganem": ["Mostaganem", "Aïn Nouissy", "Oued El Aneb", "Ouled Boudjemaa", "Sidi El Mahrane", "Bouguirat", "Khemis El Khechna", "Sidi Abdelkader", "Tazoult", "El Harrach", "Oued Bou Khamiss", "Souk El Tenine", "Sidi Belkacem", "Télémly", "El Eulma", "Mekhadma"],
    "M'Sila": ["M'Sila", "Aïn El Hadjar", "Aïn El Melh", "Bousaâda", "Aïn Aïcha", "Sidi Ameur", "Messaoud", "Khémis El Khechna", "Ouled Ziane", "Tazoult", "Oum El Bouaghi", "Oued El Aneb", "Sidi Bouzid", "Hassi El Ghella", "El Harrouch", "El Messaoudi"],
    "Mascara": ["Mascara", "Oued El Abtal", "Tizi", "Sidi Ali", "Moulay Larbi", "El Bordj", "Bouhanifia", "Oued El Hachèche", "Sidi Chahmi", "Oued Sly", "El Kerma", "Hachem", "Aïn Fares", "Boudouaou", "Sidi Bel Abbès", "Mekhadma", "El Harrouch", "El Mahmel"],
    "Ouargla": ["Ouargla", "Hassi Messaoud", "Touggourt", "In Guezzam", "El Oued", "Sidi Aïch", "Aïn Beïda", "N'Goussa", "El Meniaa", "Bordj Omar Driss", "El Golea", "Messaoudi", "Mekhadma", "Oued El Athmania", "El Oued El Khalil"],
    "Oran": ["Oran", "Arzew", "Aïn El Turck", "Es Sénia", "Bir El Djir", "Bethioua", "Sidi Chami", "Aïn El Bya", "Mers El Kébir", "Chlef", "Moulay Slissen", "Oued Tlélat", "Sidi Bel Abbès", "Aïn Témouchent", "Tiaret", "Mascara", "El Kerma", "Les Planteurs"],
    "El Bayadh": ["El Bayadh", "Aïn El Hadjel", "Bougtob", "El Hassi", "Aïn Kheltoum", "Beidha", "Chebli", "M'Rik", "Sidi Khaled", "El Golea", "Oued El Ghoul", "Bordj El Hissi", "Guemar", "Zoubiria"],
    "Illizi": ["Illizi", "In Salah", "In Guezzam", "Touggourt", "El M'Ghair", "El Meniaa", "Oued El Athmania"],
    "Bordj Bou Arreridj": ["Bordj Bou Arreridj", "Aïn Taghrout", "Mansoura", "Aïn El Hadjar", "Boudouaou", "Chlef", "El Hamel", "Tazoult", "El Hassi", "Boumahra", "M'chedallah", "El Hachem", "Aïn El Kebira", "Djebahia", "Aïn Oulmene"],
    "Boumerdès": ["Boumerdès", "Dellys", "Zemmouri", "Khemis El Khechna", "Boudouaou", "Tizi Rached", "Bordj Menaïel", "Aïn Boudinar", "Sidi Daoud", "El Kseur", "Naciria", "Oued Sebaa", "Tizi Gheniff", "Isser", "Boudoua", "Aïn Defla"],
    "El Tarf": ["El Tarf", "Boudjellil", "Aïn El Assel", "Aïn Kerma", "El Kala", "Zerizer", "Chorfa", "El Madi", "Bouhadjar", "Seraïd", "Tala", "Raml El Ali", "Zouggar", "Ben M'hidi", "Ouled Rahmoune"],
    "Tindouf": ["Tindouf", "Oum El Assel", "Fderik", "Zouerat", "Touil", "Derrag", "El Menzel"],
    "Tissemsilt": ["Tissemsilt", "Sidi Slimane", "Aïn Deheb", "Lardjem", "Mezghena", "Khemisti", "Boudouaou", "Hadjera", "Sidi Mansour", "Bengana", "Khemis El Khechna", "Messaoudi", "Chabha", "Ouled El Bahri"],
    "El Oued": ["El Oued", "Oum Laâgrez", "Ouargla", "El M'ghair", "M'daourouch", "Aïn Beïda", "Oum El Bouaghi", "Sidi Khaled", "Ghidma", "Raïs", "Hassi El Ghella", "Tataouine", "Berriane", "Tebessa", "Touggourt"],
    "Khenchela": ["Khenchela", "Aïn Djasser", "Ouled Rechache", "Messaoud", "Tazrouk", "Bouhmama", "El Hassi", "Benhar", "Hadjera", "El Ksar", "Sidi Aïch", "Bougara", "Djemila", "El Eulma", "Oued Zenati"],
    "Souk Ahras": ["Souk Ahras", "M’Cheria", "Boudouaou", "Aïn Soltane", "El Heddada", "Djemila", "Sidi Aïch", "Gourine", "El Hadjar", "Bougara", "Mechraâ", "Mellala", "Oued Z'hor", "Sidi Khelifa", "Ben Azzouz"],
    "Tipaza": ["Tipaza", "Aïn Taghrout", "Bou Ismail", "Cherchell", "Zéralda", "Mehdia", "Koléa", "Sidi Ghiles", "Aïn Benian", "Fouka", "Boudouaou", "Aïn Taya", "Sidi Rached", "Menkouba", "El Marsa"],
    "Mila": ["Mila", "Tala Hamza", "Oued El Djemaa", "Boudouaou", "Tizi Ouzou", "Aïn Beïda", "Oued Sly", "El Arrouch", "Draâ El Mizan", "Toudja", "El Madher", "Mekla", "Boudouaou", "M'chedallah", "Aïn Zada"],
    "Aïn Defla": ["Aïn Defla", "El Amria", "Miliana", "Theniet El Had", "El Khemis", "Aïn Lehdjar", "Bou Saâda", "Djerma", "Bordj El Kiffan", "M'chedallah", "Aïn Tarchich", "Khemis El Khechna", "Sidi Laâziz", "Bouira", "Medea"],
    "Naâma": ["Naâma", "Aïn Sefra", "Moghrar", "Chéria", "Tadmit", "Tazoult", "Tlemcen", "Boukhadra", "Khamis El Khechna", "El Aïoun", "Boudoua", "El Ksar", "Sidi Ben Ali", "El Menzel", "Khenchela"],
    "Aïn Témouchent": ["Aïn Témouchent", "Aïn El Arba", "El Amria", "Oued El Djemaa", "Boudoua", "Ouled Kaddour", "Sidi Ben Adda", "El Khemis", "Sidi Ben Ali", "Chahbounia", "Boudouaou", "El Malah", "Tiaret", "Bordj Bou Arreridj"],
    "Ghardaïa": ["Ghardaïa", "Berriane", "El Meniaa", "Melika", "Sidi Khaled", "Metlili", "El Ksar", "Nouaili", "Zousfana", "Aïn El Atig", "Ouled Sidi Cheikh", "Boudouaou", "El M'Ghair", "Rhoufi", "Aïn Benian"],
    "Relizane": ["Relizane", "Aïn Tarik", "El Hadaïk", "Malmort", "Aïn Benian", "Khemis El Khechna", "Sidi Lamine", "Sidi Rached", "Boudoua", "El Aïoun", "M'daourouch", "Tiaret", "Khemisti", "Boudouaou", "Mekla"],
    "Timimoun": ["Timimoun", "Ksar El Hirane", "Tachenguet", "El Ouata", "El Meniaa", "Ouled Aissa", "Boudouaou", "Aïn Azel", "Sidi Aïssa", "El Goumi", "Tindouf"],
    "Bordj Badji Mokhtar": ["Bordj Badji Mokhtar", "Oum El Assel", "Ouled Mohamed", "Sidi Abderrahmane", "El Khroub", "El Milia", "Fougala", "Berriane"],
    "Ouled Djellal": ["Ouled Djellal", "El Oued", "Sidi Aïcha", "Bou Saâda", "Hassi El Ghella", "Ouargla", "Tébessa", "El Ksar", "Chréa", "Boudouaou", "Medea"],
    "Oum El Bouaghi" : ["Oum El Bouaghi" , "Aïn Babouche","Aïn Beïda","Aïn Diss","Aïn Fakroun","Aïn Kercha","Aïn M'lila","Behir Chergui","Berriche","Dhalaa","El Amiria","El Belala","El Djazia","El Fedjoudj Boughrara Saoudi","Fkirina","Hanchir Toumghani","Ksar Sbahi","Meskiana","Oued Nini","Ouled Gacem","Ouled Hamla","Ouled Zouai","Sigus","Souk Naamane","Zorg"],
    "Béni Abbès": ["Béni Abbès", "El Ouata", "Sidi Khaled", "Aïn Benian", "Rhoufi", "Boudouaou", "Tiaret", "Tissemsilt", "Bordj Bou Arreridj", "Oued Zenati"],
    "In Salah": ["In Salah", "El Meniaa", "Tamanrasset", "Ouargla", "El Oued", "Bordj Bou Arreridj", "Oued Zenati", "Boudouaou", "Khenchela"],
    "In Guezzam": ["In Guezzam" , "Tin Zouatine"],
    "Ben Nacer": ["Ben Nacer", "Blida Omar", "Alia", "El Hjira", "Megarine", "El Mangar", "Nuzla", "Sidi Slimane", "Tayebat", "Tamanrasset", "Tebsebt", "Touggourt", "Zawiat Al Abidia"],
    "Djanet": ["Djanet" , "Bordj Houas"],
    "Djamaa": ["Djamaa", "El Meghaier", "Merara", "Oum El Touyour", "Sidi Amar", "Sidi Khalil", "Astil", "Tendla"],
    "El Meniaa": ["El Meniaa", "Hassi El Ghara", "Hassi El Fahl"]

}





Communes=[]


Label7 = tk.Label(fenetre, text="Commune", font=("Pappins", 15),bg="green",fg="white",width=30)
Label7.grid(row=9, column=0,pady=10,padx=10)

combobox3=ttk.Combobox(fenetre, values=Communes, state="readonly", font=("Pappins", 15),width=69, style="TCombobox")
combobox3.grid(row=9, column=1,pady=10)


def com1Val(event):
    Communes=[]
    Val=combobox1.get()
    for i in tab[Val]:
        Communes.append(i)
        combobox3['values'] = Communes  
        if Communes: 
            combobox3.set(Communes[0]) 
    return Communes



combobox1.bind("<<ComboboxSelected>>",com1Val)


Label8 = tk.Label(fenetre, text="Type d'appartement", font=("Pappins", 15),bg="green",fg="white",width=30)
Label8.grid(row=10, column=0,pady=10,padx=10)


types = ["F2", "F3", "F4"]
combobox2=ttk.Combobox(fenetre, values=types, state="readonly", font=("Pappins", 15),width=69, style="TCombobox")
combobox2.grid(row=10, column=1,pady=20,padx=10)


def connector_DB():
    try:
        # Establishing a connection to the database.
        conn = pymysql.connect(
        host="localhost",       
        user="root",             
        password="", 
        database="location_appartement" 
        )
        messagebox.showinfo("Information","Connexion réussie")
        return conn
    except Exception as e:
        messagebox.showerror("Erreur",f"Erreur de connexion : {e}")
        return None



def executer_requete(conn, requete, valeurs): 
    try: 
        cursor = conn.cursor()
        cursor.execute(requete, valeurs) 
        conn.commit()
        messagebox.showinfo("Information","Requête exécutée avec succès.")
    except MySQLError as e:
        messagebox.showerror("Erreur",f"Erreur lors de l'exécution de la requête : {e}")


# Validation function
def Valider(nom, prenom, email, num_tel, date_naissance, nin):
    if(entry1.get() == "" or entry2.get() == "" or entry3.get() == "" or entry4.get() == "" or entry5.get() == "" or entry6.get() == "" or combobox1.get() == "" or combobox2.get() == "" or combobox3.get() == ""):
        
        messagebox.showwarning("Warning","Le champ ne peut pas être vide")

        return False
    else:
        
        if len(nom) < 3 or len(nom) > 30:
            messagebox.showwarning("Warning", "Erreur : Le nom doit avoir entre 3 et 30 caractères.")
            
            return False

        if len(prenom) < 3 or len(prenom) > 30:
            messagebox.showwarning("Warning", "Erreur : Le prénom doit avoir entre 3 et 30 caractères.")
            
            return False

        
        if not re.match(r"^[A-Za-zéèàêâôîûçÉÈÀÊÂÔÎÛÇ ]+$", nom):
            messagebox.showwarning("Warning","Erreur : Le nom ne doit contenir que des lettres.")
            
            return False

        if not re.match(r"^[A-Za-zéèàêâôîûçÉÈÀÊÂÔÎÛÇ ]+$", prenom):
            messagebox.showwarning("Warning","Erreur : Le prénom ne doit contenir que des lettres.")
            
            return False

        if not re.match(r"^(0?[1-9]|[12][0-9]|3[01])/(0?[1-9]|1[0-2])/\d{4}$", date_naissance):
            messagebox.showwarning("Warning","Erreur : La date de naissance n'est pas valide. Utilisez le format dd/mm/yyyy, les jours et mois peuvent être sans 0 avant.")
            
            return False

        jour, mois, annee = map(int, date_naissance.split('/'))
        
        if annee <= 1900:
            messagebox.showwarning("Warning","Erreur : L'année de naissance doit être supérieure à 1900.")
            
            return False

        if mois < 1 or mois > 12:
            messagebox.showwarning("Warning","Erreur : Le mois doit être entre 1 et 12.")
            
            return False

        if jour < 1 or jour > 31:
            messagebox.showwarning("Warning","Erreur : Le jour doit être entre 1 et 31.")
            return False
        
        if not re.match(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", email):
            messagebox.showwarning("Warning", "Erreur : L'adresse email n'est pas valide.")
            return False


        if not re.match(r"^0\d{9}$", num_tel):
            messagebox.showwarning("Warning","Erreur : Le numéro de téléphone n'est pas valide. Il doit commencer par 0 et comporter 9 chiffres.")
            return False
        
        if not re.match(r"^\d{12}$", nin):
            messagebox.showwarning("Warning","Erreur : Le NIN n'est pas valide. Il doit comporter 12 chiffres.")
            return False
        
        else:
            return True


# retrieve data function
def recuperer_donnees(conn):
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT nom, prenom, date_naissance, email, num_tel, nin, ville, commune, type_appartement FROM `utilisateurs`")
        return cursor.fetchall() # ترجع جميع الصفوف من النتيجة في صورة قائمة من القوائم، حيث كل عنصر في القائمة يمثل صفًا من النتيجة.
    except MySQLError as e:
        
        messagebox.showerror("Erreur",f"Erreur lors de la récupération des données : {e}")
        return []





# display data table
def afficher_table_donnees():
    conn = connector_DB()  
    if conn:
        

        fenetre_table = tk.Toplevel(fenetre)  
        fenetre_table.title("Données des demandes")
        fenetre_table.geometry("1500x700")  


        
        label_title = tk.Label(fenetre_table, text="Liste des demandes",bg="#1743e3", fg="white", font=("Poppins", 16, "bold"),width=105)
        label_title.grid(row=0, column=0, columnspan=4, pady=10)

        





        labelVliie = tk.Label(fenetre_table, text="Choisissez une ville", font=("Pappins", 15),bg="green",fg="white",width=30)
        labelVliie.grid(row=1, column=1,columnspan=2,pady=10)



        options2 = [
        "Adrar", "Chlef", "Laghouat", "Oum El Bouaghi", "Batna", "Béjaïa", "Biskra", "Béchar", 
        "Blida", "Bouira", "Tamanrasset", "Tébessa", "Tiaret", "Tizi Ouzou", "Alger", "Djelfa", 
        "Jijel", "Sétif", "Saïda", "Skikda", "Sidi Bel Abbès", "Annaba", "Guelma", "Constantine", 
        "Médéa", "Mostaganem", "M'Sila", "Mascara", "Ouargla", "Oran", "El Bayadh", "Illizi", 
        "Bordj Bou Arreridj", "Boumerdès", "El Tarf", "Tindouf", "Tissemsilt", "El Oued", "Khenchela", 
        "Souk Ahras", "Tipaza", "Mila", "Aïn Defla", "Naâma", "Aïn Témouchent", "Ghardaïa", "Relizane",
        "Timimoun", "Bordj Badji Mokhtar", "Ouled Djellal", "Béni Abbès", "In Salah", "In Guezzam", 
        "Touggourt", "Djanet", "El Meghaier", "El Meniaa"
        ]



        combobox4=ttk.Combobox(fenetre_table, values=options2, state="readonly", font=("Pappins", 15),width=69, style="TCombobox")
        combobox4.grid(row=2, column=1, columnspan=2,pady=10)

        Communes2=[]


        labelCommune = tk.Label(fenetre_table, text="Choisissez une commune", font=("Pappins", 15),bg="green",fg="white",width=30)
        labelCommune.grid(row=3, column=1, columnspan=2,pady=10)

        combobox5=ttk.Combobox(fenetre_table, values=Communes2, state="readonly", font=("Pappins", 15),width=69, style="TCombobox")
        combobox5.grid(row=4, column=1, columnspan=2,pady=10)

        tab2 = {
        "Adrar": ["Adrar", "Aoulef", "Reggane", "Zaouiet Kounta", "Timimoun", "Tinerkouk", "Charouine", "Fenoughil", "In Zghmir", "In Belbel", "Bouda", "Tsabit", "Tamest", "Sali", "Ouled Ahmed Tammi", "Akabli", "Metarfa", "Ouled Said", "Talmine", "Aougrout", "Deldoul", "Ouled Aissa", "Tamantit", "Sebaa", "Tit", "Tamanghasset", "In Salah", "In Guezzam"],
        "Chlef": ["Chlef", "Ténès", "Bénairia", "El Karimia", "Tadjena", "Taougrite","Beni Haoua", "Sobha", "Harchoun", "Ouled Fares", "Sidi Akkacha","Boukadir", "Beni Rached", "Talassa", "Harenfa", "Oued Goussine","Dahra", "Ouled Abbes", "Sendjas", "Zeboudja", "Oued Sly","Abou El Hassan", "El Marsa", "Chettia", "Sidi Abderrahmane", "Moussadek","El Hadjadj", "Labiod Medjadja", "Oued Fodda", "Ouled Ben Abdelkader","Bouzgaia","Ain Meran"],
        "Laghouat": ["Laghouat", "Ksar El Hirane", "Bennasser Benchohra", "Sidi Makhlouf", "Hassi Delaa", "Hassi R'Mel", "Aïn Madhi", "Tadjemout", "Kheneg", "Gueltat Sidi Saad", "Aïn Sidi Ali", "Beidha", "Brida", "El Ghicha", "Hadj Mechri", "Sebgag", "Taouiala", "Tadjrouna", "Aflou", "El Assafia", "Oued Morra", "Oued M'Zi", "El Houaita", "Sidi Bouzid"],
        "Oum el Bouaghi": ["Oum el Bouaghi", "Ain Babouche", "Aïn El Bell", "Aïn Kercha", "Aïn M'lila", "Bouarfa", "Bouhmama", "Boukhadra", "El Belkacem", "El Bouaghi", "El Fedj", "Frenda", "Meskiana", "Ouled Djellal", "Sidi Amar", "Souk Ahras", "Taforit", "Taourirt El Hamra", "Timgad"],
        "Batna": ["Batna", "Arris", "Barika", "Merouana", "Fesdis", "Menaa", "Sidi Khaled", "Tazoult", "Ichemoul", "Oued El Aneb", "Timgad", "Laghrous", "Ouled Sellam", "Beidha", "Aïn Touta", "El Madher", "Kimmel", "Aïn El Hadid", "Maâiche", "Zouabi", "Berriche", "Boudoua", "Seriana", "Morsott", "Bordj Zemra", "El Hassi", "Chir", "Sidi Aïssa"],
        "Béjaïa": ["Béjaïa", "Akbou", "Amizour", "Tazmalt", "Seddouk", "El Kseur", "Azzefoun", "Chorfa", "Barbacha", "Boudjellil", "Béni Maâmi", "Souk El Tenine", "Ighil Ali", "Toudja", "Draâ El Mizan", "M'chedallah", "El Fedjoudj", "Smailia", "Sidi Naji", "Mouzaïa", "Boudouaou", "Sidi Aïssa", "Aïn Boudinar", "Amalou", "Azazga", "Akbou", "Tifra"],
        "Béchar": ["Béchar", "Abadla", "Taghit", "Igli", "Béni Abbès", "El Ouata", "Tabelbala", "Bouchoud", "Kerzaz", "El Haouza", "Megarine", "Kenadza", "Boudjebha", "Sebaa", "El Aricha", "Taharacht", "Ain Chouhada", "Tata", "Oum El Djemaa", "Boukais", "Meskhoutine", "Ouled Said"],
        "Biskra": ["Biskra", "Tolga", "El Kantara", "Ourlal", "Zeribet El Oued", "M'Chouneche", "Lakhdaria", "Ouled Djellal", "El Hassi", "Tebesbest", "Arris", "Nezla", "Tazoult", "Sidi Okba", "Hassi Labiadh", "Mekhadma", "Ain Zada", "Bouira", "Oued Fodda", "Boudoua", "Toufli", "Draa El Mizan", "El Bayadh", "Draa Toudja"],
        "Blida": ["Blida", "Bordj Menaïel", "Bouinan", "Chréa", "El Affroun", "Larbaâ", "Oued El Alleug", "Ouled Yaïch", "Sidi Moussa", "Bougara", "El Kseur", "Mouzaïa", "Aïn Taya", "Sidi Hamed", "Aïn Romane", "Tessala", "El Harrach", "Bougoudi", "Ain Benian", "Hachimia"],
        "Bouira": ["Bouira", "Aïn Bessam", "Aïn El Hadjar", "Bordj Okhriss", "Kadiria", "Khelil", "M'daourouch", "El Hakimia", "Sidi Daoud", "Bechloul", "Boudouaou", "Ouled Rached", "El Achir", "El Mechouar", "Ouled Berrahmoune", "Tazmalt", "Berriche", "Chorfa", "Aïn Toudja", "El Magra"],
        "Tamanrasset": ["Tamanrasset", "Tazrouk", "In Salah", "In Guezzam", "Ouled Ayad", "Ferkane", "Tamanrasset", "Bordj El Haouas", "Ain Salah", "Hassi Amezrou", "Zouite", "Ghoufi", "Oum Touggourt", "Tindouf"],
        "Tébessa": ["Tébessa", "El Aouinet", "Bir El Ater", "Oum Ali", "Ferkane", "Messaad", "Tebessa", "El Messaoudi", "Arris", "Dalah", "Chouifi", "Tahla", "Sidi Merouane", "Aïn Zada", "Berkine", "Boukhadra", "Sidi Khelifa", "Hassi El Ghella"],
        "Tiaret": ["Tiaret", "Frenda", "Makouda", "Larbaâ", "Djendel", "Aïn D'heb", "Tighilt", "Ain El Hadjar", "Sidi Belhaddad", "Tissemsilt", "Tiaret", "Aïn Bessam", "Gharbi", "El Mansouria", "Chréa", "Sidi Aïssa", "Menaa", "Sidi Abdelkader"],
        "Tizi Ouzou": ["Tizi Ouzou", "Azazga", "Boudjima", "Makouda", "Ait Khelifa", "Sidi M'Hamed", "Akbil", "Aïn El Hammam", "Aghribs", "Tizi Rached", "Timizart", "Koudiet Acerdoune", "Sidi Aïcha", "Boudouaou", "Iflissen", "Ighil Ali", "Bouzaréah", "Tazmalt"],
        "Alger": ["Alger", "Bab El Oued", "El Harrach", "Bir Mourad Raïs", "Kasbah", "Belouizdad", "Kouba", "Birkhadem", "El Madania", "El Achour", "Sidi M'Hamed", "Aïn Benian", "Chéraga", "Bir Mourad Raïs", "Bordj El Kiffan", "El Hammadia", "Tixeraine", "Ouled Fayet", "El Biar", "Rais Hamidou", "Tafourah", "Hydra", "Dar El Beïda", "Sidi Aïssa"],
        "Djelfa": ["Djelfa", "El Idrissia", "El Guedid", "Boudouaou", "M'Cheria", "Aïn Oussera", "Messaoud", "Bouraoui", "Aïn Lahdjar", "Boudouaou", "Hassi Bahbah", "Mekhadma", "Sidi Khelifa", "Khenchela", "Ain Djema", "Mella"],
        "Jijel": ["Jijel", "El Aouana", "Texenna", "Taher", "El Milia", "Ziama Mansouriah", "Kaous", "El Kennar", "Nouchfi", "Djemila", "Selma Benziada", "Chekfa", "Bouraoui Belhadef", "Ouled Rabah", "Boudriaa Ben Yadjis", "Ouadjana", "Erraguene", "Khiri Oued Adjoul", "Iraguene Souissi", "Beni Belaid", "Boussif Ouled Askeur", "Ghebala", "Bordj T'har", "Ouled Yahia Khedrouche", "Sidi Marouf", "El Aseri"],
        "Sétif": ["Sétif", "Aïn Arnat", "Boudouaou", "Aïn El Kebira", "Tizi Ouzou", "Tazmalt", "Aïn Ouessara", "Bechar", "Alger", "Setif", "Oum Drou", "Koudiet Acerdoune", "Aïn Lahdjar", "Mila", "Ain Azel", "Ouled Sidi El Haï", "El Eulma", "Bordj Bou Arreridj", "Salah", "Mekhadma"],
        "Saïda": ["Saïda", "Aïn El Hadjar", "El Hassasna", "Maâta", "Beni Miloud", "Sidi Ahmed", "Taza", "Aïn El Melh", "Sidi Moussa", "Ouled Khaled", "Boudraa", "Chahid Ben Haddad", "Dahmouni", "Benhar", "Moulay Lakhdar", "Hassi El Ghella", "Tiout"],
        "Skikda": ["Skikda", "Aïn Zaouia", "Bordj El Kiffan", "Aïn El Hadjar", "Collo", "El Harrouch", "El Tarf", "Zitouna", "Ouled Ziad", "M'daourouch", "Boudoua", "Gouraya", "Oum Toub", "Béni Ksila", "Sidi Rached", "El Ghedir", "Oued Cherrat", "Djebel Ouahch", "Sidi El Hani", "Tazmalt"],
        "Sidi Bel Abbès": ["Sidi Bel Abbès", "Aïn El Berd", "Tlemcen", "Sidi M'Hamed", "Chlef", "Tiaret", "Khemis El Khechna", "Mansourah", "Boudoua", "Boudouaou", "Oued El Aneb", "Tlemcen", "M'sila", "Bordj El Menaïel", "Aïn Témouchent"],
        "Annaba": ["Annaba", "El Tarf", "Ras El Ma", "Khemis El Khechna", "Sidi M'Hamed", "Ouled Yahia", "Guelma", "Boudouaou", "Zeribet", "Aïn Berda", "Messaoudi", "El Harrach", "Oued El Aneb", "Sidi Aïssa", "Ras El Aïoun"],
        "Guelma": ["Guelma", "Aïn Makhlouf", "El Hassi", "Aïn El Barda", "Toudja", "Zeribet El Oued", "Boumahra", "El Harrach", "Oued Aneb", "Sidi Bouzid", "Sidi Merouane", "Khemis El Khechna", "Sidi Khaled", "Boudouaou", "Oued Kherba", "Tazmalt"],
        "Constantine": ["Constantine", "El Khroub", "Aïn Abid", "Hamma Bouziane", "Messaoudi", "Ouled Rahmoune", "Aïn Smara", "Boudoua", "Oued El Abtal", "Zighoud Youcef", "Sidi M'Hamed", "Aïn Zénata", "Kouba", "Mefraghane", "Aïn El Turk", "El Mahmel", "Aïn El Beïda", "Boudoua"],
        "Médéa": ["Médéa", "Ksar El Boukhari", "Aïn Oussara", "Bou Saâda", "Tazoult", "Bir Lahdjel", "Messaoud", "Chougrane", "Boudouaou", "El Ouaret", "Sidi Aïssa", "Khémis El Khechna", "Messaoudi", "El Hammadia", "Bordj El Menaïel"],
        "Mostaganem": ["Mostaganem", "Aïn Nouissy", "Oued El Aneb", "Ouled Boudjemaa", "Sidi El Mahrane", "Bouguirat", "Khemis El Khechna", "Sidi Abdelkader", "Tazoult", "El Harrach", "Oued Bou Khamiss", "Souk El Tenine", "Sidi Belkacem", "Télémly", "El Eulma", "Mekhadma"],
        "M'Sila": ["M'Sila", "Aïn El Hadjar", "Aïn El Melh", "Bousaâda", "Aïn Aïcha", "Sidi Ameur", "Messaoud", "Khémis El Khechna", "Ouled Ziane", "Tazoult", "Oum El Bouaghi", "Oued El Aneb", "Sidi Bouzid", "Hassi El Ghella", "El Harrouch", "El Messaoudi"],
        "Mascara": ["Mascara", "Oued El Abtal", "Tizi", "Sidi Ali", "Moulay Larbi", "El Bordj", "Bouhanifia", "Oued El Hachèche", "Sidi Chahmi", "Oued Sly", "El Kerma", "Hachem", "Aïn Fares", "Boudouaou", "Sidi Bel Abbès", "Mekhadma", "El Harrouch", "El Mahmel"],
        "Ouargla": ["Ouargla", "Hassi Messaoud", "Touggourt", "In Guezzam", "El Oued", "Sidi Aïch", "Aïn Beïda", "N'Goussa", "El Meniaa", "Bordj Omar Driss", "El Golea", "Messaoudi", "Mekhadma", "Oued El Athmania", "El Oued El Khalil"],
        "Oran": ["Oran", "Arzew", "Aïn El Turck", "Es Sénia", "Bir El Djir", "Bethioua", "Sidi Chami", "Aïn El Bya", "Mers El Kébir", "Chlef", "Moulay Slissen", "Oued Tlélat", "Sidi Bel Abbès", "Aïn Témouchent", "Tiaret", "Mascara", "El Kerma", "Les Planteurs"],
        "El Bayadh": ["El Bayadh", "Aïn El Hadjel", "Bougtob", "El Hassi", "Aïn Kheltoum", "Beidha", "Chebli", "M'Rik", "Sidi Khaled", "El Golea", "Oued El Ghoul", "Bordj El Hissi", "Guemar", "Zoubiria"],
        "Illizi": ["Illizi", "In Salah", "In Guezzam", "Touggourt", "El M'Ghair", "El Meniaa", "Oued El Athmania"],
        "Bordj Bou Arreridj": ["Bordj Bou Arreridj", "Aïn Taghrout", "Mansoura", "Aïn El Hadjar", "Boudouaou", "Chlef", "El Hamel", "Tazoult", "El Hassi", "Boumahra", "M'chedallah", "El Hachem", "Aïn El Kebira", "Djebahia", "Aïn Oulmene"],
        "Boumerdès": ["Boumerdès", "Dellys", "Zemmouri", "Khemis El Khechna", "Boudouaou", "Tizi Rached", "Bordj Menaïel", "Aïn Boudinar", "Sidi Daoud", "El Kseur", "Naciria", "Oued Sebaa", "Tizi Gheniff", "Isser", "Boudoua", "Aïn Defla"],
        "El Tarf": ["El Tarf", "Boudjellil", "Aïn El Assel", "Aïn Kerma", "El Kala", "Zerizer", "Chorfa", "El Madi", "Bouhadjar", "Seraïd", "Tala", "Raml El Ali", "Zouggar", "Ben M'hidi", "Ouled Rahmoune"],
        "Tindouf": ["Tindouf", "Oum El Assel", "Fderik", "Zouerat", "Touil", "Derrag", "El Menzel"],
        "Tissemsilt": ["Tissemsilt", "Sidi Slimane", "Aïn Deheb", "Lardjem", "Mezghena", "Khemisti", "Boudouaou", "Hadjera", "Sidi Mansour", "Bengana", "Khemis El Khechna", "Messaoudi", "Chabha", "Ouled El Bahri"],
        "El Oued": ["El Oued", "Oum Laâgrez", "Ouargla", "El M'ghair", "M'daourouch", "Aïn Beïda", "Oum El Bouaghi", "Sidi Khaled", "Ghidma", "Raïs", "Hassi El Ghella", "Tataouine", "Berriane", "Tebessa", "Touggourt"],
        "Khenchela": ["Khenchela", "Aïn Djasser", "Ouled Rechache", "Messaoud", "Tazrouk", "Bouhmama", "El Hassi", "Benhar", "Hadjera", "El Ksar", "Sidi Aïch", "Bougara", "Djemila", "El Eulma", "Oued Zenati"],
        "Souk Ahras": ["Souk Ahras", "M’Cheria", "Boudouaou", "Aïn Soltane", "El Heddada", "Djemila", "Sidi Aïch", "Gourine", "El Hadjar", "Bougara", "Mechraâ", "Mellala", "Oued Z'hor", "Sidi Khelifa", "Ben Azzouz"],
        "Tipaza": ["Tipaza", "Aïn Taghrout", "Bou Ismail", "Cherchell", "Zéralda", "Mehdia", "Koléa", "Sidi Ghiles", "Aïn Benian", "Fouka", "Boudouaou", "Aïn Taya", "Sidi Rached", "Menkouba", "El Marsa"],
        "Mila": ["Mila", "Tala Hamza", "Oued El Djemaa", "Boudouaou", "Tizi Ouzou", "Aïn Beïda", "Oued Sly", "El Arrouch", "Draâ El Mizan", "Toudja", "El Madher", "Mekla", "Boudouaou", "M'chedallah", "Aïn Zada"],
        "Aïn Defla": ["Aïn Defla", "El Amria", "Miliana", "Theniet El Had", "El Khemis", "Aïn Lehdjar", "Bou Saâda", "Djerma", "Bordj El Kiffan", "M'chedallah", "Aïn Tarchich", "Khemis El Khechna", "Sidi Laâziz", "Bouira", "Medea"],
        "Naâma": ["Naâma", "Aïn Sefra", "Moghrar", "Chéria", "Tadmit", "Tazoult", "Tlemcen", "Boukhadra", "Khamis El Khechna", "El Aïoun", "Boudoua", "El Ksar", "Sidi Ben Ali", "El Menzel", "Khenchela"],
        "Aïn Témouchent": ["Aïn Témouchent", "Aïn El Arba", "El Amria", "Oued El Djemaa", "Boudoua", "Ouled Kaddour", "Sidi Ben Adda", "El Khemis", "Sidi Ben Ali", "Chahbounia", "Boudouaou", "El Malah", "Tiaret", "Bordj Bou Arreridj"],
        "Ghardaïa": ["Ghardaïa", "Berriane", "El Meniaa", "Melika", "Sidi Khaled", "Metlili", "El Ksar", "Nouaili", "Zousfana", "Aïn El Atig", "Ouled Sidi Cheikh", "Boudouaou", "El M'Ghair", "Rhoufi", "Aïn Benian"],
        "Relizane": ["Relizane", "Aïn Tarik", "El Hadaïk", "Malmort", "Aïn Benian", "Khemis El Khechna", "Sidi Lamine", "Sidi Rached", "Boudoua", "El Aïoun", "M'daourouch", "Tiaret", "Khemisti", "Boudouaou", "Mekla"],
        "Timimoun": ["Timimoun", "Ksar El Hirane", "Tachenguet", "El Ouata", "El Meniaa", "Ouled Aissa", "Boudouaou", "Aïn Azel", "Sidi Aïssa", "El Goumi", "Tindouf"],
        "Bordj Badji Mokhtar": ["Bordj Badji Mokhtar", "Oum El Assel", "Ouled Mohamed", "Sidi Abderrahmane", "El Khroub", "El Milia", "Fougala", "Berriane"],
        "Ouled Djellal": ["Ouled Djellal", "El Oued", "Sidi Aïcha", "Bou Saâda", "Hassi El Ghella", "Ouargla", "Tébessa", "El Ksar", "Chréa", "Boudouaou", "Medea"],
        "Oum El Bouaghi" : ["Oum El Bouaghi" , "Aïn Babouche","Aïn Beïda","Aïn Diss","Aïn Fakroun","Aïn Kercha","Aïn M'lila","Behir Chergui","Berriche","Dhalaa","El Amiria","El Belala","El Djazia","El Fedjoudj Boughrara Saoudi","Fkirina","Hanchir Toumghani","Ksar Sbahi","Meskiana","Oued Nini","Ouled Gacem","Ouled Hamla","Ouled Zouai","Sigus","Souk Naamane","Zorg"],
        "Béni Abbès": ["Béni Abbès", "El Ouata", "Sidi Khaled", "Aïn Benian", "Rhoufi", "Boudouaou", "Tiaret", "Tissemsilt", "Bordj Bou Arreridj", "Oued Zenati"],
        "In Salah": ["In Salah", "El Meniaa", "Tamanrasset", "Ouargla", "El Oued", "Bordj Bou Arreridj", "Oued Zenati", "Boudouaou", "Khenchela"],
        "In Guezzam": ["In Guezzam" , "Tin Zouatine"],
        "Ben Nacer": ["Ben Nacer", "Blida Omar", "Alia", "El Hjira", "Megarine", "El Mangar", "Nuzla", "Sidi Slimane", "Tayebat", "Tamanrasset", "Tebsebt", "Touggourt", "Zawiat Al Abidia"],
        "Djanet": ["Djanet" , "Bordj Houas"],
        "Djamaa": ["Djamaa", "El Meghaier", "Merara", "Oum El Touyour", "Sidi Amar", "Sidi Khalil", "Astil", "Tendla"],
        "El Meniaa": ["El Meniaa", "Hassi El Ghara", "Hassi El Fahl"]

        }



        def com1Val2(event):
            Communes2=[]
            Val2=combobox4.get()
            for i in tab2[Val2]:
                Communes2.append(i)
                combobox5['values'] = Communes2  
                if Communes2: 
                    combobox5.set(Communes2[0])
            return Communes2



        combobox4.bind("<<ComboboxSelected>>",com1Val2)






        def afficher_donnees_par_ville_et_commune():
            if(combobox4.get() == "" or combobox5.get() == ""):
                    
                labelComVide = tk.Label(fenetre_table, text="Les champs ne peut pas être vides", font=("Pappins", 15),bg="red",fg="white",width=30)
                labelComVide.grid(row=6, column=1, columnspan=2,pady=5)
            else:
                try:
                    conn = pymysql.connect(
                        host="localhost",
                        user="root",
                        password="",
                        database="location_appartement"
                    )
                    
                    print("Connexion réussie.")
                except MySQLError as e:
                    
                    messagebox.showerror("Erreur",f"Erreur de connexion à la base de données : {e}")

                    return
    
                try:

                    requete = "SELECT nom, prenom, date_naissance, email, num_tel, nin, ville, commune, type_appartement FROM utilisateurs WHERE ville = %s AND commune = %s"

                
                    ville=combobox4.get()
                    commune=combobox5.get()
                    valeurs = (ville, commune)
                    cursor = conn.cursor()
                    cursor.execute(requete, valeurs)
                    resultats = cursor.fetchall()

        

        
                    colonnes = ("Nom", "Prénom", "Date de Naissance", "Email", "Num Tel", "NIN", "Ville", "Commune", "Type Appartement")
                    style = ttk.Style()
                    style.configure("Custom.Treeview.Heading", background="#1743e3", foreground="white", font=("Pappins", 10,"bold"))
                
                    style.configure("Custom.Treeview", background="#e6f2ff", foreground="black", font=("Pappins", 9))
                    
                    table = ttk.Treeview(fenetre_table, columns=colonnes, show="headings", style="Custom.Treeview")

        
                    for col in colonnes:
                        table.heading(col, text=col)
                        table.column(col, width=120, anchor="center")

        
                    for ligne in resultats:
                        table.insert("", tk.END, values=ligne)

        
                    table.grid(row=6, column=0, columnspan=4, pady=5)

        
                    cursor.close() 
                    conn.close() 

                except MySQLError as e:
                    print(f"Erreur lors de l'exécution de la requête : {e}")
                    conn.close()



        def Supprimer():
            fenetreSupprimer = tk.Tk()
            fenetreSupprimer.title("Supprimer")
            fenetreSupprimer.geometry("600x300")
            fenetreSupprimerLabel1 = tk.Label(fenetreSupprimer, text="Entrez le nin de la personne que vous souhaitez supprimer", font=("Pappins", 10,"bold"),bg="green",fg="white",width=50)
            fenetreSupprimerLabel1.pack(pady=10)
            fenetreSupprimerentry1 = tk.Entry(fenetreSupprimer,width=70, font=("Pappins", 15),bg="white",highlightthickness=2,highlightbackground="#1743e3",highlightcolor="#1743e3",bd=0)
            fenetreSupprimerentry1.pack(pady=10,padx=10)

            fenetreSupprimerLabel2 = tk.Label(fenetreSupprimer, text="", font=("Pappins", 10,"bold"),fg="white",width=40)
            fenetreSupprimerLabel2.pack(pady=10)
            def recup_nin():

                NinValeur=fenetreSupprimerentry1.get()
                if NinValeur=="":
                    
                    fenetreSupprimerLabel2.config(text="Le nin ne doit pas etre vide",bg="red")

                elif not re.match(r"^\d{12}$", NinValeur):
                    fenetreSupprimerLabel2.config(text="Le nin n'est pas valide. Il doit comporter 12 chiffres.",bg="red")
                    
                else:
                    try: 
    
                        conn = connector_DB()
                        if conn:
                            try:
            
                                requete_suppression = "DELETE FROM utilisateurs WHERE nin = %s"
                                executer_requete(conn, requete_suppression, (NinValeur,))

            
                                conn.close()

        
                                messagebox.showinfo("info", "L'utilisateur a été supprimé avec succès.")
                            except Exception as e:
        
                                messagebox.showerror("Erreur", f"Erreur lors de la suppression des données : {e}")
                        else:
                            messagebox.showerror("Erreur", "La connexion à la base de données a échoué.")
                    except Exception as e:
    
                        messagebox.showerror("Erreur", f"Erreur lors de la validation ou connexion : {e}")
                fenetreSupprimerentry1.delete(0, 'end')


            Click= tk.Button(fenetreSupprimer, text="Click", font=("Pappins", 12,"bold"),bg="#1743e3",fg="white",command=recup_nin)
            Click.pack(pady=10)





        def Modifier():
            fenetreModifier = tk.Tk()
            fenetreModifier.title("Modifier")
            fenetreModifier.geometry("600x400")

            fenetreModifierLabel1 = tk.Label(fenetreModifier, text="Entrez le nin de la personne que vous souhaitez modifier", font=("Pappins", 10,"bold"),bg="green",fg="white",width=50)
            fenetreModifierLabel1.pack(pady=10)
            fenetreModifierentry1 = tk.Entry(fenetreModifier,width=70, font=("Pappins", 15),bg="white",highlightthickness=2,highlightbackground="#1743e3",highlightcolor="#1743e3",bd=0)
            fenetreModifierentry1.pack(pady=10,padx=10)

            fenetreModifierLabel2 = tk.Label(fenetreModifier, text="Entrez le champ que vous souhaitez modifier", font=("Pappins", 10,"bold"),bg="green",fg="white",width=50)
            fenetreModifierLabel2.pack(pady=10)
            fenetreModifierentry2=ttk.Combobox(fenetreModifier, values=["nom","prenom","date_naissance","email","num_tel","nin","ville","commune","type_appartement"], state="readonly", font=("Pappins", 15),width=69, style="TCombobox")
            fenetreModifierentry2.pack(pady=10,padx=10)
            


            fenetreModifierLabel3 = tk.Label(fenetreModifier, text="Entrez la nouvelle valeur", font=("Pappins", 10,"bold"),bg="green",fg="white",width=50)
            fenetreModifierLabel3.pack(pady=10)
            fenetreModifierentry3 = tk.Entry(fenetreModifier,width=70, font=("Pappins", 15),bg="white",highlightthickness=2,highlightbackground="#1743e3",highlightcolor="#1743e3",bd=0)
            fenetreModifierentry3.pack(pady=10,padx=10)

            msg = tk.Label(fenetreModifier, text="", font=("Pappins", 10,"bold"),fg="white",width=50)
            msg.pack(pady=10)


            def modf():
                Modifierentry1Val=fenetreModifierentry1.get()
                Modifierentry1Va2=fenetreModifierentry2.get()
                Modifierentry1Va3=fenetreModifierentry3.get()


                if Modifierentry1Val=="" or Modifierentry1Va2=="" or Modifierentry1Va3=="":
                    
                    msg.config(text="Les champs ne doivent pas être vides",bg="red")

                elif not re.match(r"^\d{12}$", Modifierentry1Val):
                    msg.config(text="Le nin n'est pas valide. Il doit comporter 12 chiffres.",bg="red")
                
                elif Modifierentry1Va2=="nom":
                    if len(Modifierentry1Va3) < 3 or len(Modifierentry1Va3) > 30:
                        
                        msg.config(text="Le nom doit avoir entre 3 et 30 caractères.",bg="red")
                    if not re.match(r"^[A-Za-zéèàêâôîûçÉÈÀÊÂÔÎÛÇ ]+$", Modifierentry1Va3):
                        msg.config(text="Le nom ne doit contenir que des lettres.",bg="red")
                        
                elif Modifierentry1Va2=="prenom":
                    if len(Modifierentry1Va3) < 3 or len(Modifierentry1Va3) > 30:
                        msg.config(text="Le prénom doit avoir entre 3 et 30 caractères.",bg="red")
                        
                    if not re.match(r"^[A-Za-zéèàêâôîûçÉÈÀÊÂÔÎÛÇ ]+$", Modifierentry1Va3):
                        msg.config(text="Le prénom ne doit contenir que des lettres.",bg="red")

                        
                elif Modifierentry1Va2=="date_naissance":
                    if not re.match(r"^(0?[1-9]|[12][0-9]|3[01])/(0?[1-9]|1[0-2])/\d{4}$", Modifierentry1Va3):
                        msg.config(text="La date de naissance n'est pas valide. Utilisez le format dd/mm/yyyy, les jours et mois peuvent être sans 0 avant.",bg="red")

                        

                    jour, mois, annee = map(int, Modifierentry1Va3.split('/'))

                    if annee <= 1900:
                        msg.config(text="L'année de naissance doit être supérieure à 1900.",bg="red")

                        

                    if mois < 1 or mois > 12:
                        msg.config(text="Le mois doit être entre 1 et 12.",bg="red")

                        

                    if jour < 1 or jour > 31:
                        msg.config(text="Le jour doit être entre 1 et 31.",bg="red")
                        
                elif Modifierentry1Va2=="email":
                    if not re.match(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", Modifierentry1Va3):
                        msg.config(text="L'adresse email n'est pas valide.",bg="red")

                        
                elif Modifierentry1Va2=="num_tel":
                    if not re.match(r"^0\d{9}$", Modifierentry1Va3):
                        msg.config(text="Le numéro de téléphone n'est pas valide. Il doit commencer par 0 et comporter 9 chiffres.",bg="red")
                        
                elif Modifierentry1Va2=="nin":
                    if not re.match(r"^\d{12}$", Modifierentry1Va3):
                        msg.config(text="Le nin n'est pas valide. Il doit comporter 12 chiffres.",bg="red")
                        

                    
                        



                else:
                    
                    msg.config(text="",bg="white")
                    conn = connector_DB()
                    if conn:
                        try:
                            requete = f"""
                            UPDATE utilisateurs
                            SET {Modifierentry1Va2} = %s
                            WHERE nin = %s;
                            """
                            valeurs = (Modifierentry1Va3, Modifierentry1Val)
    
                            cursor = conn.cursor()
                            cursor.execute(requete, valeurs)
    
                            if cursor.rowcount == 0:
                                messagebox.showerror("Erreur", "Le NIN spécifié n'existe pas dans la base de données.")
                            else:
                                conn.commit()
        
    
                                entry1.delete(0, 'end')
                                entry2.delete(0, 'end')
                                entry3.delete(0, 'end')
                                entry4.delete(0, 'end')
                                entry5.delete(0, 'end')
                                entry6.delete(0, 'end')
                                combobox1.set("")
                                combobox3.set("")
                                combobox2.set("")
                                messagebox.showinfo("Succès", "Les données ont été mises à jour avec succès.")
    
                            conn.close()

                        except Exception as e:
                            messagebox.showerror("Erreur", f"Erreur lors de l'envoi des données : {e}")



                    


            Click= tk.Button(fenetreModifier, text="Click", font=("Pappins", 12,"bold"),bg="#1743e3",fg="white",command=modf)
            Click.pack(pady=10)



        Modbutton= tk.Button(fenetre_table, text="Modifier", font=("Pappins", 12,"bold"),bg="green",fg="white",width=30,command=Modifier)
        Modbutton.grid(row=7, column=1, columnspan=2, pady=5)
        Supbutton= tk.Button(fenetre_table, text="Supprimer", font=("Pappins", 12,"bold"),bg="yellow",fg="black",width=30,command=Supprimer)
        Supbutton.grid(row=8, column=1, columnspan=2, pady=5)
        Fermbutton= tk.Button(fenetre_table, text="Fermer", font=("Pappins", 12,"bold"),bg="red",fg="white",width=30,command=fenetre_table.destroy)
        Fermbutton.grid(row=9, column=1, columnspan=2, pady=5)





        Gobutton= tk.Button(fenetre_table, text="Go", font=("Pappins", 12,"bold"),bg="#1743e3",fg="white",width=30,command=afficher_donnees_par_ville_et_commune)
        Gobutton.grid(row=5, column=1, columnspan=2, pady=10)







def FonctionPrincipal():
    
    nom = entry1.get()
    prenom = entry2.get()
    date_naissance = entry3.get()
    email = entry4.get()
    num_tel = entry5.get()
    nin = entry6.get()
    ville = combobox1.get()
    commune = combobox3.get()
    type_appartement = combobox2.get()

    if (Valider(nom,prenom,email,num_tel,date_naissance,nin)):
        

        conn = connector_DB()
        if conn:
            try:
                requete = """
                INSERT INTO utilisateurs (nom, prenom, date_naissance, email, num_tel, nin, ville, commune, type_appartement)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
                valeurs = (nom, prenom, date_naissance, email, num_tel, nin, ville, commune, type_appartement)
                executer_requete(conn, requete, valeurs)
                conn.close()
                entry1.delete(0, 'end')
                entry2.delete(0, 'end')
                entry3.delete(0, 'end')
                entry4.delete(0, 'end')
                entry5.delete(0, 'end')
                entry6.delete(0, 'end')
                combobox1.set("")
                combobox3.set("")
                combobox2.set("")
            except Exception as e:
                messagebox.showerror("Erreur",f"Erreur lors de l'envoi des données : {e}")




def Effacer():
    entry1.delete(0, 'end')
    entry2.delete(0, 'end')
    entry3.delete(0, 'end')
    entry4.delete(0, 'end')
    entry5.delete(0, 'end')
    entry6.delete(0, 'end')
    combobox1.set("")
    combobox3.set("")
    combobox2.set("")


button1 = tk.Button(fenetre, text= "Demander une appartement", font=("Pappins", 12,"bold"),bg="#1743e3",fg="white",command=FonctionPrincipal)
button1.grid(row=11, column=1,pady=5)
button2= tk.Button(fenetre, text="Afficher les donnees", font=("Pappins", 12,"bold"),bg="#1743e3",fg="white", command=afficher_table_donnees)
button2.grid(row=11, column=0, pady=5)
button3= tk.Button(fenetre, text="Fermer", font=("Pappins", 12,"bold"),bg="red",fg="white",command=fenetre.destroy)
button3.grid(row=12, column=1, pady=5)
button4= tk.Button(fenetre, text="Effacer", font=("Pappins", 12,"bold"),bg="#1743e3",fg="white",command=Effacer)
button4.grid(row=12, column=0, pady=5)









ButtomLabel = tk.Label(fenetre, 
        text="🙂 All rights reserved 🙂", 
        fg="white", 
        font=("Pappins",13,"bold"),
        bg="red", 
        width=136, 
        height=1, 
        anchor="center") 
ButtomLabel.grid(row=13, column=0,columnspan=4)

fenetre.mainloop()



