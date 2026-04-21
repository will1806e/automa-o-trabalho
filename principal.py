from datetime import date;
import random;
import autopdf;

cnpj = input("CNPJ: ")

data_fundacao = input("Data de Fundação: ")

razao_social = input("Razão Social: ")

nome_fantasia = input("Nome Fantasia: ")

ramo_atividade = input("Ramo de Atividade: ")
ramo_atividade.upper()

faturamento_mensal = input("Pressione ENTER para selecionar um Faturamento Mensal aleatório ou digite um valor: ") or str(random.randrange(40000, 75000)) + ",25"
if(faturamento_mensal[2] != "."):
    faturamento_mensal = f"{faturamento_mensal[:2]}.{faturamento_mensal[2:]}"

endereco = input("Endereço: ")

bairro = input("Bairro: ")

cidade_cliente = input("Cidade do cliente: ")

uf = input("Pressione ENTER para selecionar BA ou digite o UF: ") or "BA"

cep = input("CEP: ").strip()
cep = cep.replace(".","")

proprietario = input("Nome do Proprietário: ")

email = input("Email: ")

ddd_telefone = input("Precione ENTER para selecionar 77, ou digite o DDD do telefone: ")  or "77"

contato = str(int(input("Contato: ")))
contato = f"{contato[:5]}-{contato[5:]}"

responsavel_loja = input("Precione ENTER caso seja o mesmo que proprietário, ou digite o Responsável pela loja: ") or proprietario

cod_agencia = input("(SEM DIGITO) Cod Agência: ")
dig_agencia = input("Digito Agencia: ")

conta_corrente = input("(SEM DIGITO) Conta Corrente: ")
dig_conta_corrente = input("Digite o digito da conta: ")

#Cidade, dia, mês, ano e nome cliente:

dia = input("Pressione ENTER para selecionar o Dia atual ou digite ") or str(date.today().day)

mes = input("Pressione ENTER para selecionar o Mês atual ou digite: ") or str(date.today().month)

ano = input("Pressione ENTER para selecionar o Ano atual ou digite: ") or str(date.today().year)

cidade_ag_relac = input("Cidade agência: ")

escolha = input("Digite 0 para criar o contrato e termo, 1 para apenas termo e 2 para apenas contrato: ")

match escolha:
    case 0:
        autopdf.pdfProposta()
        #contrato.pdfContrato()
    case 1:
        autopdf.pdfProposta()
    case 2:
        #contrato.pdfContrato()
        print("ainda nao foi criado")