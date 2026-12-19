import numpy as np

t = np.loadtxt('temps_10days.txt', comments='#')

print('2:')
print(f'Средняя: {np.mean(t)}')
print(f'Минимальная: {np.min(t)}')
print(f'Максимальная: {np.max(t)}')
print()

print('3:')
print(f'Жарко: {(t > 25).sum()}')
print(f'Холодно: {(t < 18).sum()}')
print()

print('4:')
days = t.reshape(10, 24)
meand = days.mean(axis=1)
for i in range(10):
    print(f'День {i+1}: {meand[i]}')
print()

print('5:')
index = t.argmax()
print(f'День: {index // 24 + 1}')
print(f'Час: {index % 24 + 1}')
print(f'Температура: {t[index]}')
print()

print('6:')
meant = t.mean()
st = t.std()
mask = np.abs(t - meant) > 3 * st
print(f'Количество аномалий: {mask.sum()}')
print('Какие:')
for x in t[mask]:
    print(x)