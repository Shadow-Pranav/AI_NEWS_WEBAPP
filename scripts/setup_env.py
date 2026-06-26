"""
Environment setup script
Configures the project for first-time use
"""
import os
import sys


def create_directories():
    """Create necessary directories"""
    directories = [
        'data/cache',
        'data/logs',
        'data/exports',
        'data/user_data',
        'static/images',
        'static/css',
        'static/js'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✓ Created directory: {directory}")


def create_env_file():
    """Create .env file if it doesn't exist"""
    if not os.path.exists('.env'):
        env_content = """# NewsAPI Configuration
NEWS_API_KEY=your_newsapi_key_here

# App Configuration
DEBUG=True
LOG_LEVEL=INFO

# Cache Configuration
CACHE_TTL=3600
MAX_CACHE_SIZE=1000
"""
        with open('.env', 'w') as f:
            f.write(env_content)
        print("✓ Created .env file")
        print("  ⚠️  Please update .env with your NewsAPI key")
    else:
        print("✓ .env file already exists")


def check_requirements():
    """Check if all requirements are installed"""
    print("\nChecking requirements...")
    try:
        import streamlit
        print("✓ Streamlit installed")
    except ImportError:
        print("✗ Streamlit not found. Run: pip install -r requirements.txt")
        return False
    
    try:
        import requests
        print("✓ Requests installed")
    except ImportError:
        print("✗ Requests not found. Run: pip install -r requirements.txt")
        return False
    
    return True


def main():
    """Run setup"""
    print("=" * 50)
    print("AI News Web App - Environment Setup")
    print("=" * 50)
    
    print("\n1. Creating directories...")
    create_directories()
    
    print("\n2. Creating environment file...")
    create_env_file()
    
    print("\n3. Checking requirements...")
    if check_requirements():
        print("\n" + "=" * 50)
        print("✓ Setup completed successfully!")
        print("Next steps:")
        print("  1. Update .env with your NewsAPI key")
        print("  2. Run: streamlit run app.py")
        print("=" * 50)
    else:
        print("\n✗ Setup incomplete. Install missing requirements.")
        sys.exit(1)


if __name__ == "__main__":
    main()