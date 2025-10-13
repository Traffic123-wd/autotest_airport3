import pandas as pd
import matplotlib.pyplot as plt
import os

print("📊 Создаем графики из данных Locust...")

# Проверяем какие файлы есть
csv_files = [f for f in os.listdir('.') if f.endswith('.csv')]
print("📁 Найдены CSV файлы:", csv_files)

if not os.path.exists('results_stats_history.csv'):
    print("❌ Файл results_stats_history.csv не найден!")
    exit()

# Читаем данные
df = pd.read_csv('results_stats_history.csv')
print("✅ Загружено записей:", len(df))
print("📋 Колонки в файле:", list(df.columns))

# Создаем графики
fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))

# График 1: Количество пользователей
if 'User Count' in df.columns:
    ax1.plot(df['User Count'], color='blue', linewidth=2)
    ax1.set_title('👥 Количество пользователей')
    ax1.set_ylabel('Users')
    ax1.grid(True)
else:
    ax1.text(0.5, 0.5, 'Нет данных: User Count', ha='center', va='center')
    ax1.set_title('👥 Количество пользователей')

# График 2: Запросы в секунду
rps_column = None
for col in ['Total RPS', 'Current RPS', 'Total Requests/s']:
    if col in df.columns:
        rps_column = col
        break

if rps_column:
    ax2.plot(df[rps_column], color='green', linewidth=2)
    ax2.set_title(f'🚀 Запросов в секунду ({rps_column})')
    ax2.set_ylabel('RPS')
else:
    ax2.text(0.5, 0.5, 'Нет данных RPS', ha='center', va='center')
    ax2.set_title('🚀 Запросов в секунду')
ax2.grid(True)

# График 3: Время ответа
if '50%' in df.columns and '95%' in df.columns:
    ax3.plot(df['50%'], label='50% (медиана)', color='orange', linewidth=2)
    ax3.plot(df['95%'], label='95% перцентиль', color='red', linewidth=2)
    ax3.set_title('⏱ Время ответа (миллисекунды)')
    ax3.set_ylabel('мс')
    ax3.legend()
else:
    ax3.text(0.5, 0.5, 'Нет данных времени ответа', ha='center', va='center')
    ax3.set_title('⏱ Время ответа')
ax3.grid(True)

# График 4: Ошибки
if 'Failures/s' in df.columns:
    ax4.plot(df['Failures/s'], color='red', linewidth=2)
    ax4.set_title('❌ Ошибки в секунду')
    ax4.set_ylabel('Failures/s')
elif 'Failure Count' in df.columns:
    ax4.plot(df['Failure Count'], color='red', linewidth=2)
    ax4.set_title('❌ Общее количество ошибок')
    ax4.set_ylabel('Ошибки')
else:
    ax4.text(0.5, 0.5, 'Нет данных об ошибках', ha='center', va='center')
    ax4.set_title('❌ Ошибки')
ax4.grid(True)

plt.suptitle('📈 Load Testing Results - AirportGap API', fontsize=16, fontweight='bold')
plt.tight_layout()

# Сохраняем график
plt.savefig('locust_graphs.png', dpi=300, bbox_inches='tight')
print("✅ График сохранен: locust_graphs.png")

# Показываем график
plt.show()