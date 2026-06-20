# API de Cadastro — Cenário 1 (GitHub Flow)

Projeto fictício utilizado na disciplina de **Gerência de Configuração de Software (GCS)** para
demonstrar, na prática, o modelo de ramificação **GitHub Flow**.

## Contexto do cenário

> Startup em ritmo acelerado: integração contínua e deploy imediato. Cada entrega deve ser
> pequena e revisada via *pull request* antes de ir para a `main`.

## Sobre o projeto

API simples de cadastro de usuários (em memória), escrita em Python. Serve apenas como base
para exercitar o fluxo de versionamento — o foco da prova é o **modelo de ramificação**, não a
aplicação em si.

## Como o GitHub Flow é aplicado aqui

1. A `main` está sempre implantável.
2. Toda mudança nasce em uma branch curta criada a partir da `main`.
3. A branch é enviada e revisada via **Pull Request**.
4. O merge na `main` só acontece **após aprovação** (simulada nesta prova).
5. Um workflow de CI (`.github/workflows/ci.yml`) roda a cada push/PR, garantindo que a `main`
   nunca receba código que quebre os testes.

## Integrante

- Felipe Antunes Gomes de Sá
