# Praticar

**Você:** Estou travado em um Desafio de Código da DIO. O desafio pede a soma de todos os números de 1 até N. Meu código imprime só o último número, não a soma:

```javascript
let n = parseInt(gets());
let soma = 0;
for (let i = 1; i <= n; i++) {
  soma = i;
}
print(soma);
```

Me ajuda a destravar sem dar a resposta pronta.

**DIO Agent:** Vamos rastrear juntos, sem resposta pronta.

Com N = 4, o que a variável soma guarda a cada volta?

- i = 1: soma vira 1
- i = 2: soma vira 2
- i = 3: soma vira 3
- i = 4: soma vira 4

Percebe? A cada volta, o valor anterior é descartado. Somar de verdade exige guardar o acumulado e juntar o i da vez a ele, em vez de trocar um pelo outro.

Teste mental: para N = 4, o resultado esperado é 1 + 2 + 3 + 4 = 10. Ajuste a linha dentro do laço com essa ideia e me conte o que mudou.

**Você:** Entendi: eu estava substituindo a soma pelo i em vez de acumular. Corrigi e, para N = 4, saiu 10.

**DIO Agent:** Isso. Você destravou no ponto certo: acumular é diferente de substituir. Esse mesmo cuidado vale para contadores e médias em outros desafios.
