# Sistema de Distribuição de Revisores

Sistema desenvolvido em Python para automatizar a distribuição de revisores dos gabinetes do Tribunal Regional Eleitoral, conforme a ordem cronológica das datas de posse.

## Funcionalidades

- Cadastro e atualização de relatores
- Registro da data de posse
- Exclusão de gabinetes
- Redistribuição automática dos revisores
- Interface gráfica desenvolvida com CustomTkinter
- Banco de dados SQLite

## Tecnologias

- Python 3
- CustomTkinter
- SQLite
- tkcalendar
- Pillow

## Estrutura do Projeto

```text
.
├── main.py
├── interface.py
├── banco.py
├── revisores.py
├── revisores.db
├── requirements.txt
└── README.md
```

## Como executar

1. Clone o repositório:

```bash
git clone https://github.com/SEU_USUARIO/sistema-distribuicao-revisores.git
```

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Execute o sistema:

```bash
python main.py
```

## Licença

Projeto desenvolvido para fins acadêmicos e de automação interna.
