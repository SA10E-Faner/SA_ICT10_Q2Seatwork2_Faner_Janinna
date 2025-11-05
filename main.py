from js import document

def get_value(id):
    return document.getElementById(id).value.strip()

def set_html(id, content):
    document.getElementById(id).innerHTML = content

def add_class(id, class_name):
    document.getElementById(id).classList.add(class_name)

def general_weighted_average(*args, **kwargs):

    # Get names
    first = get_value("first_name")
    last = get_value("last_name")

    subjects = {
        "Science": "science",
        "Math": "math",
        "English": "english",
        "Filipino": "filipino",
        "ICT": "ict",
        "PE": "pe"
    }

    grades = {}

    # Validate inputs
    for subject, field in subjects.items():
        value = get_value(field)
        if value == "":
            set_html("output", f"👑✨ Princess, please enter all royal grades! Missing: <b>{subject}</b>")
            return
        
        try:
            grades[subject] = float(value)
        except:
            set_html("output", "⚠️ Only magical numbers allowed, Princess 💕")
            return

    # Compute GWA
    gwa = sum(grades.values()) / len(grades)

    # Royal titles
    if gwa >= 95:
        title = "👑 Crown Princess Honors"
    elif gwa >= 90:
        title = "🎖 Royal Honor Student"
    elif gwa >= 85:
        title = "🌸 Noble Scholar"
    elif gwa >= 80:
        title = "💐 Court Scholar"
    else:
        title = "🌱 Princess in Training — Keep Shining!"

    summary_text = "\n".join([f"{sub}: {val}" for sub, val in grades.items()])

    set_html("student_info", f"<b>Princess:</b> {first} {last}")
    set_html("summary", summary_text)
    set_html("output", f"{title}<br>✨ GWA: <b>{gwa:.2f}</b> ✨")

    add_class("output", "show-scroll")
