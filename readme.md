# PokefruitApp

Aplicativo desenvolvido em Flet para ler QR Codes de Pokefruits, consultar os dados no PokefruitServer e armazená-los localmente em SQLite.

## Integrantes
- [Preencher nome do integrante 1]
- [Preencher nome dos demais integrantes]

## Estrutura
- `src/main.py`: inicialização e navegação.
- `src/view.py`: leitor de QR Code e tela de detalhes.
- `src/model.py`: modelo de dados Pokefruit.
- `src/database.py`: banco de dados SQLite.
- `src/network.py`: comunicação HTTP com o servidor.

## Instalação
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

## Configuração do servidor
Quando o PokefruitServer estiver pronto, configure a variável de ambiente `POKEFRUIT_API_URL` com a rota que recebe o código, usando `{code}` no lugar do código lido.

Exemplo:
```
POKEFRUIT_API_URL=http://127.0.0.1:8000/pokefruits/{code}
```

## Execução
Execute a partir da pasta do projeto:
```bash
python src/main.py
```

O recurso de câmera depende do suporte do dispositivo e do navegador. A consulta HTTP só poderá ser testada quando o servidor estiver disponível.
