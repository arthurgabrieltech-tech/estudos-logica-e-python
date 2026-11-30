# Calculadora de Salário e Descontos
import emoji

print('='*25, end=' ')
print('REGISTRO DE INFORMAÇÕES', end=' ')
print('='*25)

decisao = int(input('Deseja iniciar o programa? 1 -> Sim / 2 -> Não: '))
if decisao == 2:
    print(emoji.emojize('Programa encerrado! 👋'))
while decisao == 1:

    nome = input('Informe o nome do funcionário: ').strip() 
    if not(nome.istitle()):
        print(emoji.emojize('⚠️  Insira um nome válido!'))
        decisao = int(input('Deseja tentar novamente> 1 -> Sim / 2 -> Não: '))
        
        if decisao == 2:
            print(emoji.emojize('Programa encerrado! 👋'))
    else:
        try:
            sal_bruto = float(input('Informe o salário bruto: R$'))
            desc_inss = float(input('Informe o percentual de desconto (INSS): '))
            desc_extra = float(input('Informe o percentual de descontos extras: '))

            if sal_bruto <= 0 or not(0 <= desc_inss <= 100) or not(0 <= desc_extra <=100):
                print(emoji.emojize('⚠️ Insira valores válidos!'))

            else:  
                print('='*20, end=' ')
                print('FOLHA DE PAGAMENTO', end=' ')
                print('='*20)

                desc_inss = sal_bruto * (desc_inss/100)
                desc_extra = sal_bruto * (desc_extra/100)
                desc = desc_inss + desc_extra
                sal_liq = sal_bruto - desc
                
                print(emoji.emojize(f'💼 Nome do funcionário(a): {nome}'))
                print(emoji.emojize(f'💰 Salário bruto: R${sal_bruto:.2f}'))
                print(emoji.emojize(f'📉 Desconto do INSS: R${desc_inss:.2f}'))
                print(emoji.emojize(f'📉 Descontos extras: R${desc_extra:.2f}'))
                print(emoji.emojize(f'📉 Valor total dos descontos: R${desc:.2f}'))
                print(emoji.emojize(f'💵 Salário líquido: R${sal_liq:.2f}'))
                
                print('='*20, end=' ')
                print('REAJUSTE SALARIAL', end=' ')
                print('='*20)

                sal_novo = sal_bruto
                if sal_liq < 1500:
                    print(emoji.emojize('🏷️  Classificação 1: Abaixo de R$1500.00'))
                    print(emoji.emojize('📈 Reajuste: +20% de aumento.'))
                    porc = 1.20
                    sal_novo *= porc
                elif 1500 <= sal_liq < 3000:
                    print(emoji.emojize('🏷️  Classificação 2: Entre R$1500 e R$3000.00'))
                    print(emoji.emojize('📈 Reajuste: + 15% de aumento.'))
                    porc = 1.15
                    sal_novo *= porc
                else:
                    print(emoji.emojize('🏷️  Classificação 3: Acima de R$3000.00'))
                    print(emoji.emojize('📈 Reajuste: + 10% de aumento'))
                    porc = 1.10
                    sal_novo *= porc
                print(emoji.emojize(f'✅ Salário reajustado: R${sal_novo:.2f}'))

                print('='*50)

            decisao = int(input('Deseja verificar a folha de pagamento de outro funcionário? 1 -> Sim / 2 -> Não: '))
            
            if decisao == 2:
                print(emoji.emojize('Programa encerrado! 👋'))
        except ValueError:
            print('⚠️  ERROR! INSIRA VALORES VÁLIDOS!')
