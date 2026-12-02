## Trabalho AS : 
Compara frases e métricas para entender avaliações de um produto, se foi positivas ou negativas e como se comportam em outras circunstancias!


## Requisitos : 
Python 3.14.7 


## Instalação : 
clonar: git clone https://github.com/omarcusviniciuz/sentimento-pln.git
entrar na pasta: cd sentimento-pln
criar o venv: python -m venv venv
ativar no Windows: venv\Scripts\activate
ativar no Linux/Mac: source venv/bin/activate
instalar: pip install -r requirements.txt


## Execução:

python main.py


1 - treina o programa compara as configurações e gera arquivos

## Arquivos gerados em resultados

 exploracao.txt: ele mede numero de avaliações , media de palavras e exemplos   

 comparacao.csv: compara diferentes metódos para entender qual é melhor
 
 matriz_confusao.csv: matriz que diferencia e mede os positivos e 
 negativos(precision, recall, F1 e acurácia no teste)
 
 relatorio_classificacao.txt: dados que diferenciam positivas e negativas
 
 erros.csv: frases onde o modelo errou
 
 palavras_influentes.csv: palavras de peso que influenciam a decisão de 
 positivo ou negativo
 
 casos_dificeis_predicoes.csv: onde fica as 13 frases dificeis
