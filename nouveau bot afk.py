
import pyautogui
import time
import tkinter as tk
import threading
#test
# ================= CONFIGURATION =================

# POSTIONS PREDEFINIES
POS_LANCEMENT = (248, 940)
POS_SORTIE = (1693, 68)
POS_TELEPORTATION = (1471, 182)
POS_LUCK_1 = (985, 779)
POS_LUCK_2 = (962, 486)


TEMPS_NORMAL = 7200       # 2 heures
TEMPS_TEST = 180          # 3 minutes

running = False
test_mode = False

stop_event = threading.Event()
auto_e_event = threading.Event()

auto_e_thread = None
bot_thread = None

pyautogui.FAILSAFE = True

# ================= INTERFACE =================

root = tk.Tk()
root.title("DARK VIRUS // CONTROL")
root.geometry("550x570")
root.configure(bg="#050505")
root.resizable(False, False)

GREEN = "#00ff66"
RED = "#ff003c"
DARK = "#050505"
GREY = "#151515"

title = tk.Label(
    root,
    text="DARK VIRUS",
    font=("Consolas", 30, "bold"),
    fg=GREEN,
    bg=DARK
)
title.pack(pady=15)

subtitle = tk.Label(
    root,
    text="// SYSTEM CONTROL PANEL //",
    font=("Consolas", 11),
    fg="#777777",
    bg=DARK
)
subtitle.pack()

status = tk.Label(
    root,
    text="SYSTEM : EN ATTENTE",
    font=("Consolas", 13, "bold"),
    fg=GREEN,
    bg=DARK
)
status.pack(pady=20)

timer_label = tk.Label(
    root,
    text="00:00:00",
    font=("Consolas", 25, "bold"),
    fg=GREEN,
    bg=DARK
)
timer_label.pack(pady=5)

# ================= FONCTIONS =================

def afficher_status(message, couleur=GREEN):
    root.after(
        0,
        lambda: status.config(text=message, fg=couleur)
    )


def afficher_temps(secondes):
    minutes, secondes = divmod(int(secondes), 60)
    heures, minutes = divmod(minutes, 60)

    texte = f"{heures:02}:{minutes:02}:{secondes:02}"

    root.after(
        0,
        lambda: timer_label.config(text=texte)
    )


def attendre(duree):
    for restant in range(duree, 0, -1):
        if stop_event.is_set():
            return True

        afficher_temps(restant)
        time.sleep(1)

    afficher_temps(0)
    return stop_event.is_set()


def appuyer_pendant(touche, duree):
    pyautogui.keyDown(touche)

    try:
        stop_event.wait(duree)
    finally:
        pyautogui.keyUp(touche)


# ================= AUTO E =================

def auto_e_loop():
    while auto_e_event.is_set() and not stop_event.is_set():
        pyautogui.press("e")
        time.sleep(0.2)


def activer_auto_e():
    global auto_e_thread

    if not auto_e_event.is_set():
        auto_e_event.set()

        auto_e_thread = threading.Thread(
            target=auto_e_loop,
            daemon=True
        )
        auto_e_thread.start()

        auto_button.config(
            text="AUTO E : ACTIVÉ",
            fg=GREEN
        )


def desactiver_auto_e():
    auto_e_event.clear()

    auto_button.config(
        text="AUTO E : DÉSACTIVÉ",
        fg=RED
    )


def toggle_auto_e():
    if auto_e_event.is_set():
        desactiver_auto_e()
    else:
        activer_auto_e()



# ================= BOT =================
def sortie_game():

    if stop_event.is_set():
        return False

    pyautogui.press("esc")

    if attendre(1):
        return False

    pyautogui.moveTo(*POS_SORTIE)

    if attendre(1):
        return False

    pyautogui.click(*POS_SORTIE)

    if attendre(1):
        return False

    pyautogui.press("t")

    if attendre(1):
        return False

    pyautogui.click(*POS_TELEPORTATION)

    if attendre(60):
        return False

    pyautogui.click(button="left")


def lancer_sequence(duree):
    global running

    while not stop_event.is_set():

        # ETAPE
        afficher_status("ETAPE 1 : LANCEMENT")

        if attendre(3):
            break

        pyautogui.moveTo(*POS_LANCEMENT)

        # ETAPE
        afficher_status("ETAPE 2 : CLIC")

        if attendre(2):
            break

        pyautogui.click(button="left")

        # ETAPE
        afficher_status("ETAPE 3 : ATTENTE 60S")

        if attendre(60):
            break

        # ETAPE
        afficher_status("ETAPE 4 : 10 APPUIS SUR Z")

        for i in range(10):
            if stop_event.is_set():
                break
            pyautogui.press("z")

        # ETAPE
        afficher_status("ETAPE 5 : ATTENTE 5S")

        if attendre(5):
            break





#######################################




        # ETAPE Z 3sec
        afficher_status("ETAPE 6 : Z PENDANT 3S")
        
        appuyer_pendant("z", 3)
        
        if stop_event.is_set():
            break

        # ETAPE Q 0.75s
        afficher_status("ETAPE 7 : Q PENDANT 0.75S")

        appuyer_pendant("q", 0.75)

        if stop_event.is_set():
            break

        # ETAPE
        afficher_status("ETAPE 8 : 1 APPUI SUR E")

        for i in range(1):
            if stop_event.is_set():
                break
            pyautogui.press("e")

        # ETAPE aller a pos_luck1
        afficher_status("ETAPE 9 : ALLER A LUCK 1")
        pyautogui.moveTo(POS_LUCK_1)
        pyautogui.click(button='left')


        # ETAPE aller a pos_luck2
        afficher_status("ETAPE 10 : ALLER A LUCK 2")
        pyautogui.moveTo(POS_LUCK_2)
        pyautogui.click(button='left')

        # ETAPE appuyer echap 
        pyautogui.click(button='echap')








#################################################@






        # ETAPE 
        afficher_status("ETAPE 5 : S PENDANT 5.5S")

        appuyer_pendant("s", 5.5)

        if stop_event.is_set():
            break


        # ETAPE
        afficher_status("ETAPE 6 : Q PENDANT 25S")

        appuyer_pendant("q", 25)

        if stop_event.is_set():
            break

        # ETAPE
        afficher_status("ETAPE 7 : SHIFT + CLIC DROIT")

        pyautogui.press("shift")
        pyautogui.click(button="right")

        # ETAPE
        afficher_status("ETAPE 8 : AUTO E ACTIVÉ")

        activer_auto_e()

        # ETAPE
        afficher_status("ETAPE 9 : ATTENTE")

        if attendre(duree):
            break

        # ETAPE
        afficher_status("ETAPE 10 : ARRÊT AUTO E")

        desactiver_auto_e()

        if stop_event.is_set():
            break

        # ETAPE
        resultat = sortie_game()
        if stop_event.wait(1):
            break

        pyautogui.moveTo(*POS_TELEPORTATION)
        pyautogui.click(button="left")

        # ATTENTE 1 MINUTE
        afficher_status("RETOUR : ATTENTE 60S")

        if attendre(60):
            break

        # RECOMMENCER
        afficher_status("REDÉMARRAGE DU CYCLE", GREEN)

    desactiver_auto_e()

    running = False

    afficher_status("SYSTEME : ARRÊTÉ", RED)
    afficher_temps(0)

    root.after(
        0,
        lambda: launch_button.config(state="normal")
    )
    root.after(
        0,
        lambda: test_button.config(state="normal")
    )


# ================= LANCEMENT =================

def demarrer_bot(test=False):
    global running, bot_thread

    if running:
        return

    running = True
    stop_event.clear()

    launch_button.config(state="disabled")
    test_button.config(state="disabled")

    duree = TEMPS_TEST if test else TEMPS_NORMAL

    bot_thread = threading.Thread(
        target=lancer_sequence,
        args=(duree,),
        daemon=True
    )

    bot_thread.start()


def arreter_bot():
    global running

    stop_event.set()
    auto_e_event.clear()

    afficher_status("ARRÊT DEMANDÉ...", RED)


# ================= BOUTONS =================

def creer_bouton(texte, commande, couleur=GREEN):

    return tk.Button(
        root,
        text=texte,
        command=commande,
        font=("Consolas", 12, "bold"),
        fg=couleur,
        bg=GREY,
        activebackground="#252525",
        activeforeground="white",
        relief="flat",
        width=35,
        height=2,
        cursor="hand2"
    )


auto_button = creer_bouton(
    "AUTO E : DÉSACTIVÉ",
    toggle_auto_e,
    RED
)
auto_button.pack(pady=8)

launch_button = creer_bouton(
    "LANCER BOT (2 HEURES)",
    lambda: demarrer_bot(False)
)
launch_button.pack(pady=8)

test_button = creer_bouton(
    "TEST BOT (3 MINUTES)",
    lambda: demarrer_bot(True)
)
test_button.pack(pady=8)

stop_button = creer_bouton(
    "STOP SYSTEM",
    arreter_bot,
    RED
)
stop_button.pack(pady=8)

footer = tk.Label(
    root,
    text="DARK VIRUS // VERSION 1.0",
    font=("Consolas", 9),
    fg="#555555",
    bg=DARK
)
footer.pack(side="bottom", pady=15)


# ================= FERMETURE =================

def fermer():
    stop_event.set()
    auto_e_event.clear()
    root.destroy()


root.protocol("WM_DELETE_WINDOW", fermer)

root.mainloop()
