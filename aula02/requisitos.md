# Requisitos: aplicativo de kits

## Requisitos funcionais
| ID | Descrição | História |
|---|---|---|
| RF01 | Cadastra roupa com dados do produto  | H1 |
| RF02 | Listar roupas cadastradas, mostrando nome e preço | H2 |
| RF03 | Editar dados do produto | H3 |

## Regras de negócio
| ID | Regra | Confirmada ou a confirmar (impacto) |
|---|---|---|
| RN01 | As roupas tem q ter pelo menos uma imagem | Confirmada |
| RN02 | O nome da roupa tem que haver no minimo tres caracteres  |  |

## Requisito de qualidade
| ID | O que medir | Condição | Limite | Estado |
|---|---|---|---|---|
| RQ01 | Quantos dados do cadastro continuam iguais após reabrir o programa | Cadastrar uma roupa, fechar o programa normalmente e abrir de novo | 2 de 2 dados preservados: nome e preço | Confirmado |

## Critérios da RN principal
| ID | Dado | Quando | Então | Tipo |
|---|---|---|---|---|
| CA01 | Uma roupa com os dados preenchidos | Cadastrar com imagem valida  | A roupa eh cadastrada | válido |
| CA02 | Uma roupa com os dados preenchidos | Cadastrar com imagem invalida | O cadastro eh recusado | recusa |
| CA03 | Uma roupa com os dados preenchidos e exatamente uma imagem | Clico em salvar  | A roupa eh cadastrada com a imagem anexada | fronteira |

## Matriz de rastreabilidade
| Regra | História | Critério | Teste previsto |
|---|---|---|---|
| RN01 | H1 | CA01 | test_aceita_cadastro_com_imagem |
| RN01 | H1 | CA02 | test_recusa_cadastro_com_imagens_invalidas |
| RN01 | H1 | CA03 | test_aceita_cadastro_com_exatamente_uma_imagem |
