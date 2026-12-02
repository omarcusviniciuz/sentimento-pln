# RELATORIO — Análise de Sentimento com PLN

**Nome: Marcus Carneiro** 
**Repositório:sentimento-pln** 
**Data:02/12** 

> Responda cada pergunta com **4 a 12 linhas**, com suas palavras e usando números dos arquivos de `resultados/`. Apague as instruções em itálico ao entregar.

## Tabela-resumo (preencha com os seus resultados)

| Config | Stopwords | Vetorizador | Vocabulário | Acurácia CV (média ± desvio) | F1 CV (média ± desvio) |
|---|---|---|---|---|---|
| A | mantidas | BoW | 365,8 | 0,856 ± 0,093 | 0,856 ± 0,093 |
| B | mantidas | TF-IDF | 365,8 | 0,846 ± 0,084 | 0,846 ± 0,084 |
| C | removidas | BoW | 353,2 | 0,856 ± 0,080 | 0,856 ± 0,080 |
| D | removidas | TF-IDF | 353,2 | 0,846 ± 0,073 | 0,846 ± 0,073 |

**Configuração escolhida:** C Acurácia no teste  **Acurácia no teste:** 0,85 **F1 no teste:** 0,85(média)

---

## 1. Pré-processamento
*Quais decisões você tomou (minúsculas, pontuação, números, stopwords)? Qual o tamanho do vocabulário com e sem remoção de stopwords? O que você fez com a palavra "não" e por quê?* 

Deixei elas o mais limpas possiveis para não ter anomalias, deixei tudo minusculo , tirei pontuaccçoes e numeros e mantives acentos, usei minhas proprias stop word,  e deixei nao fora da lista

## 2. BoW vs. TF-IDF
*Compare as quatro configurações levando em conta o desvio padrão. As diferenças são relevantes? Qual você escolheu e com base em quê? Explique a diferença conceitual entre as duas representações.*

O BoW conta quantas vezes cada palavra aparece na frase. Toda palavra tem o mesmo peso ja o TF-IDF conta também, mas diminui o peso de palavras que aparecem em quase todas as frases e aumenta o das raras, escolhi a  C por que teve o maior f1 médio, e o possivel motivo do TD-iDF não ganhar são as frases curtas 

## 3. Avaliação no teste
*Mostre a matriz de confusão e interprete precisão, recall e F1 de cada classe. Para uma loja, qual erro é mais grave: classificar uma reclamação como elogio ou o contrário? Por que a acurácia é menos enganosa aqui do que no exemplo de fraude da Aula 8?*

 matriz: 26 / 7 / 3 / 29;
 recall negativo 0,79: ele deixou passar 7 reclamações como elogio;
esse é o pior erro para a loja (a reclamação some);

## 4. Validação cruzada vs. divisão única
*Por que a validação cruzada é mais confiável do que um único conjunto de teste para comparar configurações? Por que a escolha não pode ser feita olhando o teste? O que seria vazamento de dados neste trabalho e como você o evitou?*

por que com a divisão depende da sorte de quais palavras caem,  e com 5 a sorte se equilibra, ele não espia o pedaço que vai testar 

## 5. Análise de erros e palavras influentes
*Escolha 3 textos de `erros.csv` e explique por que o modelo pode ter errado. Observe as 10 palavras mais influentes de cada classe: há alguma que não carrega sentimento por si só (ex.: palavra funcional ou de domínio)? O que isso diz sobre o que o modelo realmente aprendeu?*

as que ele errou acredito que foi pelo fato de não conseguir desasociar a palavra de maior peso, aconteceu isso com exemplo de ironia, negação e tambem as que haviam palvras positivas e negativas nas frases 

## 6. Casos difíceis e limitações
*Com base em `casos_dificeis_predicoes.csv`, como o modelo se saiu em negação, ironia e frases mistas? Explique por que BoW/TF-IDF têm essa limitação, proponha duas melhorias (cite técnicas vistas na Aula 11) e discuta duas limitações do dataset e um risco de usar este modelo em produção.*

ele , não conseguiu entender ironia e nem negação ou frases mistas, ele tem a limitação por conta que o agente pega palavras mais significantes e nao consegue fazer a distinção por ser limitado,  

---

## Declaração de uso de IA

Marque uma opção e complete:

- [ ] Não usei IA generativa em nenhuma parte deste trabalho.
- [x] Usei IA generativa **somente** para: me ajudar no processo de entender (não é permitido gerar código ou relatório).
