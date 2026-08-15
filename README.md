# Gerador de Senhas

Aplicação web desenvolvida em **Python** com **Streamlit** para geração de senhas personalizadas e aleatórias.

O usuário pode definir o tamanho da senha, entre **4 e 50 caracteres**, e escolher quais tipos de caracteres deseja incluir: letras maiúsculas, letras minúsculas, números e símbolos.

## Funcionalidades

* Geração de senhas aleatórias;
* Definição personalizada do tamanho da senha;
* Opção de incluir letras maiúsculas;
* Opção de incluir letras minúsculas;
* Opção de incluir números;
* Opção de incluir símbolos;
* Exibição da senha gerada;
* Informação sobre a quantidade de caracteres da senha;
* Validação para garantir que pelo menos um tipo de caractere seja selecionado.

## Tecnologias utilizadas

* **Python**
* **Streamlit**
* **Random**
* **String**

## Objetivo

O projeto foi desenvolvido como uma aplicação simples e intuitiva para praticar **Python, lógica de programação, criação de interfaces com Streamlit e manipulação de strings**.

## Como executar

Instale o Streamlit:

```bash
pip install streamlit
```

Depois, execute a aplicação:

```bash
streamlit run app.py
```

A aplicação será aberta no navegador.

## Observação

Este projeto tem finalidade **educacional**. Para aplicações que exigem segurança criptográfica, recomenda-se utilizar um gerador de números aleatórios criptograficamente seguro, como o módulo `secrets` do Python, em vez de `random`.
      
