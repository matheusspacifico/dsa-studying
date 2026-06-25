# Big O Notations

- Big O é uma forma de notar o desempenho do Algoritmo
- Mas não necessariamente *performance*
- fala sobre *escalabilidade*, e não necessariamente performance.

Big O vai como o algoritmo escala com o tamanho do input, e não necessariamente a performance desse algoritmo.

Nem sempre `O(n)` vai ser mais rápido que `O(n^2)`. Depende do input, qual é o contexto, algoritmo, que dados estão sendo tratados, etc.

Uma análise profunda é uma análise assintótica, ela que descobrimos qual Big O vai perfomar melhor. Mas, sem análise, ainda conseguimos afirmar qual dos dois vai escalar melhor.

Ele diz o quão bem ou quão mal o algoritmo escala, dado o tamanho de input.

No caso de uma quantidade de dados pequenas, tanto faz o Big O, não faz diferença.

Dá pra usar pra medir Complexidade Temporal (tempo) e Complexidade Espacial (memória alocada) de um algoritmo.

Exemplo num algoritmo de achar o maior elemento do array, que verifica todos os elementos um por um, e salva o maior. Tem uma *Complexidade Temporal* de `O(n)`, mas tem uma *Complexidade Espacial* de `O(1)`:

> **Diagrama:** A *Complexidade Temporal* percorre todos os `n` elementos do array (ex: `1 7 6 5 4 3 2`) para achar o maior → `O(n)`. A *Complexidade Espacial* guarda apenas o maior valor encontrado num único espaço de memória → `O(1)`.

## Tipos

obs: geralmente perguntam sobre o tempo, mas é interessante saber de memória também

- `O(1)`: Tempo e Memória Constante
- `O(log n)`: Conforme o nosso input aumenta muito rápido, o nosso tempo de execução não aumenta tão rápido. Conforme você aumenta o input exponencialmente, o tempo de execução aumenta linearmente.
- `O(n)`: Tempo e Memória escala constantemente na medida que o input aumenta. 
- `O(n log n)`: É difícil de explicar "vou dividir os elementos, juntar, percorrer denovo, dividir, juntas, percorrer...". Saiba que Memória quase nunca vai ser essa complexidade. Em questão de espaço, algoritmos Divide and Conquer tipo o Merge Sort usam. O Merge Sort por exemplo ele divide o array diversas vezes até sobrar um elemento. Essa divisão é log n, e no final, junta todos os elementos avulsos, sendo n, ou seja n log n no final.
- `O(n^2)`: É um loop dentro de um loop no mesmo array. Para cada input, ele verifica todos os inputs.

Tipos menos comuns:

- `O(2^n)`, `O(√N)`, `O(n!)`. Geralmente não cai em entrevistas e leetcode. O fibbonacci clássico recursivo é `O(2^n)`, que é uma implementação ingênua. Uma boa implementação comum é `O(n)` temporal e `O(1)` de espaço. Existem super boas usando fast doubling que é `O(log n)`.

## Colinha

- Binary Search é um algoritmo `O(log n)`

- Quase todos os algoritmos de sorting são `O(n log n)` com exceção de Bubble Sorting que é `O(n^2)`. Os Divide and Conquer também.

- Bubble Sorting é um algoritmo `O(n^2)`

- A gente quase sempre considera o caso mais pessimista ao comparar Big O, então nem se o `O(n)` for mais rápido que `O(log n)` nos primeiros elementos em uma busca de elementos em um array. A gente considera `O(log n)` como melhor, porque casos pessimistas tipo um elemento muito longe, sempre vai demorar mais em `O(n)`.

- Viu for dentro de for no mesmo array? É `O(n^2)` 99% das meses. Exceto casos de memoization, caching, coisas bem específicas que geralmente não importam pra leetcode e entrevistas.
