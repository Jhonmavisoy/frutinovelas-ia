# 🌐 GUÍA COMPLETA: CÓMO USAR E IMPLEMENTAR OMNIROUTE EN ANTIGRAVITY

**OmniRoute** ya está **instalado y totalmente funcional** en tu equipo local dentro de:  
📁 `C:\Users\jhonm\OneDrive\Imágenes\Desktop\VIDEOS IA\OmniRoute`

---

## 🚀 1. ¿Qué es OmniRoute y qué ventajas te da?

OmniRoute es un **Gateway / Router inteligente universal de IA** (MIT) que unifica más de **375 proveedores de IA (150+ gratuitos)** y más de **1,400 modelos** (Claude, GPT-4o, Gemini 1.5/2.0, DeepSeek R1/V3, Kimi, GLM, Qwen, etc.) bajo un único endpoint local:

- **Auto-fallback:** Si un proveedor se queda sin saldo o da error de cuota, salta automáticamente al siguiente sin interrumpir tu trabajo.
- **Compresión RTK + Caveman:** Ahorra entre 15% y 95% de tokens comprimiendo contextos largos.
- **Servidor MCP nativo:** Se comunica directamente con agentes como Antigravity mediante el estándar Model Context Protocol (MCP).
- **Dashboard Web interactivo:** Para gestionar proveedores, llaves API, estadísticas y enrutamiento visual.

---

## ⚡ 2. Cómo Iniciar OmniRoute

Abre una terminal (PowerShell) y navega a la carpeta de OmniRoute:

```powershell
cd "c:\Users\jhonm\OneDrive\Imágenes\Desktop\VIDEOS IA\OmniRoute"
node bin/omniroute.mjs serve
```

*Por defecto levantará el servicio en:*  
`http://localhost:20128/` (Dashboard Web)  
`http://localhost:20128/v1/` (Endpoint OpenAI compatible)

---

## 🔌 3. Cómo Implementarlo en Antigravity

Antigravity puede interactuar con OmniRoute de **dos formas**:

### Método A: Como Servidor MCP (Para que Antigravity use sus herramientas directamente)
Puedes registrar OmniRoute dentro de tu archivo de configuración de MCP en:  
`C:\Users\jhonm\.gemini\antigravity-ide\mcp_config.json` (o `.gemini/antigravity-ide/mcp/omniroute.json`):

```json
{
  "mcpServers": {
    "omniroute": {
      "command": "node",
      "args": [
        "c:/Users/jhonm/OneDrive/Imágenes/Desktop/VIDEOS IA/OmniRoute/bin/omniroute.mjs",
        "mcp"
      ],
      "env": {}
    }
  }
}
```

### Método B: Para redirigir peticiones de modelos y herramientas
Cualquier herramienta o script de Python / Node / CLI (Cursor, Claude Code, Cline, etc.) puede apuntar a OmniRoute configurando:

- **Base URL:** `http://localhost:20128/v1`
- **API Key:** `omniroute` (o la llave maestra que configures en el `.env`)

---

## 🛠️ 4. Comandos útiles de OmniRoute en CLI

| Comando | Acción |
| :--- | :--- |
| `node bin/omniroute.mjs serve` | Inicia el servidor Gateway y el panel web |
| `node bin/omniroute.mjs dashboard` | Abre el dashboard web en tu navegador |
| `node bin/omniroute.mjs providers` | Configura o lista los proveedores de IA conectados |
| `node bin/omniroute.mjs mcp status` | Verifica el estado del servidor MCP |
| `node bin/omniroute.mjs chat "Hola"` | Prueba una consulta directa por terminal |
| `node bin/omniroute.mjs doctor` | Diagnóstico automático de salud y conectividad |
