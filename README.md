# Generate WhatsApp Logs

Este projeto consiste em um script Python que gera logs simulados de conversas de WhatsApp entre pacientes e uma clínica de saúde ("Clínica Saúde"). O objetivo principal é simular o processo de agendamento de consultas em português (BR), incluindo gargalos e problemas comuns de comunicação que ocorrem no dia a dia.

## Características

O script simula de forma realista as interações e os diferentes cenários que podem ocorrer durante o atendimento ao cliente, tais como:
- **Tempos de espera e demoras:** Simulação da disponibilidade da recepcionista, com variações desde alguns minutos até várias horas de atraso.
- **Cancelamentos por demora:** Porcentagem de pacientes que desistem e cancelam devido ao longo tempo de espera.
- **Problemas de formato:** Envio de mensagens de voz e fotos embaçadas (ex: da carteirinha do convênio), o que exige intervenção manual, solicitação dos dados em texto e provoca atrasos adicionais.
- **Revisão de disponibilidade:** Consulta simulada em sistemas que pode resultar em ter que propor outra data se não houver vagas disponíveis.
- **Verificação do convênio:** Demora simulada pela validação dos dados no portal do plano de saúde.
- **Confirmações e lembretes:** Envio de mensagens de confirmação após a autorização e lembretes automáticos 24 horas antes da consulta.

## Estrutura do Projeto

- `main.py`: O script principal em Python que contém a lógica para gerar os registros das conversas.
- `logs_clinica_br.txt`: Arquivo de texto gerado pelo script que contém o histórico simulado dos chats.
- `pyproject.toml` e `uv.lock`: Arquivos de configuração e bloqueio de dependências (gerenciados pela ferramenta de pacotes Python [uv](https://github.com/astral-sh/uv)).

## Uso

Para gerar os registros de WhatsApp simulados, siga estes passos:

1. Certifique-se de ter o Python instalado no seu ambiente.
2. (Opcional) Crie e ative o ambiente virtual na pasta do projeto.
3. Execute o script principal:

```bash
python main.py
```

4. Ao finalizar a execução, o script gerará o arquivo `logs_clinica_br.txt` com as conversas geradas (você verá a mensagem "Arquivo gerado com sucesso!").

> **Nota:** Você pode modificar a quantidade de conversas a serem geradas abrindo o arquivo `main.py` e alterando o número fornecido para a função `generate_whatsapp_logs_br(100)` no final do código.

## Tecnologias / Requisitos

O script foi criado para funcionar de maneira simples e utiliza apenas módulos integrados na biblioteca padrão do Python:
- `random`
- `datetime`

Não requer a instalação de pacotes de terceiros para sua execução básica.
