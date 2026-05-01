import numpy as np
import matplotlib.pyplot as plt
from pyscript import document, window, display

mo, tu, we, th, fr = 0, 0, 0, 0, 0
labels = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
x_indices = np.arange(len(labels))

def plot():
    global mo, tu, we, th, fr
    
    # Input Values
    day = document.getElementById("day").value
    try:
        n = int(document.getElementById("num").value)
    except:
        n = 0

    # Updated specific days
    if day == 'monday': mo = n
    elif day == 'tuesday': tu = n
    elif day == 'wednesday': we = n
    elif day == 'thursday': th = n
    elif day == 'friday': fr = n
    
    # Created Plots
    fig, ax = plt.subplots(figsize=(6, 4))
    y_values = [mo, tu, we, th, fr]
    
    ax.plot(x_indices, y_values, color='#a61922', marker='o', linewidth=2)
    ax.set_title("Weekly Attendance (Absences)", fontweight='bold', pad=15)
    ax.set_ylabel('Number of Absences', fontweight='bold')
    ax.set_xlabel('Day', fontweight='bold')
    ax.set_xticks(x_indices)
    ax.set_xticklabels(labels)
    ax.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()
    
    # Graph Display
    output_div = document.getElementById("plot-output")
    output_div.innerHTML = ""
    display(fig, target="plot-output")
# Map function to the window so HTML can call it
window.plot = plot