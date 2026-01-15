#!/usr/bin/env bash
#
# AgentCompass Installation Script
# One-command installer for AgentCompass AI Agent Supervisor
#
# Usage:
#   curl -fsSL https://agentcompass.ai/install | bash
#
set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
REPO_URL="https://github.com/yourusername/agentcompass.git"
INSTALL_DIR="${HOME}/.agentcompass"
BIN_DIR="${HOME}/.local/bin"
REPO_NAME="agentcompass"

echo_step() {
    echo -e "\n${BLUE}==>${NC} ${GREEN}$1${NC}"
}

echo_warn() {
    echo -e "${YELLOW}WARNING:${NC} $1"
}

echo_error() {
    echo -e "${RED}ERROR:${NC} $1"
}

# Check prerequisites
check_prerequisites() {
    echo_step "Checking prerequisites..."
    
    # Check Python
    if ! command -v python3 &> /dev/null; then
        echo_error "Python 3 is not installed. Please install Python 3.9+ first."
        echo "Visit: https://www.python.org/downloads/"
        exit 1
    fi
    
    PYTHON_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
    if [[ "$(printf '%s\n' "3.9" "$PYTHON_VERSION" | sort -V | head -n1)" != "3.9" ]]; then
        echo_error "Python 3.9+ is required. Found: $PYTHON_VERSION"
        exit 1
    fi
    
    # Check pip
    if ! command -v pip3 &> /dev/null; then
        echo_error "pip3 is not installed. Please install pip first."
        exit 1
    fi
    
    echo "  ✓ Python $PYTHON_VERSION"
    echo "  ✓ pip3"
}

# Clone repository
clone_repo() {
    echo_step "Cloning AgentCompass repository..."
    
    if [ -d "${INSTALL_DIR}" ]; then
        echo_warn "AgentCompass already installed at ${INSTALL_DIR}"
        read -p "Do you want to update? [y/N] " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            echo "Installation cancelled."
            exit 0
        fi
        rm -rf "${INSTALL_DIR}"
    fi
    
    git clone --depth 1 "${REPO_URL}" "${INSTALL_DIR}"
    
    echo "  ✓ Repository cloned"
}

# Install dependencies
install_dependencies() {
    echo_step "Installing dependencies..."
    
    cd "${INSTALL_DIR}"
    
    # Create virtual environment
    python3 -m venv venv
    source venv/bin/activate
    
    # Upgrade pip
    pip install --upgrade pip
    
    # Install package and dependencies
    pip install -r requirements.txt
    
    echo "  ✓ Dependencies installed"
}

# Create symbolic link
create_symlink() {
    echo_step "Creating symbolic link..."
    
    mkdir -p "${BIN_DIR}"
    
    # Create wrapper script
    cat > "${BIN_DIR}/agentcompass" << 'WRAPPER'
#!/usr/bin/env bash
# AgentCompass wrapper script

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGENTCOMPASS_DIR="${HOME}/.agentcompass"

source "${AGENTCOMPASS_DIR}/venv/bin/activate"
cd "${AGENTCOMPASS_DIR}"
python -m agentcompass.main "$@"
WRAPPER

    chmod +x "${BIN_DIR}/agentcompass"
    
    # Add to PATH if not already present
    if [[ ":$PATH:" != *":${BIN_DIR}:"* ]]; then
        echo_warn "Add the following line to your shell profile (~/.bashrc, ~/.zshrc, etc.):"
        echo "  export PATH=\"${BIN_DIR}:\$PATH\""
    fi
    
    echo "  ✓ Symbolic link created at ${BIN_DIR}/agentcompass"
}

# Configure API key
configure_api_key() {
    echo_step "Configuring API key..."
    
    CONFIG_FILE="${INSTALL_DIR}/config.yaml"
    
    if [ ! -f "${CONFIG_FILE}" ]; then
        echo_error "Configuration file not found: ${CONFIG_FILE}"
        return
    fi
    
    echo "You need to set your DeepSeek API key to use AgentCompass."
    echo "Get your API key from: https://platform.deepseek.com/"
    echo
    
    read -p "Enter your DeepSeek API key (or press Enter to skip): " api_key
    echo
    
    if [ -n "$api_key" ]; then
        # Create .env file
        cat > "${INSTALL_DIR}/.env" << EOF
# AgentCompass Environment Variables
# API Keys - Set these or use environment variables
export AGENTCOMPASS_API_KEY="$api_key"
EOF
        
        # Source .env
        source "${INSTALL_DIR}/.env"
        
        echo "  ✓ API key configured"
        echo_warn "Don't forget to source the .env file or add it to your shell profile:"
        echo "  source ${INSTALL_DIR}/.env"
    else
        echo_warn "API key not set. You can set it later using:"
        echo "  export AGENTCOMPASS_API_KEY='your-api-key'"
    fi
}

# Final message
show_final_message() {
    echo_step "Installation Complete! 🎉"
    
    echo
    echo "To get started:"
    echo
    echo "1. If you haven't already, set your API key:"
    echo "   source ${INSTALL_DIR}/.env"
    echo
    echo "2. Run AgentCompass:"
    echo "   agentcompass"
    echo
    echo "3. For help:"
    echo "   agentcompass --help"
    echo
    echo "Documentation: https://docs.agentcompass.ai"
    echo "GitHub: https://github.com/yourusername/agentcompass"
    echo
    echo "Happy coding with AI supervision! 🧭"
}

# Main installation flow
main() {
    echo
    echo -e "${GREEN}╔════════════════════════════════════════════════════════════╗${NC}"
    echo -e "${GREEN}║                                                            ║${NC}"
    echo -e "${GREEN}║   🧭  AgentCompass - AI Agent Supervisor Installer         ║${NC}"
    echo -e "${GREEN}║                                                            ║${NC}"
    echo -e "${GREEN}║   The intelligent guide for your AI coding assistant       ║${NC}"
    echo -e "${GREEN}║                                                            ║${NC}"
    echo -e "${GREEN}╚════════════════════════════════════════════════════════════╝${NC}"
    echo
    
    check_prerequisites
    clone_repo
    install_dependencies
    create_symlink
    configure_api_key
    show_final_message
}

# Run installation
main
