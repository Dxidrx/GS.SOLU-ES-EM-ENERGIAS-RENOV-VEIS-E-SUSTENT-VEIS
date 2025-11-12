import pandas as pd
import matplotlib.pyplot as plt

# 1parte: dados
df = pd.read_csv("dataset_testing.csv")
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values('date')

# 2parte: consumo 
df['total_consumption'] = df['Appliances'] + df['lights']

# 3parte: analise
print("Resumo estatístico:")
print(df['total_consumption'].describe())

# 4parte: diaria
df['day'] = df['date'].dt.date
daily = df.groupby('day')['total_consumption'].sum()

# 5parte: desperdicio
mean = daily.mean()
std = daily.std()
limite = mean + 1.5 * std
desperdicio = daily[daily > limite]

print("\nDias com possível desperdício de energia:")
print(desperdicio)

#6parte: visualização
plt.figure(figsize=(10,5))
plt.plot(daily.index, daily.values, label='Consumo Diário')
plt.axhline(mean, color='green', linestyle='--', label='Media')
plt.axhline(limite, color='red', linestyle='--', label='Limite de Desperdício')
plt.title('Consumo Diário de Energia (Wh)')
plt.xlabel('Data')
plt.ylabel('Consumo (Wh)')
plt.legend()
plt.tight_layout()
plt.show()

#7parte: ganhos
economia_kwh = ((desperdicio - limite) * 0.10).sum() / 1000  # em kWh
economia_reais = economia_kwh * 0.80
reducao_co2 = economia_kwh * 0.5

print(f"\n=== Estimativas de ganhos ===")
print(f"Economia de energia: {economia_kwh:.2f} kWh")
print(f"Economia financeira: R$ {economia_reais:.2f}")
print(f"Redução de emissões: {reducao_co2:.2f} kg CO₂")

#8parte: possivel ajuste
print("\nSugestões de melhoria:")
print("- Revisar uso de aparelhos nos dias com alto consumo.")
print("- Implementar sensores para desligar luzes em ambientes vazios.")
print("- Avaliar troca por equipamentos mais eficientes (classe A+).")
print("- Automatizar climatização com base em temperatura e umidade.")
