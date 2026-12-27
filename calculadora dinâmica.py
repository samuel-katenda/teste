while True:
	try:
		valor=int(input("Digite o primeiro valor:"))
		valor1=int(input("Digite outro valor:"))
		print("Opções: + | - | * | /")
		opcao=input("Digite a operação:").strip()
		calculo=None
		match opcao:
			case "+":
				calculo = valor + valor1
			case "-":
				calculo = valor - valor1
			case "*":
				calculo = valor * valor1
			case "/":
				if valor1==0:
					print("o número 0 é invalido na divisão")
					continue
				calculo = valor / valor1
			case _:
				print(f"Valor da operação invalida")
				continue
		print(f" {valor} {opcao} {valor1} = {calculo}")
		sair=input("Queres sair (sim/não):").lower()
		if sair =="sim":
			break
	except ValueError:
		print("por favor digite algo valido")