import matplotlib.pyplot as plt
import matplotlib.patches as patches

def create_hickory_venn_diagram():

    fig, ax = plt.subplots(figsize=(10, 10))

    fig.patch.set_facecolor('#E6E6E6')
    ax.set_facecolor('#E6E6E6')

    circle_settings = [
        {'center': (0.35, 0.6), 'radius': 0.35},  # Top Left
        {'center': (0.65, 0.6), 'radius': 0.35},  # Top Right
        {'center': (0.5, 0.35), 'radius': 0.35}   # Bottom
    ]

    for circle in circle_settings:
        c = patches.Circle(
            circle['center'],
            circle['radius'],
            linewidth=6,
            edgecolor='black',
            facecolor='none'
        )
        ax.add_patch(c)

    text_elements = [
        (0.20, 0.70, 'H', 'black', 35),
        (0.16, 0.60, 'K', 'black', 35),
        (0.26, 0.55, 'E', 'blue', 35), 
        (0.24, 0.78, 'T', 'black', 35),

        (0.80, 0.70, 'C', 'black', 35),
        (0.84, 0.61, 'O', 'black', 35),
        (0.71, 0.60, 'S', 'black', 35),
        (0.77, 0.76, 'U', 'black', 35),

        (0.50, 0.05, 'λ', 'black', 40),
        (0.40, 0.15, 'ν', 'black', 40),
        (0.60, 0.15, 'τ', 'black', 40),
        (0.50, 0.25, 'α', 'green', 40),

        (0.50, 0.74, 'P', 'black', 35),
        (0.46, 0.62, 'D', 'red', 35),
        (0.54, 0.58, 'Q', 'black', 35),

        (0.30, 0.40, 'Δ', 'black', 40),
        (0.35, 0.28, 'Σ', 'black', 40),
        (0.25, 0.35, 'Ξ', 'black', 40),

        (0.70, 0.40, 'β', 'black', 40),
        (0.65, 0.28, 'θ', 'black', 40),
        (0.75, 0.35, 'δ', 'black', 40),

        (0.50, 0.47, '?', 'black', 45)
    ]

    for x, y, char, color, size in text_elements:
        ax.text(
            x, y, char,
            color=color,
            fontsize=size,
            ha='center',
            va='center',
            fontfamily='serif',
            fontweight='bold'
        )

    # 4. Final Formatting
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect('equal')
    ax.axis('off')

    # 5. Save/Show
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    create_hickory_venn_diagram()
