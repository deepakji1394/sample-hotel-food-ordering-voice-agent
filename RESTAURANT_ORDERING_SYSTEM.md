# Hotel Restaurant Ordering IVR System

## Overview
This is a voice-based Interactive Voice Response (IVR) system for hotel room service ordering. Guests can call and place food orders by speaking to an AI assistant that guides them through the entire ordering process.

## Features

### 🍽️ **Multi-Cuisine Menu**
- **Indian Cuisine**: Traditional dishes with authentic flavors
- **Chinese Cuisine**: Popular Chinese dishes with authentic taste
- **Italian Cuisine**: Classic Italian dishes

### 📋 **Complete Menu Structure**
Each cuisine includes 4 categories:
1. **Soups** - Appetizer soups
2. **Starters** - Small plates and appetizers  
3. **Main Course** - Primary dishes with sides
4. **Desserts** - Sweet endings

### 🎯 **Smart Ordering Process**
1. **Cuisine Selection** - Guest chooses their preferred cuisine
2. **Category-by-Category Ordering** - Systematic ordering through each category
3. **Quantity Selection** - Support for multiple quantities
4. **Room Number Collection** - For delivery purposes
5. **Order Confirmation** - Complete order summary with pricing
6. **Delivery Information** - Estimated delivery time

## Menu Details

### Indian Cuisine
**Soups:**
- Tomato Soup - ₹120
- Dal Soup - ₹100
- Mulligatawny Soup - ₹150
- Sweet Corn Soup - ₹110

**Starters:**
- Vegetable Samosa (2 pieces) - ₹80
- Mixed Vegetable Pakora - ₹90
- Tandoori Chicken (4 pieces) - ₹180
- Paneer Tikka - ₹160

**Main Course:**
- Butter Chicken with Rice - ₹280
- Dal Makhani with Naan - ₹220
- Chicken Biryani - ₹250
- Palak Paneer with Roti - ₹200

**Desserts:**
- Gulab Jamun (2 pieces) - ₹60
- Rice Kheer - ₹70
- Rasgulla (2 pieces) - ₹50
- Mango Kulfi - ₹80

### Chinese Cuisine
**Soups:**
- Hot & Sour Soup - ₹130
- Sweet Corn Chicken Soup - ₹140
- Wonton Soup - ₹150
- Manchow Soup - ₹120

**Starters:**
- Vegetable Spring Rolls (4 pieces) - ₹100
- Chicken Lollipop (6 pieces) - ₹180
- Prawn Crackers - ₹90
- Chicken Manchurian - ₹160

**Main Course:**
- Chicken Fried Rice - ₹200
- Hakka Noodles - ₹180
- Szechuan Chicken with Rice - ₹250
- Sweet & Sour Pork - ₹220

**Desserts:**
- Vanilla Ice Cream - ₹60
- Fortune Cookie - ₹20
- Mango Pudding - ₹80
- Lychee in Syrup - ₹70

### Italian Cuisine
**Soups:**
- Minestrone Soup - ₹140
- Tomato Basil Soup - ₹130
- Cream of Mushroom Soup - ₹150
- Pasta e Fagioli - ₹120

**Starters:**
- Bruschetta (4 pieces) - ₹120
- Garlic Bread - ₹80
- Mozzarella Sticks (6 pieces) - ₹140
- Antipasto Platter - ₹200

**Main Course:**
- Spaghetti Carbonara - ₹280
- Margherita Pizza (12 inch) - ₹300
- Chicken Parmesan with Pasta - ₹320
- Mushroom Risotto - ₹250

**Desserts:**
- Tiramisu - ₹120
- Panna Cotta - ₹100
- Gelato (2 scoops) - ₹80
- Cannoli (2 pieces) - ₹90

## How It Works

### 1. **System Architecture**
```
User Speech → STT (Deepgram) → LLM (OpenAI) → TTS (Cartesia) → Agent Speech
```

### 2. **Ordering Flow**
```
Greeting → Cuisine Selection → Soup → Starter → Main Course → Dessert → Room Number → Confirmation → Delivery Info
```

### 3. **Key Features**
- **Natural Language Processing**: Understands various ways of ordering
- **Quantity Support**: "Two servings", "3 pieces", etc.
- **Price Calculation**: Automatic total calculation
- **Order Summary**: Complete breakdown before confirmation
- **Room Service**: Collects room number for delivery
- **Multilingual Support**: Works in multiple languages

## Technical Implementation

### Files Structure
```
livekit-voice-agent/
├── agent.py                 # Main agent code
├── restaurant_menu.py       # Menu data and utilities
├── pyproject.toml          # Dependencies
├── .env.local              # API keys (create this)
└── README files
```

### Key Components

#### 1. **RestaurantOrderingAgent Class**
- Contains the complete menu data
- Provides detailed instructions to the LLM
- Handles conversation flow

#### 2. **Menu Data Structure**
- Organized by cuisine and category
- Includes prices and descriptions
- Easy to modify and extend

#### 3. **AI Integration**
- **Speech-to-Text**: Deepgram for accurate transcription
- **Language Model**: OpenAI GPT-4o-mini for conversation
- **Text-to-Speech**: Cartesia for natural voice synthesis

## Usage Examples

### Example Conversation Flow

**Agent**: "Welcome to Hotel Restaurant! I'm your ordering assistant. We have three delicious cuisines available today: Indian cuisine with traditional flavors, Chinese cuisine with authentic taste, and Italian cuisine with classic dishes. Which cuisine would you like to order from today?"

**Guest**: "Chinese"

**Agent**: "Great choice! You've selected Chinese Cuisine. Let's start with soups. Here are our options:
- Hot & Sour Soup: ₹130
- Sweet Corn Chicken Soup: ₹140
- Wonton Soup: ₹150
- Manchow Soup: ₹120

What would you like for soups? You can also say 'skip' if you don't want anything from this category."

**Guest**: "Hot and sour soup, two servings"

**Agent**: "Added Hot & Sour Soup x2 to your order. Now let's choose from starters:
- Vegetable Spring Rolls (4 pieces): ₹100
- Chicken Lollipop (6 pieces): ₹180
- Prawn Crackers: ₹90
- Chicken Manchurian: ₹160

What would you like for starters?"

[Continues through all categories...]

**Agent**: "Perfect! Room 205. Here's your final order:

Chinese Cuisine:
  Soups:
    Hot & Sour Soup x2 = ₹260
  Starters:
    Vegetable Spring Rolls x1 = ₹100
  Main Course:
    Chicken Fried Rice x2 = ₹400
  Desserts:
    Mango Pudding x1 = ₹80

Total Amount: ₹840

Is this order correct? Please say 'yes' to confirm or 'no' to make changes."

**Guest**: "Yes"

**Agent**: "Excellent! Your order has been confirmed for Room 205.

Total amount: ₹840
Estimated delivery time: 20-30 minutes

Thank you for choosing our restaurant! Your order will be delivered shortly. Have a great day!"

## Setup Instructions

### 1. **Install Dependencies**
```bash
uv sync
```

### 2. **Download Model Files**
```bash
uv run agent.py download-files
```

### 3. **Create Environment File**
Create `.env.local` with your API keys:
```
DEEPGRAM_API_KEY=your_deepgram_key
OPENAI_API_KEY=your_openai_key
CARTESIA_API_KEY=your_cartesia_key
LIVEKIT_API_KEY=your_livekit_key
LIVEKIT_API_SECRET=your_livekit_secret
LIVEKIT_URL=your_livekit_url
```

### 4. **Run the System**

**Console Mode (Local Testing):**
```bash
uv run agent.py console
```

**Development Mode (LiveKit Cloud):**
```bash
uv run agent.py dev
```

**Production Mode:**
```bash
uv run agent.py start
```

## Customization

### Adding New Items
Edit `restaurant_menu.py` to add new dishes:
```python
"new_item": {"name": "New Dish Name", "price": 150}
```

### Modifying Prices
Update prices in the menu data structure.

### Adding New Cuisines
Add new cuisine sections to `RESTAURANT_MENU` in `restaurant_menu.py`.

### Changing Agent Personality
Modify the instructions in the `RestaurantOrderingAgent` class.

## Troubleshooting

### Common Issues
1. **API Quota Exceeded**: Check your OpenAI/Deepgram/Cartesia billing
2. **No Audio**: Ensure microphone permissions
3. **Poor Recognition**: Check internet connection and speak clearly
4. **Model Download**: Run `uv run agent.py download-files` first

### Testing Tips
- Speak clearly and at normal pace
- Use simple language for better recognition
- Test with different accents and languages
- Verify room numbers are captured correctly

## Future Enhancements

### Potential Features
- **Order History**: Track previous orders
- **Special Requests**: Handle custom modifications
- **Payment Integration**: Process payments
- **Dietary Restrictions**: Filter menu by dietary needs
- **Multi-language Support**: Full localization
- **Order Tracking**: Real-time delivery updates
- **Loyalty Program**: Points and rewards
- **Recommendations**: Suggest popular items

### Integration Options
- **Hotel PMS**: Connect to hotel management system
- **Kitchen Display**: Send orders to kitchen
- **Payment Gateway**: Process payments
- **SMS Notifications**: Send order confirmations
- **Mobile App**: Extend to mobile ordering

## Support

For technical support or questions about the restaurant ordering system, please refer to the LiveKit documentation or contact the development team.

---

**Note**: This system is designed for hotel room service but can be adapted for any restaurant ordering scenario. The modular design makes it easy to customize for different establishments and requirements.
