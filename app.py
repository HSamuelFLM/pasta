#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CALCULADORA DE IMC - VERSÃO TERMINAL
Autor: Sistema
Descrição: Calcula o Índice de Massa Corporal (IMC) no terminal
Funcionalidades: Cálculo, histórico, tabela, dicas de saúde
"""

# ==================== IMPORTAÇÃO DE BIBLIOTECAS ====================

import os          # Biblioteca para interagir com o sistema operacional (limpar tela)
import sys         # Biblioteca para controlar o sistema (sair do programa)
import time        # Biblioteca para pausas e temporização (efeitos visuais)
import json        # Biblioteca para trabalhar com arquivos JSON (salvar histórico)
from datetime import datetime  # Importa apenas a função datetime para registrar data/hora

# ==================== FUNÇÕES DE INTERFACE ====================

def limpar_tela():
    """
    Função para limpar a tela do terminal
    Funciona em Windows (cls) e Linux/Mac (clear)
    """
    # os.name retorna 'nt' para Windows e 'posix' para Linux/Mac
    if os.name == 'nt':  # Se for Windows
        os.system('cls')  # Comando para limpar tela no Windows
    else:  # Se for Linux/Mac
        os.system('clear')  # Comando para limpar tela no Linux/Mac

def exibir_cabecalho():
    """
    Exibe o cabeçalho padrão do programa
    Cria uma identidade visual para o programa
    """
    print("=" * 50)  # Imprime 50 caracteres de igual (linha decorativa)
    print("   🏥 CALCULADORA DE IMC - TERMINAL   ")  # Título centralizado
    print("=" * 50)  # Linha decorativa inferior
    print()  # Pula uma linha (espaçamento)

def exibir_menu():
    """
    Exibe o menu principal com todas as opções disponíveis
    O usuário escolhe um número para navegar
    """
    print("\n" + "=" * 50)  # Quebra de linha + linha decorativa
    print("MENU PRINCIPAL")  # Título do menu
    print("=" * 50)  # Linha decorativa
    print("1. 📊 Calcular IMC")  # Opção 1: Calcula novo IMC
    print("2. 📋 Ver Tabela de Classificação")  # Opção 2: Mostra tabela
    print("3. 📜 Histórico de Cálculos")  # Opção 3: Exibe histórico
    print("4. 🗑️  Limpar Histórico")  # Opção 4: Apaga histórico
    print("5. ❌ Sair")  # Opção 5: Sai do programa
    print("=" * 50)  # Linha decorativa final

# ==================== FUNÇÕES DE CÁLCULO E CLASSIFICAÇÃO ====================

def calcular_imc(peso, altura):
    """
    Calcula o IMC baseado no peso e altura fornecidos
    Fórmula: IMC = peso / (altura x altura)
    
    Parâmetros:
    - peso: float (peso em quilogramas)
    - altura: float (altura em metros)
    
    Retorna:
    - float: valor do IMC calculado ou None se erro
    """
    try:
        # Tenta calcular o IMC usando a fórmula padrão
        imc = peso / (altura ** 2)  # ** 2 significa "elevado ao quadrado"
        return imc  # Retorna o valor calculado
    except:
        # Se ocorrer qualquer erro (ex: divisão por zero), retorna None
        return None

def classificar_imc(imc):
    """
    Classifica o IMC de acordo com a tabela da OMS (Organização Mundial da Saúde)
    
    Parâmetros:
    - imc: float (valor do IMC calculado)
    
    Retorna:
    - tuple: (classificação, ícone, mensagem de orientação)
    """
    # Estrutura condicional: verifica em qual faixa o IMC se encaixa
    if imc < 16:  # Abaixo de 16
        return "Magreza grave", "🔴", "Risco muito alto de complicações"
    elif imc < 17:  # Entre 16 e 16.9
        return "Magreza moderada", "🟠", "Risco moderado"
    elif imc < 18.5:  # Entre 17 e 18.4
        return "Magreza leve", "🟡", "Atenção ao ganho de peso"
    elif imc < 25:  # Entre 18.5 e 24.9 - FAIXA IDEAL
        return "Peso saudável", "🟢", "Parabéns! Mantenha-se assim"
    elif imc < 30:  # Entre 25 e 29.9
        return "Sobrepeso", "🟠", "Risco moderado de comorbidades"
    elif imc < 35:  # Entre 30 e 34.9
        return "Obesidade grau I", "🔴", "Risco aumentado"
    elif imc < 40:  # Entre 35 e 39.9
        return "Obesidade grau II", "🔴🔴", "Risco grave"
    else:  # Acima de 40
        return "Obesidade grau III", "🔴🔴🔴", "Risco muito grave"

def exibir_tabela():
    """
    Exibe a tabela completa de classificação do IMC
    Mostra faixas, classificações e níveis de risco
    """
    limpar_tela()  # Limpa a tela antes de exibir
    exibir_cabecalho()  # Mostra o cabeçalho padrão
    print("📋 TABELA DE CLASSIFICAÇÃO DO IMC")  # Título da seção
    print("=" * 50)  # Linha decorativa
    # Cabeçalho da tabela
    print("IMC           | CLASSIFICAÇÃO           | RISCO")
    print("-" * 50)  # Linha separadora
    
    # Linhas da tabela com espaçamento manual para alinhamento
    print("Menos de 16   | Magreza grave           | Muito alto")
    print("16 a 16,9     | Magreza moderada        | Moderado")
    print("17 a 18,4     | Magreza leve            | Baixo")
    print("18,5 a 24,9   | Peso saudável           | Mínimo")
    print("25 a 29,9     | Sobrepeso               | Aumentado")
    print("30 a 34,9     | Obesidade grau I        | Moderado")
    print("35 a 39,9     | Obesidade grau II       | Grave")
    print("Acima de 40   | Obesidade grau III      | Muito grave")
    print("=" * 50)  # Linha decorativa final
    
    # Pausa o programa até o usuário pressionar ENTER
    input("\nPressione ENTER para continuar...")

# ==================== FUNÇÕES DE ENTRADA DE DADOS ====================

def obter_dados_usuario():
    """
    Solicita ao usuário que digite peso e altura
    Valida as entradas para evitar valores inválidos
    
    Retorna:
    - tuple: (peso, altura) ambos como float
    """
    print("\n📝 Digite seus dados:")  # Mensagem de instrução
    print("-" * 30)  # Linha decorativa
    
    # Loop para obter o peso (repete até receber um valor válido)
    while True:
        try:
            # Solicita o peso e converte para float (número decimal)
            peso = float(input("⚖️  Peso (kg): "))
            
            # Validação: peso deve ser positivo
            if peso <= 0:
                print("❌ Peso deve ser maior que zero! Tente novamente.")
                continue  # Volta ao início do loop
            
            # Validação: peso não pode ser irrealisticamente alto
            if peso > 500:
                print("⚠️ Peso muito alto! Verifique e tente novamente.")
                continue  # Volta ao início do loop
            
            break  # Sai do loop se todas validações passaram
            
        except ValueError:
            # Se o usuário digitou algo que não é número
            print("❌ Entrada inválida! Digite um número (ex: 70.5)")
    
    # Loop para obter a altura (similar ao loop do peso)
    while True:
        try:
            # Solicita a altura e converte para float
            altura = float(input("📏 Altura (m): "))
            
            # Validação: altura deve ser positiva
            if altura <= 0:
                print("❌ Altura deve ser maior que zero! Tente novamente.")
                continue
            
            # Validação: altura não pode ser irrealisticamente alta
            if altura > 2.5:
                print("⚠️ Altura muito alta! Verifique e tente novamente.")
                continue
            
            break
            
        except ValueError:
            print("❌ Entrada inválida! Digite um número (ex: 1.75)")
    
    # Retorna os dois valores como uma tupla
    return peso, altura

# ==================== FUNÇÕES DE EXIBIÇÃO DE RESULTADOS ====================

def exibir_resultado(peso, altura, imc, classificacao, icone, mensagem):
    """
    Exibe o resultado do cálculo formatado na tela
    Inclui dicas personalizadas baseadas no resultado
    
    Parâmetros:
    - peso: float (peso do usuário)
    - altura: float (altura do usuário)
    - imc: float (valor calculado)
    - classificacao: str (ex: "Peso saudável")
    - icone: str (emoji representativo)
    - mensagem: str (mensagem de orientação)
    """
    limpar_tela()  # Limpa a tela antes de mostrar o resultado
    exibir_cabecalho()  # Mostra cabeçalho
    
    # Seção de dados informados
    print("📊 RESULTADO DO CÁLCULO")
    print("=" * 50)
    print(f"⚖️  Peso informado:     {peso:.1f} kg")  # :.1f = 1 casa decimal
    print(f"📏 Altura informada:   {altura:.2f} m")  # :.2f = 2 casas decimais
    print(f"📐 IMC calculado:      {imc:.2f}")      # :.2f = 2 casas decimais
    print("-" * 50)
    print(f"{icone} Classificação:     {classificacao}")
    print(f"💡 Observação:        {mensagem}")
    print("=" * 50)
    
    # Dicas personalizadas baseadas na classificação
    print("\n💪 DICAS DE SAÚDE:")
    
    # Estrutura condicional para mostrar dicas específicas
    if imc < 18.5:  # Abaixo do peso
        print("   • Consulte um nutricionista")
        print("   • Aumente ingestão de proteínas")
        print("   • Faça refeições nutritivas frequentes")
    elif imc < 25:  # Peso ideal
        print("   • Mantenha alimentação balanceada")
        print("   • Pratique exercícios regularmente")
        print("   • Continue assim! 🎉")
    elif imc < 30:  # Sobrepeso
        print("   • Reduza açúcares e gorduras")
        print("   • Aumente atividade física")
        print("   • Beba mais água")
    else:  # Obesidade
        print("   • Procure acompanhamento médico")
        print("   • Inicie reeducação alimentar")
        print("   • Pratique atividades físicas leves")
    
    print("\n" + "=" * 50)  # Linha final

# ==================== FUNÇÕES DE HISTÓRICO ====================

def salvar_historico(peso, altura, imc, classificacao):
    """
    Salva o cálculo no arquivo de histórico (JSON)
    Mantém apenas as últimas 20 consultas
    
    Parâmetros:
    - peso: float
    - altura: float
    - imc: float
    - classificacao: str
    """
    historico = []  # Lista vazia para armazenar os registros
    arquivo = "imc_historico.json"  # Nome do arquivo onde o histórico é salvo
    
    # Carregar histórico existente (se o arquivo existir)
    if os.path.exists(arquivo):  # Verifica se o arquivo existe
        try:
            # Abre o arquivo em modo leitura (r) com codificação UTF-8
            with open(arquivo, 'r', encoding='utf-8') as f:
                historico = json.load(f)  # Carrega os dados JSON para a lista
        except:
            # Se houver erro ao ler, mantém lista vazia
            historico = []
    
    # Cria um novo registro com data/hora atual
    registro = {
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),  # Formata data/hora
        "peso": peso,  # Peso informado
        "altura": altura,  # Altura informada
        "imc": round(imc, 2),  # IMC arredondado para 2 casas
        "classificacao": classificacao  # Classificação do IMC
    }
    
    # Adiciona o novo registro no INÍCIO da lista (posição 0)
    historico.insert(0, registro)
    
    # Mantém apenas as últimas 20 consultas (remove as mais antigas)
    if len(historico) > 20:  # Se a lista tiver mais de 20 itens
        historico = historico[:20]  # Pega apenas os 20 primeiros
    
    # Salva a lista atualizada no arquivo
    # 'w' = modo escrita (sobrescreve), encoding='utf-8' = suporte a acentos
    with open(arquivo, 'w', encoding='utf-8') as f:
        json.dump(historico, f, indent=2, ensure_ascii=False)
        # indent=2 = formata com indentação de 2 espaços
        # ensure_ascii=False = permite caracteres acentuados

def exibir_historico():
    """
    Carrega e exibe todo o histórico de cálculos salvos
    Mostra data, dados e classificação de cada consulta
    """
    limpar_tela()  # Limpa tela antes de exibir
    exibir_cabecalho()  # Mostra cabeçalho
    print("📜 HISTÓRICO DE CÁLCULOS")
    print("=" * 50)
    
    arquivo = "imc_historico.json"  # Nome do arquivo
    
    # Verifica se o arquivo existe
    if not os.path.exists(arquivo):
        # Se não existe, mostra mensagem informativa
        print("   Nenhum cálculo encontrado no histórico.")
        print("   Faça alguns cálculos primeiro!")
    else:
        try:
            # Tenta abrir e ler o arquivo
            with open(arquivo, 'r', encoding='utf-8') as f:
                historico = json.load(f)  # Carrega dados
            
            # Verifica se o histórico não está vazio
            if not historico:
                print("   Nenhum cálculo encontrado no histórico.")
            else:
                # Mostra quantidade total de registros
                print(f"Total de registros: {len(historico)}\n")
                
                # Itera sobre a lista (reversed() mostra do mais recente ao mais antigo)
                for i, reg in enumerate(historico, 1):
                    # enumerate(historico, 1) = começa contagem do 1
                    print(f"{i:2}. 📅 {reg['data']}")  # :2 = alinhamento de 2 espaços
                    print(f"    Peso: {reg['peso']} kg | Altura: {reg['altura']} m")
                    print(f"    IMC: {reg['imc']} | {reg['classificacao']}")
                    print()  # Linha em branco entre registros
                    
        except Exception as e:
            # Captura qualquer erro na leitura
            print(f"❌ Erro ao ler histórico: {e}")
    
    print("=" * 50)
    # Pausa até usuário pressionar ENTER
    input("\nPressione ENTER para continuar...")

def limpar_historico():
    """
    Limpa todo o histórico de cálculos
    Pede confirmação antes de apagar
    """
    print("\n⚠️  ATENÇÃO: Isso irá apagar TODO o histórico!")
    # input().lower() converte resposta para minúsculas
    confirmacao = input("Tem certeza? (s/N): ").lower()
    
    # Verifica se o usuário confirmou (digitou 's')
    if confirmacao == 's':
        arquivo = "imc_historico.json"
        # Verifica se arquivo existe antes de tentar remover
        if os.path.exists(arquivo):
            os.remove(arquivo)  # Remove o arquivo
        print("✅ Histórico limpo com sucesso!")
    else:
        print("❌ Operação cancelada.")
    
    time.sleep(1.5)  # Pausa de 1.5 segundos antes de voltar

# ==================== FUNÇÃO PRINCIPAL DE CÁLCULO ====================

def calcular_novo_imc():
    """
    Função principal que orquestra o fluxo de cálculo do IMC
    Chama outras funções para obter dados, calcular e exibir resultado
    """
    limpar_tela()  # Limpa tela
    exibir_cabecalho()  # Mostra cabeçalho
    
    # Obter dados do usuário (peso e altura)
    peso, altura = obter_dados_usuario()
    
    # Calcular o IMC
    imc = calcular_imc(peso, altura)
    
    # Verifica se o cálculo foi bem-sucedido
    if imc:
        # Classificar o IMC (recebe tupla com 3 valores)
        classificacao, icone, mensagem = classificar_imc(imc)
        
        # Exibir resultado formatado
        exibir_resultado(peso, altura, imc, classificacao, icone, mensagem)
        
        # Salvar no histórico
        salvar_historico(peso, altura, imc, classificacao)
        
        # Perguntar se quer fazer novo cálculo
        print("\n🔄 Deseja fazer outro cálculo?")
        print("1. Sim")
        print("2. Não (voltar ao menu)")
        opcao = input("\nEscolha: ")
        
        # Se escolheu 1, chama a função novamente (recursão)
        if opcao == '1':
            calcular_novo_imc()
    else:
        # Se erro no cálculo
        print("❌ Erro no cálculo. Tente novamente!")
        time.sleep(2)  # Pausa 2 segundos
        calcular_novo_imc()  # Tenta novamente

# ==================== FUNÇÃO PRINCIPAL (MAIN) ====================

def main():
    """
    Função principal do programa
    Gerencia o loop do menu principal
    """
    while True:  # Loop infinito (só sai quando escolher opção 5)
        limpar_tela()  # Limpa tela a cada iteração
        exibir_cabecalho()  # Mostra cabeçalho
        exibir_menu()  # Mostra menu de opções
        
        # Solicita escolha do usuário
        opcao = input("\n👉 Escolha uma opção: ")
        
        # Estrutura condicional para cada opção do menu
        if opcao == '1':
            calcular_novo_imc()  # Chama função de cálculo
        elif opcao == '2':
            exibir_tabela()  # Mostra tabela de classificação
        elif opcao == '3':
            exibir_historico()  # Mostra histórico
        elif opcao == '4':
            limpar_historico()  # Limpa histórico
        elif opcao == '5':
            # Mensagem de despedida
            print("\n👋 Saindo... Obrigado por usar a calculadora IMC!")
            print("=" * 50)
            time.sleep(1.5)  # Pausa antes de sair
            sys.exit(0)  # Sai do programa (0 = saída normal)
        else:
            # Opção inválida
            print("\n❌ Opção inválida! Tente novamente.")
            time.sleep(1.5)  # Pausa antes de recomeçar o loop

# ==================== PONTO DE ENTRADA ====================

# Verifica se o script está sendo executado diretamente (não importado)
if __name__ == "__main__":
    main()  # Chama a função principal