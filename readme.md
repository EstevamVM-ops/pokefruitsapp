# PokefruitApp

Aplicativo desenvolvido em Flet para ler QR Codes de Pokefruits, consultar os dados no PokefruitServer e armazená-los localmente em SQLite.

## Autores

- Estevam Vigilato Matsuyama
- Magno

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

### Testar as rotas

Para verificar se o servidor está funcionando, abra no navegador:

```
http://127.0.0.1:5000/
```

Para consultar a Pokefruit de teste:

```
http://127.0.0.1:5000/fetch/233cc9cdf6fb4cfc48cc78a4bdc907d76
```

O servidor deve retornar os dados da Pokefruit em JSON. Um código inexistente retorna HTTP 404.

Para listar todas as Pokefruits cadastradas, acesse:

```
http://127.0.0.1:5000/pokefruits
```

Essa rota retorna uma lista JSON com todos os registros do arquivo `data.json`.

## 3. Executar o aplicativo

Com o ambiente virtual do aplicativo ativado, volte para a pasta principal do repositório e execute:

```bash
flet run --web src/main.py
```

O aplicativo será aberto no navegador. **Esse modo é importante para testar a câmera no Windows**, pois o controle `flet-camera` não oferece suporte ao aplicativo desktop nativo do Windows. A câmera é compatível com navegador, Android e iOS.

Quando o navegador pedir permissão para usar a câmera, permita o acesso.

O aplicativo usa por padrão o servidor em `http://127.0.0.1:5000`.

Se o servidor estiver em outro computador ou dispositivo, configure a variável `POKEFRUIT_API_URL` com o endereço IP desse computador, sem adicionar `/fetch`.

No Windows PowerShell, por exemplo:

```powershell
$env:POKEFRUIT_API_URL="http://192.168.0.10:5000"
```

## 4. Fluxo de funcionamento

1. Inicie o PokefruitServer.
2. Abra o PokefruitApp no navegador.
3. Clique em **Ler** e permita o acesso à câmera.
4. Aponte a câmera para o QR Code de uma Pokefruit cadastrada.
5. Se a câmera não funcionar, use o campo **Código do Pokefruit** e informe o código de teste abaixo.
6. O aplicativo consulta `GET /fetch/<code>` no servidor.
7. Após receber os dados, salva a Pokefruit no banco SQLite local e abre a tela de detalhes.

Código da Pokefruit de teste:

```text
233cc9cdf6fb4cfc48cc78a4bdc907d76
```

## 5. Executar os testes

O projeto possui testes automatizados para o modelo de dados, o banco SQLite e as rotas do PokefruitServer.

Na pasta principal, instale as dependências necessárias aos testes:

```bash
pip install requests "Flask>=3.0,<4"
```

No Windows PowerShell:

```powershell
$env:PYTHONPATH="src"
python -m unittest discover -s tests -v
```

Também há uma rotina no GitHub Actions que executa os testes e verifica a sintaxe do Python a cada atualização da branch `main` ou abertura de Pull Request.

## Observações

- O servidor e o aplicativo devem estar na mesma rede quando forem executados em computadores diferentes.
- O endereço `127.0.0.1` funciona quando o aplicativo e o servidor estão no mesmo computador.
- A leitura da câmera ainda precisa ser testada no navegador/dispositivo usado na apresentação.
