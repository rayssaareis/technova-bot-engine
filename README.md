# TechNova Bot Engine v2.5 🚀

**TechNova Bot Engine** é uma interface inteligente de atendimento ao cliente baseada em **Ollama (Llama 3)**. Projetada para automação no varejo, a arquitetura foca em gerenciamento de memória eficiente, injeção de contexto dinâmico e execução local privada.

## 🛠 Diferenciais Técnicos

* **Injeção de Estado Dinâmico:** Contextualização em tempo real (data, hora e status operacional) integrada diretamente ao prompt do sistema.
* **Sliding Window Memory:** Gerenciamento de histórico via buffer **FIFO** (First-In-First-Out), prevenindo estouro de tokens e mantendo a relevância.
* **Knowledge Base Desacoplada:** Separação lógica entre políticas de negócio e catálogo de produtos para manutenção ágil.
* **Local-First Architecture:** Processamento via Ollama, garantindo latência reduzida e total privacidade de dados.
* **Strict Business Logic:** Governança rígida sobre diretrizes de descontos, métodos de pagamento e tom de voz da marca.

## 🏗 Arquitetura do Sistema

A engine utiliza uma estrutura de **Memória Indexada**:
1.  **Index[0]:** System Prompt persistente (Diretrizes de comportamento).
2.  **Index[1:N]:** Janela deslizante de interações recentes.

## 🚀 Guia de Início Rápido

### Pré-requisitos
* Python 3.8 ou superior.
* [Ollama](https://ollama.ai/) instalado.
* Modelo Llama 3 local: `ollama pull llama3`.

