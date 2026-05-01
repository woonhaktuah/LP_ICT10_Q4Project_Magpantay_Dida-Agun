from pyscript import document

list_visible = False

classmates = [
    {"name": "Nathan Abaca", "section": "10 Ruby", "subject": "Science"},
    {"name": "Thea Alavado", "section": "10 Ruby", "subject": "Math"},
    {"name": "Maiah Arenal", "section": "10 Ruby", "subject": "Music and SS"},
    {"name": "Anxela Aventajado", "section": "10 Ruby", "subject": "Music and SS"},
    {"name": "Gab Buhain", "section": "10 Ruby", "subject": "Art"},
    {"name": "Joo Carpio", "section": "10 Ruby", "subject": "SS"},
    {"name": "Caiomey Cenon", "section": "10 Ruby", "subject": "Snack time"},
    {"name": "Athena Cruz", "section": "10 Ruby", "subject": "TLE"},
    {"name": "Niko De Leon", "section": "10 Ruby", "subject": "PE"},
    {"name": "Chelsea De Peralta", "section": "10 Ruby", "subject": "SS"},
    {"name": "Jercey Del Barrio", "section": "10 Ruby", "subject": "English"},
    {"name": "Sittie Dida-agun", "section": "10 Ruby", "subject": "Math"},
    {"name": "Jarett Dumlao", "section": "10 Ruby", "subject": "Math"},
    {"name": "Jakob Estapia", "section": "10 Ruby", "subject": "TLE"},
    {"name": "Chloe Galope", "section": "10 Ruby", "subject": "SS"},
    {"name": "Urielle Galura", "section": "10 Ruby", "subject": "TLE"},
    {"name": "Aaron Guevarra", "section": "10 Ruby", "subject": "PE"},
    {"name": "Gelo Gurango", "section": "10 Ruby", "subject": "English"},
    {"name": "Ezra Lazo", "section": "10 Ruby", "subject": "SS"},
    {"name": "Jakob Liwag", "section": "10 Ruby", "subject": "SS and PE"},
    {"name": "Anika Magpantay", "section": "10 Ruby", "subject": "English and Science"},
    {"name": "Kaila Moyaen", "section": "10 Ruby", "subject": "Music"},
    {"name": "Xander Panuncialman", "section": "10 Ruby", "subject": "Math"},
    {"name": "Samantha Prowel", "section": "10 Ruby", "subject": "SS"},
    {"name": "Pio Ramos", "section": "10 Ruby", "subject": "PE"},
    {"name": "Katelyn Sannino", "section": "10 Ruby", "subject": "SS"},
    {"name": "Andrei Tecson", "section": "10 Ruby", "subject": "Dismissal"},
    {"name": "Hans Ulit", "section": "10 Ruby", "subject": "PE and SS"}
]

def show_list(event=None):
    global list_visible

    list_section = document.getElementById("listSection")
    output = document.getElementById("output")
    btn = document.querySelector(".show-btn")

    list_visible = not list_visible

    if list_visible:
        list_section.style.display = "block"
        btn.innerText = "Hide List"

        output.innerHTML = ""

        for c in classmates:
            output.innerHTML += f"""
            <p>I am {c['name']} from {c['section']}. My favorite subject is {c['subject']}.</p>
            """

    else:
        list_section.style.display = "none"
        btn.innerText = "Show List"


def add_classmate(event=None):
    name = document.getElementById("name").value.strip()
    section = document.getElementById("section").value.strip()
    subject = document.getElementById("subject").value.strip()

    if name and section and subject:
        classmates.append({
            "name": name,
            "section": section,
            "subject": subject
        })

        document.getElementById("name").value = ""
        document.getElementById("section").value = ""
        document.getElementById("subject").value = ""

        if list_visible:
            show_list()