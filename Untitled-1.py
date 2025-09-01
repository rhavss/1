# n1 = int(input("Diga um número: "))
# fat = 1
# for n1 in range(n1,1,-1):
#     fat = fat * n1
# print(f"O fatorial do número é {fat}")

pes = float(input("Diga seu peso: "))
alt = float(input("Diga sua altura: "))
imc = pes/(alt*alt)
imc_ared = round(imc, 1)
if imc_ared < 18.5:
    print(f"Você está abaixo do peso. Com imc: {imc_ared}.")
elif 18.5 <= imc_ared < 24.9:
    print(f"Seu peso está normal. Com imc: {imc_ared}.")
elif 25 <= imc_ared < 29.9:
    print(f"Você está com sobrepeso. Com imc: {imc_ared}.")
elif imc_ared >= 30:
    print(f"Tá obesa Ygona. Com imc: {imc_ared}.")