import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad


def integrate_f(weight_func):
    """
    Интегрирует функцию f(x) с заданным весом (синусом или косинусом).
    """
    i1, _ = quad(lambda x: np.sin(x) * weight_func(x), 0, np.pi / 2, limit=200)
    i2, _ = quad(lambda x: 1.0 * weight_func(x), np.pi / 2, 3 * np.pi, limit=200)
    return i1 + i2


def set_pi_xticks(ax, min_pi, max_pi):
    ticks = np.arange(min_pi, max_pi + 1) * np.pi
    labels = []
    for k in range(min_pi, max_pi + 1):
        if k == 0:
            labels.append('0')
        elif k == 1:
            labels.append('$\pi$')
        elif k == -1:
            labels.append('$-\pi$')
        else:
            labels.append(f'${k}\pi$')
    ax.set_xticks(ticks)
    ax.set_xticklabels(labels)


# Общий ряд
l_gen = 1.5 * np.pi
a0_gen = (1 / l_gen) * integrate_f(lambda x: 1.0)
a_gen = [(1 / l_gen) * integrate_f(lambda x: np.cos(k * np.pi * x / l_gen)) for k in range(1, 31)]
b_gen = [(1 / l_gen) * integrate_f(lambda x: np.sin(k * np.pi * x / l_gen)) for k in range(1, 31)]

# График суммы общего ряда
plt.figure(figsize=(10, 5))
for m in range(-1, 2):
    x_seg = np.linspace(3 * np.pi * m + 1e-5, 3 * np.pi * (m + 1) - 1e-5, 500)
    x_base = x_seg - 3 * np.pi * m
    y_seg = np.where(x_base < np.pi / 2, np.sin(x_base), 1.0)

    plt.plot(x_seg, y_seg, 'b-', linewidth=2)
    plt.scatter([3 * np.pi * m, 3 * np.pi * (m + 1)], [0, 1], facecolors='none', edgecolors='b', zorder=5)

jump_xs = [3 * np.pi * m for m in range(-1, 3)]
plt.scatter(jump_xs, [0.5] * len(jump_xs), color='red', zorder=6, label='Сумма в точках разрыва')

plt.title('Сумма общего ряда Фурье $S(x)$')
set_pi_xticks(plt.gca(), -3, 6)
plt.grid(True, linestyle=':')
plt.legend()
plt.tight_layout()
plt.savefig('sum_general.png', dpi=300)
plt.close()

# График частичных сумм общего ряда
x_plot = np.linspace(-3 * np.pi, 6 * np.pi, 1000)
plt.figure(figsize=(10, 5))
for N, color in zip([3, 10, 30], ['tab:orange', 'tab:green', 'tab:red']):
    S = np.full_like(x_plot, a0_gen / 2)
    for k in range(1, N + 1):
        S += a_gen[k - 1] * np.cos(k * np.pi * x_plot / l_gen) + b_gen[k - 1] * np.sin(k * np.pi * x_plot / l_gen)
    plt.plot(x_plot, S, label=f'N={N}', color=color, alpha=0.8)

plt.title('Частичные суммы общего ряда Фурье')
set_pi_xticks(plt.gca(), -3, 6)
plt.grid(True, linestyle=':')
plt.legend()
plt.tight_layout()
plt.savefig('partial_general.png', dpi=300)
plt.close()

# Ряд по косинусам
l_cos = 3.0 * np.pi
a0_cos = (2 / l_cos) * integrate_f(lambda x: 1.0)
a_cos = [(2 / l_cos) * integrate_f(lambda x: np.cos(k * np.pi * x / l_cos)) for k in range(1, 31)]


# Функция четного продолжения
def f_even(x):
    x_mod = np.abs((x + 3 * np.pi) % (6 * np.pi) - 3 * np.pi)
    return np.where(x_mod < np.pi / 2, np.sin(x_mod), 1.0)


# График суммыы ряда по косинусам
plt.figure(figsize=(10, 5))
x_even_plot = np.linspace(-6 * np.pi, 6 * np.pi, 1000)
plt.plot(x_even_plot, f_even(x_even_plot), 'b-', linewidth=2, label='$S_{cos}(x) = f_{even}(x)$')
plt.title('Сумма ряда Фурье по косинусам')
set_pi_xticks(plt.gca(), -6, 6)
plt.grid(True, linestyle=':')
plt.legend()
plt.tight_layout()
plt.savefig('sum_cosine.png', dpi=300)
plt.close()

# График частичных сумм ряда по косинусам
plt.figure(figsize=(10, 5))
for N, color in zip([3, 10, 30], ['tab:orange', 'tab:green', 'tab:red']):
    S = np.full_like(x_even_plot, a0_cos / 2)
    for k in range(1, N + 1):
        S += a_cos[k - 1] * np.cos(k * np.pi * x_even_plot / l_cos)
    plt.plot(x_even_plot, S, label=f'N={N}', color=color, alpha=0.8)

plt.title('Частичные суммы ряда Фурье по косинусам')
set_pi_xticks(plt.gca(), -6, 6)
plt.grid(True, linestyle=':')
plt.legend()
plt.tight_layout()
plt.savefig('partial_cosine.png', dpi=300)
plt.close()


# Ряд по синусам
l_sin = 3.0 * np.pi
b_sin = [(2 / l_sin) * integrate_f(lambda x: np.sin(k * np.pi * x / l_sin)) for k in range(1, 31)]

# График суммы ряда по синусам
plt.figure(figsize=(10, 5))
for m in range(-1, 2):
    x_seg = np.linspace(-3 * np.pi + 6 * np.pi * m + 1e-5, 3 * np.pi + 6 * np.pi * m - 1e-5, 500)
    x_mod = x_seg - 6 * np.pi * m
    y_seg = np.sign(x_mod) * np.where(np.abs(x_mod) < np.pi / 2, np.sin(np.abs(x_mod)), 1.0)

    plt.plot(x_seg, y_seg, 'b-', linewidth=2)
    plt.scatter([3 * np.pi + 6 * np.pi * m] * 2, [-1, 1], facecolors='none', edgecolors='b', zorder=5)

jump_xs_odd = [3 * np.pi + 6 * np.pi * m for m in range(-2, 2)]
plt.scatter(jump_xs_odd, [0.0] * len(jump_xs_odd), color='red', zorder=6, label='Сумма в точках разрыва')

plt.title('Сумма ряда Фурье по синусам')
set_pi_xticks(plt.gca(), -6, 6)
plt.grid(True, linestyle=':')
plt.legend()
plt.tight_layout()
plt.savefig('sum_sine.png', dpi=300)
plt.close()

# График частичных сумм ряда по синусам
x_odd_plot = np.linspace(-6 * np.pi, 6 * np.pi, 1000)
plt.figure(figsize=(10, 5))
for N, color in zip([3, 10, 30], ['tab:orange', 'tab:green', 'tab:red']):
    S = np.zeros_like(x_odd_plot)
    for k in range(1, N + 1):
        S += b_sin[k - 1] * np.sin(k * np.pi * x_odd_plot / l_sin)
    plt.plot(x_odd_plot, S, label=f'N={N}', color=color, alpha=0.8)

plt.title('Частичные суммы ряда Фурье по синусам')
set_pi_xticks(plt.gca(), -6, 6)
plt.grid(True, linestyle=':')
plt.legend()
plt.tight_layout()
plt.savefig('partial_sine.png', dpi=300)
plt.close()
