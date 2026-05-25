import matplotlib.pyplot as plt


def draw(array, comparing=[], sorted_indices=[], title="", step_count=0):
    plt.cla()

    colors = []
    for i in range(len(array)):
        if i in sorted_indices:
            colors.append("green")
        elif i in comparing:
            colors.append("red")
        else:
            colors.append("blue")

    plt.bar(range(len(array)), array, color=colors)
    plt.title(f"{title} | Шагов: {step_count}")
    plt.pause(0.05)