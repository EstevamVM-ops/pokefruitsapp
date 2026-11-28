# PokefruitApp

Aplicativo desenvolvido em Flet para ler QR Codes de Pokefruits, consultar os dados no PokefruitServer e armazená-los localmente em SQLite.

## Estrutura

- `src/main.py`: inicialização e navegação.
- `src/view.py`: leitura do QR Code e tela de detalhes.
- `src/model.py`: modelo de dados Pokefruit.
- `src/database.py`: banco de dados SQLite.
- `src/network.py`: comunicação HTTP com o servidor.
- `pokefruitserver/`: servidor Flask e arquivo de dados JSON.

## 1. Instalar o aplicativo

Na pasta principal do repositório:

```bash
python -m venv .venv
```

Ative o ambiente virtual e instale as dependências:

```bash
pip install -r requirements.txt
```

## 2. Iniciar o servidor

Abra outro terminal na pasta `pokefruitserver`:

```bash
python -m venv .venv
```

Ative o ambiente virtual e instale:

```bash
pip install -r requirements.txt
python app.py
```

O servidor será iniciado na porta 5000.

### Testar a rota

Abra no navegador:

```
http://127.0.0.1:5000/
```

Para consultar a Pokefruit de teste:

```
http://127.0.0.1:5000/fetch/233cc9cdf6fb4cfc48cc78a4bdc907d76
```

O servidor deve retornar os dados da Pokefruit em JSON. Um código inexistente retorna HTTP 404.

## 3. Executar o aplicativo

Na pasta principal do repositório:

```bash
python src/main.py
```

O aplicativo usa por padrão o servidor em `http://127.0.0.1:5000`.

Se o servidor estiver em outro computador ou dispositivo, configure a variável `POKEFRUIT_API_URL` com o endereço IP desse computador, sem adicionar `/fetch`.

No Windows PowerShell, por exemplo:

```powershell
$env:POKEFRUIT_API_URL="http://192.168.0.10:5000"
```

## Observação

A leitura pela câmera depende do suporte do navegador/dispositivo e precisa ser testada no ambiente de execução. O servidor e o aplicativo devem estar na mesma rede quando forem executados em computadores diferentes.
