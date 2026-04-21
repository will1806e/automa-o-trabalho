from pypdf import PdfReader, PdfWriter;
import principal;
import config;

def pdfProposta():
    p = principal
    c = config

    #definindo variaveis, reader recebe o arquivo pdf e writer recebe a classe.
    reader = PdfReader(c.pdf1)
    writer = PdfWriter()

    campos = PdfReader.get_form_text_fields(reader)

    #Define á variável writer as páginas do pdf.
    for page in reader.pages:
        writer.add_page(page)

    #Dados a serem alterados.
    dados = {
    "Razão Social": p.razao_social.upper(),
    "CNPJ": p.cnpj,
    "Nome Fantasia": p.nome_fantasia.upper(),
    "Ramo de Atividade": p.ramo_atividade.upper(),
    "Data de Fundação": p.data_fundacao,
    "Faturamento Mensal": p.faturamento_mensal,
    "Endereço": p.endereco.upper(),
    "Bairro": p.bairro.upper(),
    "Cidade": p.cidade_cliente.upper(),
    "UF": p.uf.upper(),
    "CEP": p.cep,
    "Proprietário": p.proprietario.upper(), 
    "Responsável pela loja": p.responsavel_loja.upper(),
    #nome do cliente no campo de assinatura
    "undefined_5": p.proprietario.upper(),
    "Email": p.email,
    #DDD telefone
    "Texto1": p.ddd_telefone,
    "Contato": p.contato,
    "Cod Agência e dígito": p.cod_agencia + "-" + p.dig_agencia,
    "Conta Corrente e dígito": p.conta_corrente + "-" + p.dig_conta_corrente,
    #cidade, dia, mes, ano
    "undefined": p.cidade_cliente.upper(),
    "undefined_2": p.dia,
    "undefined_3": p.mes,
    "undefined_4": p.ano,
    #----------------------
    "Código Ag Relac": p.cod_agencia,
    "Nome AgRelac": p.cidade_ag_relac.upper(),
    "Data": p.dia + "/" + p.mes + "/" + p.ano
    }

    writer.update_page_form_field_values(writer.pages[0], dados)

    with open(c.salvar1, "wb") as file:
        writer.write(file)