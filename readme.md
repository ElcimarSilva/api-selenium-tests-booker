## . Links de referencias de apis que serão utilizadas nos testes

- https://restful-booker.herokuapp.com/apidoc/index.html
- https://dummyjson.com/docs/recipes#recipes-add## Como usar no Windows


## .  Projeto modelo: Python + Selenium

Projeto base para automação de navegador com **Python** e **Selenium**, com estrutura organizada e exemplos didáticos.

### . Ambiente virtual (recomendado)

```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### . Rodar exemplos

Sempre na **raiz do projeto** (onde está `requirements.txt`):

```cmd
python tests/yourscript.py
```

## . Executar testes com pytest:
    - ```pytest test_assertions_examples.py -v```
    - ```python -m pytest test_assertions_examples.py -v```
    - ```pytest -m api -v```

## . Criar um novo robô

1. Use o driver centralizado para não repetir configuração:

```python
from core.driver import create_driver, quit_driver

driver = create_driver()
try:
    driver.get("https://...")
    # suas ações
finally:
    quit_driver(driver)
```


## . Gerar o requirements

```cmd
pip freeze > requirements.txt
```