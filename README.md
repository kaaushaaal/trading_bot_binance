Binance Futures Testnet Trading Bot (USDT-M)
============================================

A Python-based trading bot for placing orders on **Binance Futures Testnet (USDT-M)** using **direct REST API calls** with manual request signing.The project provides both a **CLI interface** and a **Streamlit-based UI**.

Features
--------

*   Place **MARKET** and **LIMIT** orders on Binance Futures Testnet
    
*   Supports both **BUY** and **SELL**
    
*   Uses **direct REST API calls** (no python-binance)
    
*   Manual **HMAC SHA256 request signing**
    
*   **CLI interface** built with Typer
    
*   **Web UI** built with Streamlit
    
*   Input validation and structured logging
    
*   Graceful error handling
    

Project Structure
-----------------

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   trading_bot/  ├── bot/  │   ├── __init__.py  │   ├── client.py          # REST client + request signing  │   ├── validators.py      # Input validation  │   └── logging_config.py  # Logging configuration  │  ├── app.py                 # Core trading logic  ├── cli.py                 # CLI entry point (Typer)  ├── ui.py                  # Streamlit UI  ├── requirements.txt  ├── README.md  └── logs/      └── bot.log   `

Setup Instructions
------------------

### 1\. Clone the repository / extract zip

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   cd trading_bot   `

### 2\. Create and activate virtual environment (recommended)

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   python -m venv venv  source venv/bin/activate      # Linux / Mac  venv\Scripts\activate         # Windows   `

### 3\. Install dependencies

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   pip install -r requirements.txt   `

### 4\. Configure Binance Futures Testnet credentials

Set environment variables:

**Linux / Mac**

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   export BINANCE_API_KEY=your_testnet_api_key  export BINANCE_API_SECRET=your_testnet_api_secret   `

**Windows (PowerShell)**

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   setx BINANCE_API_KEY "your_testnet_api_key"  setx BINANCE_API_SECRET "your_testnet_api_secret"   `

How to Run — CLI
----------------

### MARKET Order

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   python cli.py place-order \    --symbol BTCUSDT \    --side BUY \    --order-type MARKET \    --quantity 0.001   `

### LIMIT Order

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   python cli.py place-order \    --symbol BTCUSDT \    --side SELL \    --order-type LIMIT \    --quantity 0.001 \    --price 60000   `

How to Run — Streamlit UI (IMPORTANT)
-------------------------------------

### Start the Streamlit app

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   streamlit run ui.py   `

### What the UI provides

*   Dropdowns for **Symbol**, **Side**, and **Order Type**
    
*   Numeric inputs for **Quantity** and **Price**
    
*   Button to place order
    
*   Real-time success / error messages
    
*   Uses the same backend logic as the CLI
    

> The Streamlit UI is optional and provided as a bonus interface for easier interaction.

Logging
-------

*   Log file location: logs/bot.log
    
*   Logs include:
    
    *   Order request payloads
        
    *   Binance API responses
        
    *   Validation errors
        
    *   Network and runtime exceptions
        

Error Handling & Validation
---------------------------

The application handles:

*   Invalid CLI/UI inputs
    
*   Missing API credentials
    
*   Binance API errors
    
*   Network failures
    

Errors are:

*   Logged to file
    
*   Displayed clearly in CLI or UI
    

Assumptions
-----------

*   User has an active **Binance Futures Testnet (USDT-M)** account
    
*   Sufficient testnet balance is available
    
*   Only **MARKET** and **LIMIT** orders are required by default
    
*   Streamlit UI is an optional bonus feature
    

Tech Stack
----------

*   Python 3.x
    
*   requests
    
*   typer
    
*   streamlit
    
*   python-dotenv
    
*   Python logging