#entrada de dados
aparelho=input("Digite o nome do aparelho: ")
potencia=float(input("Digite a potência do aparelho (em watts): "))
tempo=float(input("Digite o tempo de uso diário do aparelho (em horas): "))

#processamento
consumo_mensal=(potencia * tempo * 30) / 1000
valor_total=consumo_mensal * 0.75

#saída de dados
print("O consumo mensal do aparelho", aparelho, "é de", consumo_mensal, "kWh.")
print("O valor total a ser pago pelo consumo do aparelho", aparelho, "é de R$", valor_total, ".")