#!/usr/bin/env python3
"""
ModelHub Web Server
Serves the web interface on localhost:3000

Usage:
    python server.py              # Start on port 3000
    python server.py --port 8080  # Custom port
    python server.py --reload     # Auto-reload on changes
"""
import http.server
import socketserver
import os
import sys
import json
from pathlib import Path
from urllib.parse import urlparse, parse_qs

PORT = 3000
WEB_DIR = Path(__file__).parent / "web"


class ModelHubHandler(http.server.SimpleHTTPRequestHandler):
    """Custom handler for ModelHub web interface."""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_DIR), **kwargs)
    
    def do_GET(self):
        """Handle GET requests."""
        parsed = urlparse(self.path)
        
        # API endpoint for provider info
        if parsed.path == '/api/providers':
            self.send_json_response(self.get_providers())
            return
        
        if parsed.path == '/api/config':
            self.send_json_response(self.get_config())
            return
        
        # Serve static files
        return super().do_GET()
    
    def do_POST(self):
        """Handle POST requests."""
        parsed = urlparse(self.path)
        
        if parsed.path == '/api/chat':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')
            try:
                data = json.loads(body)
                response = self.handle_chat(data)
                self.send_json_response(response)
            except json.JSONDecodeError:
                self.send_json_response({"error": "Invalid JSON"}, 400)
            return
        
        if parsed.path == '/api/test':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')
            try:
                data = json.loads(body)
                response = self.test_provider(data)
                self.send_json_response(response)
            except json.JSONDecodeError:
                self.send_json_response({"error": "Invalid JSON"}, 400)
            return
        
        self.send_json_response({"error": "Not found"}, 404)
    
    def get_providers(self):
        """Return provider information."""
        return {
            "providers": [
                {
                    "id": k,
                    "name": v["name"],
                    "icon": v["icon"],
                    "color": v["color"],
                    "models": v["models"],
                    "region": v["region"],
                    "configured": v["configured"]
                }
                for k, v in self.get_provider_data().items()
            ]
        }
    
    def get_provider_data(self):
        """Load provider data from unified_client."""
        sys.path.insert(0, str(Path(__file__).parent / "src"))
        from unified_client import UnifiedClient
        
        client = UnifiedClient()
        providers = {}
        
        provider_info = {
            "deepseek": {"icon": "🔍", "color": "#6366f1"},
            "openai": {"icon": "🟢", "color": "#10a37f"},
            "anthropic": {"icon": "🟠", "color": "#d97706"},
            "google": {"icon": "🔵", "color": "#4285f4"},
            "cohere": {"icon": "⚫", "color": "#1a1a1a"},
            "azure": {"icon": "🔷", "color": "#0078d4"},
            "bedrock": {"icon": "🟤", "color": "#ff9900"},
            "ollama": {"icon": "🦙", "color": "#ff6b35"},
            "zhipu": {"icon": "🟣", "color": "#7c3aed"},
            "moonshot": {"icon": "🌙", "color": "#6366f1"},
            "alibaba": {"icon": "🟡", "color": "#f59e0b"},
            "baidu": {"icon": "🔴", "color": "#2932e1"},
            "tencent": {"icon": "🟣", "color": "#12b7f5"},
            "minimax": {"icon": "🟢", "color": "#22c55e"},
            "lingyi": {"icon": "🔵", "color": "#3b82f6"},
            "skywork": {"icon": "☁️", "color": "#0ea5e9"},
            "doubao": {"icon": "🎵", "color": "#f43f5e"},
            "stepfun": {"icon": "⭐", "color": "#8b5cf6"}
        }
        
        for name in client.get_available_providers():
            models = [m for m, cfg in client.DEFAULT_MODELS.items() if cfg.provider.value == name]
            providers[name] = {
                "name": name.capitalize(),
                "icon": provider_info.get(name, {}).get("🔍", "🤖"),
                "color": provider_info.get(name, {}).get("color", "#6366f1"),
                "models": models,
                "region": "Global" if name not in ["zhipu", "moonshot", "alibaba", "baidu", "tencent", "minimax", "lingyi", "skywork", "doubao", "stepfun"] else "China",
                "configured": False
            }
        
        return providers
    
    def get_config(self):
        """Return current configuration."""
        sys.path.insert(0, str(Path(__file__).parent / "src"))
        from unified_client import UnifiedClient
        
        client = UnifiedClient()
        return {
            "default_provider": client.config.get("default_provider", "deepseek"),
            "default_model": client.config.get("default_model", "deepseek-chat"),
            "providers": list(client.get_available_providers()),
            "models": list(client.get_available_models())
        }
    
    def handle_chat(self, data):
        """Handle chat request."""
        provider = data.get("provider", "deepseek")
        model = data.get("model", "deepseek-chat")
        message = data.get("message", "")
        
        # In demo mode, return simulated response
        return {
            "response": f"这是一个来自 **{provider}** ({model}) 的模拟响应。\n\n您说：{message}\n\n在实际使用中，请配置API密钥以获得真实响应。",
            "provider": provider,
            "model": model,
            "demo": True
        }
    
    def test_provider(self, data):
        """Test provider API key."""
        provider = data.get("provider")
        api_key = data.get("api_key")
        
        # Demo mode - just validate format
        if not api_key:
            return {"success": False, "error": "API key required", "demo": True}
        
        if provider == "deepseek" and api_key.startswith("sk-"):
            return {"success": True, "message": "API key format valid (demo mode)", "demo": True}
        
        return {"success": True, "message": "API key received (demo mode - requires real key for actual test)", "demo": True}
    
    def send_json_response(self, data, status=200):
        """Send JSON response."""
        response = json.dumps(data, ensure_ascii=False, indent=2)
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", len(response))
        self.end_headers()
        self.wfile.write(response.encode("utf-8"))
    
    def log_message(self, format, *args):
        """Custom logging."""
        print(f"[{self.log_date_time_string()}] {format % args}")


def run_server(port=PORT):
    """Run the web server."""
    print(f"""
╔════════════════════════════════════════════════════════════════╗
║                                                                ║
║   🏠 ModelHub Web Interface                                    ║
║                                                                ║
║   Server running at:                                           ║
║   ► http://localhost:{port}                                      ║
║   ► http://127.0.0.1:{port}                                     ║
║                                                                ║
║   API Endpoints:                                               ║
║   ► GET  /api/providers  - List all providers                  ║
║   ► GET  /api/config    - Current configuration               ║
║   ► POST /api/chat      - Send chat message (demo)            ║
║   ► POST /api/test      - Test provider API key               ║
║                                                                ║
║   Press Ctrl+C to stop                                         ║
║                                                                ║
╚════════════════════════════════════════════════════════════════╝
""")
    
    with socketserver.TCPServer(("", port), ModelHubHandler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n👋 Server stopped")
            sys.exit(0)


if __name__ == "__main__":
    port = PORT
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "--port" and len(sys.argv) > 2:
            try:
                port = int(sys.argv[2])
            except ValueError:
                print("Invalid port number")
                sys.exit(1)
        elif sys.argv[1] == "--help":
            print(__doc__)
            sys.exit(0)
        else:
            print(f"Unknown option: {sys.argv[1]}")
            print("Usage: python server.py [--port PORT]")
            sys.exit(1)
    
    run_server(port)
