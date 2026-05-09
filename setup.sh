#!/bin/bash

# SMS Service - Local Setup Script
# This script automates the setup process for local testing

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}╔════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║        SMS Service - Local Setup & Testing             ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════╝${NC}"

# Check Python installation
echo -e "\n${YELLOW}Step 1: Checking Python installation...${NC}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python 3 is not installed${NC}"
    echo "Please install Python 3.7 or higher from https://www.python.org/"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | awk '{print $2}')
echo -e "${GREEN}✅ Python ${PYTHON_VERSION} found${NC}"

# Create virtual environment
echo -e "\n${YELLOW}Step 2: Creating virtual environment...${NC}"
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo -e "${GREEN}✅ Virtual environment created${NC}"
else
    echo -e "${GREEN}✅ Virtual environment already exists${NC}"
fi

# Activate virtual environment
echo -e "\n${YELLOW}Step 3: Activating virtual environment...${NC}"
source venv/bin/activate
echo -e "${GREEN}✅ Virtual environment activated${NC}"

# Upgrade pip
echo -e "\n${YELLOW}Step 4: Upgrading pip...${NC}"
pip install --upgrade pip > /dev/null 2>&1
echo -e "${GREEN}✅ pip upgraded${NC}"

# Install dependencies
echo -e "\n${YELLOW}Step 5: Installing dependencies...${NC}"
pip install requests > /dev/null 2>&1
echo -e "${GREEN}✅ Dependencies installed${NC}"

# Verify files exist
echo -e "\n${YELLOW}Step 6: Verifying required files...${NC}"
FILES=("sms.py" "sms_example.py")
for file in "${FILES[@]}"; do
    if [ -f "$file" ]; then
        echo -e "${GREEN}✅ Found: $file${NC}"
    else
        echo -e "${RED}❌ Missing: $file${NC}"
        exit 1
    fi
done

# Check syntax
echo -e "\n${YELLOW}Step 7: Checking Python syntax...${NC}"
for file in "${FILES[@]}"; do
    if python3 -m py_compile "$file" 2>/dev/null; then
        echo -e "${GREEN}✅ $file - syntax OK${NC}"
    else
        echo -e "${RED}❌ $file - syntax error${NC}"
        exit 1
    fi
done

# Run local tests
echo -e "\n${YELLOW}Step 8: Running local tests...${NC}"
if [ -f "test_local.py" ]; then
    python3 test_local.py
    TEST_RESULT=$?
else
    echo -e "${YELLOW}⚠️  test_local.py not found, skipping tests${NC}"
    TEST_RESULT=0
fi

# Summary
echo -e "\n${BLUE}╔════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║                     SETUP COMPLETE                     ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════╝${NC}"

echo -e "\n${GREEN}✅ Setup completed successfully!${NC}"

echo -e "\n${YELLOW}Next Steps:${NC}"
echo "1. Update API credentials in sms.py:"
echo "   - DEFAULT_API_KEY"
echo "   - DEFAULT_SENDER_ID"
echo ""
echo "2. Run examples:"
echo "   python3 sms_example.py"
echo ""
echo "3. Run tests:"
echo "   python3 test_local.py"
echo ""
echo "4. Read the full testing guide:"
echo "   cat LOCAL_TESTING_GUIDE.md"
echo ""
echo -e "${YELLOW}Virtual Environment Activation:${NC}"
echo "source venv/bin/activate     # To activate"
echo "deactivate                   # To deactivate"
echo ""

if [ $TEST_RESULT -eq 0 ]; then
    echo -e "${GREEN}✅ All checks passed! Ready for testing.${NC}"
else
    echo -e "${YELLOW}⚠️  Some tests failed. Check the output above.${NC}"
fi

echo ""
