from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle
from kivy.uix.image import Image
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.spinner import Spinner
import re
from kivy.uix.popup import Popup
import pymysql
from pymysql import MySQLError
from datetime import datetime


# Popup message
def show_message(self, msg):
    popup = Popup(
        title="Erreur",
        content=Label(text=msg),
        size_hint=(0.6, 0.4)
    )
    popup.open()


# Connect to MySQL database
def connector_DB():
    try:
        conn = pymysql.connect(
            host="localhost",
            user="root",
            password="",
            database="location_appartement"
        )
        print("Information", "Connexion réussie")
        return conn
    except Exception as e:
        print("Erreur", f"Erreur de connexion : {e}")
        return None


# Execute SQL query
def executer_requete(conn, requete, valeurs):
    try:
        cursor = conn.cursor()
        cursor.execute(requete, valeurs)
        conn.commit()
        print("Information", "Requête exécutée avec succès.")
    except MySQLError as e:
        print("Erreur", f"Erreur lors de l'exécution de la requête : {e}")


class fenetre(App):
    def build(self):
        Window.size = (360, 640)

        # Main layout
        root_layout = FloatLayout()

        # Background image
        background_image = Image(source="MobileBackground.jpg", allow_stretch=True, keep_ratio=False, size_hint=(1, 1), pos_hint={"x": 0, "y": 0})
        root_layout.add_widget(background_image)

        # Content layout
        content_layout = BoxLayout(orientation='vertical', size_hint=(1, 0.7), padding=10, spacing=5, pos_hint={"x": 0, "y": 0.3})

        # Header label
        label_layout = BoxLayout(orientation='horizontal', size_hint=(1, 0.1), padding=5, spacing=5)
        label = Label(
            text="Bienvenue sur l'application de location d'appartement",
            size_hint=(1, 1),
            color=(1, 1, 1, 1),
            font_size=13,
            font_name="arial",
            halign="center",
            valign="middle"
        )

        # Label background
        with label.canvas.before:
            Color(0.0902, 0.2627, 0.8902, 1)
            self.rect = Rectangle(size=label.size, pos=label.pos)

        label.bind(size=self.update_rect, pos=self.update_rect)
        label_layout.add_widget(label)
        content_layout.add_widget(label_layout)

        # Form message
        form_message_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=30, padding=5)
        message_label = Label(
            text="Veuillez remplir le formulaire suivant :",
            size_hint=(1, 1),
            color=(1, 0, 0, 1),
            font_size=16,
            font_name="arial",
            halign="center",
            valign="middle"
        )
        form_message_layout.add_widget(message_label)
        content_layout.add_widget(form_message_layout)

        # Input fields layout
        fields_layout = BoxLayout(orientation='vertical', size_hint=(1, 0.6), spacing=5, padding=[10, 0, 10, 0])

        # Form fields
        self.text_input1 = TextInput(hint_text="Entrez le nom", size_hint=(1, None), height=30, multiline=False)
        self.text_input2 = TextInput(hint_text="Entrez le prenom", size_hint=(1, None), height=30, multiline=False)
        self.text_input3 = TextInput(hint_text="Entrez le Date de naissance", size_hint=(1, None), height=30, multiline=False)
        self.text_input4 = TextInput(hint_text="Entrez l'Email", size_hint=(1, None), height=30, multiline=False)
        self.text_input5 = TextInput(hint_text="Entrez le Num Tel", size_hint=(1, None), height=30, multiline=False)
        self.text_input6 = TextInput(hint_text="Entrez le NIN", size_hint=(1, None), height=30, multiline=False)

        fields_layout.add_widget(self.text_input1)
        fields_layout.add_widget(self.text_input2)
        fields_layout.add_widget(self.text_input3)
        fields_layout.add_widget(self.text_input4)
        fields_layout.add_widget(self.text_input5)
        fields_layout.add_widget(self.text_input6)

        # Spinner for city
        options_ville = [
            "Adrar", "Chlef", "Laghouat", "Oum El Bouaghi", "Batna", "Béjaïa", "Biskra", "Béchar",
            "Blida", "Bouira", "Tamanrasset", "Tébessa", "Tiaret", "Tizi Ouzou", "Alger", "Djelfa",
            "Jijel", "Sétif", "Saïda", "Skikda", "Sidi Bel Abbès", "Annaba", "Guelma", "Constantine",
            "Médéa", "Mostaganem", "M'Sila", "Mascara", "Ouargla", "Oran", "El Bayadh", "Illizi",
            "Bordj Bou Arreridj", "Boumerdès", "El Tarf", "Tindouf", "Tissemsilt", "El Oued", "Khenchela",
            "Souk Ahras", "Tipaza", "Mila", "Aïn Defla", "Naâma", "Aïn Témouchent", "Ghardaïa", "Relizane",
            "Timimoun", "Bordj Badji Mokhtar", "Ouled Djellal", "Béni Abbès", "In Salah", "In Guezzam",
            "Touggourt", "Djanet", "El Meghaier", "El Meniaa"
        ]
        self.spinner_ville = Spinner(
            text="Entrez la Ville",
            values=options_ville,
            size_hint=(1, None),
            height=30
        )
        fields_layout.add_widget(self.spinner_ville)

        # Commune input
        self.commune_input = TextInput(hint_text="Entrez la Commune", size_hint=(1, None), height=30, multiline=False)
        fields_layout.add_widget(self.commune_input)

        # Apartment type spinner
        self.spinner_type_appartement = Spinner(
            text="Entrez le Type d'appartement",
            values=["F2", "F3", "F4"],
            size_hint=(1, None),
            height=30,
        )
        fields_layout.add_widget(self.spinner_type_appartement)
        content_layout.add_widget(fields_layout)

        root_layout.add_widget(content_layout)

        # Buttons layout
        button_layout = GridLayout(cols=2, size_hint=(1, 0.2), spacing=10, padding=[10, 10, 10, 10], pos_hint={"x": 0, "y": 0})

        button1 = Button(text="Demander une appart", size_hint=(1, 1), background_color=(23/255, 67/255, 227/255, 1), color=(1, 1, 1, 1))
        button2 = Button(text="Afficher les donnees", size_hint=(1, 1), background_color=(23/255, 67/255, 227/255, 1), color=(1, 1, 1, 1))
        button3 = Button(text="Fermer", size_hint=(1, 1), background_color=(23/255, 67/255, 227/255, 1), color=(1, 1, 1, 1))
        button4 = Button(text="Effacer", size_hint=(1, 1), background_color=(23/255, 67/255, 227/255, 1), color=(1, 1, 1, 1))

        button1.bind(on_press=self.FonctionPrincipal)
        button2.bind(on_press=self.ouvrir_fenetre)
        button3.bind(on_press=self.fermer)
        button4.bind(on_press=self.effacer)

        button_layout.add_widget(button1)
        button_layout.add_widget(button2)
        button_layout.add_widget(button3)
        button_layout.add_widget(button4)

        root_layout.add_widget(button_layout)

        return root_layout

    # Update label background rectangle
    def update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size

    # Clear all inputs
    def effacer(self, instance):
        self.text_input1.text = ""
        self.text_input2.text = ""
        self.text_input3.text = ""
        self.text_input4.text = ""
        self.text_input5.text = ""
        self.text_input6.text = ""
        self.commune_input.text = ""

    # Exit app
    def fermer(self, instance):
        self.stop()

    # Main function: validate and insert into DB
    def FonctionPrincipal(self, instance):
        nom = self.text_input1.text.strip()
        prenom = self.text_input2.text.strip()
        date_naissance = self.text_input3.text.strip()
        email = self.text_input4.text.strip()
        num_tel = self.text_input5.text.strip()
        nin = self.text_input6.text.strip()
        ville = self.spinner_ville.text.strip()
        commune = self.commune_input.text.strip()
        type_appartement = self.spinner_type_appartement.text.strip()

        errors = []

        if not nom.isalpha():
            errors.append("Nom invalide, Lettres uniquement")
        if not prenom.isalpha():
            errors.append("Prenom invalide, Lettres uniquement")

        try:
            datetime.strptime(date_naissance, '%Y-%m-%d')
        except ValueError:
            errors.append("Date de Naissance invalide (YYYY-MM-DD).")

        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, email):
            errors.append("Email invalide.")

        if not re.match(r'^\d{10}$', num_tel):
            errors.append("Numéro de Téléphone invalide, 10 numéros seulement")

        if not re.match(r'^\d{12}$', nin):
            errors.append("NIN invalide, Doit contenir 12 chiffres")

        if not ville:
            errors.append("Veuillez sélectionner une ville.")
        if not commune:
            errors.append("Veuillez saisir une commune.")
        if not nom.isalpha():
            errors.append("Commune invalide, Lettres uniquement")
        if not type_appartement:
            errors.append("Veuillez sélectionner un type d'appartement.")

        if errors:
            show_message("Erreurs de validation", "\n".join(errors))
        else:
            try:
                conn = connector_DB()
                if conn:
                    requete = """
                    INSERT INTO utilisateurs
                    (nom, prenom, date_naissance, email, num_tel, nin, ville, commune, type_appartement)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """
                    valeurs = (nom, prenom, date_naissance, email, num_tel, nin, ville, commune, type_appartement)
                    executer_requete(conn, requete, valeurs)
                    show_message("Succès", "Opération effectuée avec succès.")
            except Exception as e:
                show_message("Erreur", f"Une erreur s'est produite : {str(e)}")
            finally:
                if conn:
                    try:
                        conn.close()
                    except Exception as e:
                        show_message("Erreur", f"Erreur lors de la fermeture : {str(e)}")

    # Open popup to search data
    def ouvrir_fenetre(self, instance):
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        self.spinner = Spinner(
            text='Choisissez la wilaya',
            values=("Adrar", "Chlef", "Laghouat", "Oum El Bouaghi", "Batna", "Béjaïa", "Biskra", "Béchar",
                    "Blida", "Bouira", "Tamanrasset", "Tébessa", "Tiaret", "Tizi Ouzou", "Alger", "Djelfa",
                    "Jijel", "Sétif", "Saïda", "Skikda", "Sidi Bel Abbès", "Annaba", "Guelma", "Constantine",
                    "Médéa", "Mostaganem", "M'Sila", "Mascara", "Ouargla", "Oran", "El Bayadh", "Illizi",
                    "Bordj Bou Arreridj", "Boumerdès", "El Tarf", "Tindouf", "Tissemsilt", "El Oued", "Khenchela",
                    "Souk Ahras", "Tipaza", "Mila", "Aïn Defla", "Naâma", "Aïn Témouchent", "Ghardaïa", "Relizane",
                    "Timimoun", "Bordj Badji Mokhtar", "Ouled Djellal", "Béni Abbès", "In Salah", "In Guezzam",
                    "Touggourt", "Djanet", "El Meghaier", "El Meniaa"),
            size_hint=(None, None),
            size=(245, 44)
        )
        layout.add_widget(self.spinner)

        self.text_input = TextInput(hint_text='Entrer la Commune', size_hint=(1, 0.5), multiline=False)
        layout.add_widget(self.text_input)

        self.error_label = Label(text='', color=(1, 0, 0, 1), size_hint=(1, 0.5))
        layout.add_widget(self.error_label)

        button = Button(text='Afficher les donnees', size_hint=(1, 0.5))
        button.bind(on_press=self.display_data)
        layout.add_widget(button)

        close_button = Button(text="Fermer", size_hint=(1, 0.5))
        layout.add_widget(close_button)

        popup = Popup(
            title="Affichage des donnees",
            content=layout,
            size_hint=(0.8, 0.6),
        )

        close_button.bind(on_press=popup.dismiss)
        popup.open()
        return layout

    # Display search results
    def display_data(self, instance):
        wilaya = self.spinner.text
        commune = self.text_input.text

        if wilaya == 'Choisissez la wilaya':
            self.error_label.text = "Vous devez choisir une Wilaya !"
            return
        elif not commune:
            self.error_label.text = "Vous devez saisir une commune !"
            return
        else:
            self.error_label.text = ""

        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='',
            database='location_appartement'
        )

        try:
            with connection.cursor() as cursor:
                query = """
                SELECT nom, prenom, date_naissance, email, num_tel, nin, ville, commune, type_appartement 
                FROM utilisateurs 
                WHERE ville = %s AND commune = %s
                """
                cursor.execute(query, (wilaya, commune))
                results = cursor.fetchall()

                result_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
                result_layout.size_hint = (None, None)
                result_layout.width = 600
                result_layout.height = 400
                result_layout.pos_hint = {'center_x': 0.5, 'center_y': 0.5}

                if results:
                    for row in results:
                        result_text = (f"Nom: {row[0]}\nPrenom: {row[1]}\nDate de naissance: {row[2]}\n"
                                       f"Email: {row[3]}\nNuméro de téléphone: {row[4]}\nNIN: {row[5]}\n"
                                       f"Ville: {row[6]}\nCommune: {row[7]}\nType d'appartement: {row[8]}")
                        result_label = Label(text=result_text, size_hint_y=None, height=80)
                        result_layout.add_widget(result_label)
                else:
                    no_data_label = Label(text="Aucun utilisateur trouvé avec ces informations.", color=(1, 0, 0, 1), size_hint_y=None, height=40)
                    result_layout.add_widget(no_data_label)

                result_popup = Popup(
                    title="Résultats des Données",
                    content=result_layout,
                    size_hint=(None, None),
                    size=(600, 400)
                )
                result_popup.open()
        finally:
            connection.close()


if __name__ == "__main__":
    fenetre().run()
