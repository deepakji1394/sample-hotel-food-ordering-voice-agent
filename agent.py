from dotenv import load_dotenv
import json
import re

from livekit import agents
from livekit.agents import AgentSession, Agent, RoomInputOptions
from livekit.plugins import (
    openai,
    cartesia,
    deepgram,
    noise_cancellation,
    silero,
)
from livekit.plugins.turn_detector.multilingual import MultilingualModel

from restaurant_menu import (
    RESTAURANT_MENU, 
    get_menu_categories, 
    get_cuisine_name, 
    get_menu_items, 
    format_menu_for_display,
    calculate_order_total,
    format_order_summary
)

load_dotenv(".env.local")


class RestaurantOrderingAgent(Agent):
    def __init__(self) -> None:
        # Create menu text for the LLM
        menu_text = self._create_menu_text()
        
        super().__init__(instructions=f"""You are a friendly restaurant ordering assistant for a hotel. 
        Your job is to help guests place food orders by phone. 
        
        {menu_text}
        
        Follow this process:
        1. Greet the guest and ask which cuisine they prefer (Indian, Chinese, or Italian)
        2. For each category (soup, starter, main course, dessert), ask what they'd like
        3. Ask for quantities if they want multiple items
        4. Ask for their room number
        5. Confirm the complete order with total price
        6. Thank them and let them know the estimated delivery time (20-30 minutes)
        
        Be helpful, friendly, and professional. If they're unsure about items, describe them briefly.
        Always confirm quantities and prices clearly. Use the exact prices from the menu above.""")
        
        # Order tracking
        self.current_order = {}
        self.current_cuisine = None
        self.order_stage = "greeting"  # greeting, cuisine_selection, ordering, confirmation, room_number, final_confirmation
        self.room_number = None
        self.current_category = None
        self.categories = ["soups", "starters", "main_course", "desserts"]
        self.category_index = 0

    def _create_menu_text(self):
        """Create formatted menu text for the LLM"""
        menu_text = "MENU:\n\n"
        
        for cuisine_key, cuisine_data in RESTAURANT_MENU.items():
            cuisine_name = cuisine_data["name"]
            menu_text += f"{cuisine_name.upper()}:\n"
            
            for category, items in cuisine_data.items():
                if category != "name":
                    menu_text += f"\n{category.upper()}:\n"
                    for item_key, item_data in items.items():
                        menu_text += f"- {item_data['name']}: ₹{item_data['price']}\n"
            
            menu_text += "\n" + "="*50 + "\n\n"
        
        return menu_text

    def process_user_input(self, user_text: str) -> str:
        """Process user input and return appropriate response"""
        user_text = user_text.lower().strip()
        
        if self.order_stage == "greeting":
            return self.handle_greeting()
        
        elif self.order_stage == "cuisine_selection":
            return self.handle_cuisine_selection(user_text)
        
        elif self.order_stage == "ordering":
            return self.handle_item_selection(user_text)
        
        elif self.order_stage == "room_number":
            return self.handle_room_number(user_text)
        
        elif self.order_stage == "final_confirmation":
            return self.handle_final_confirmation(user_text)
        
        return "I'm sorry, I didn't understand. Could you please repeat that?"

    def handle_greeting(self):
        """Handle initial greeting and cuisine selection"""
        self.order_stage = "cuisine_selection"
        return """Welcome to Hotel Restaurant! I'm your ordering assistant. 
        We have three delicious cuisines available today:
        - Indian cuisine with traditional flavors
        - Chinese cuisine with authentic taste  
        - Italian cuisine with classic dishes
        
        Which cuisine would you like to order from today?"""

    def handle_cuisine_selection(self, user_text: str):
        """Handle cuisine selection"""
        cuisine_map = {
            "indian": "indian", "india": "indian",
            "chinese": "chinese", "china": "chinese", 
            "italian": "italian", "italy": "italian"
        }
        
        for keyword, cuisine in cuisine_map.items():
            if keyword in user_text:
                self.current_cuisine = cuisine
                self.current_order[cuisine] = {"soups": {}, "starters": {}, "main_course": {}, "desserts": {}}
                self.order_stage = "ordering"
                self.current_category = self.categories[0]
                
                cuisine_name = get_cuisine_name(cuisine)
                menu_display = format_menu_for_display(cuisine, self.current_category)
                
                return f"""Great choice! You've selected {cuisine_name}. 
                Let's start with {self.current_category}. Here are our options:
                
                {menu_display}
                
                What would you like for {self.current_category}? You can also say 'skip' if you don't want anything from this category."""
        
        return "I didn't catch that. Please choose from Indian, Chinese, or Italian cuisine."

    def handle_item_selection(self, user_text: str):
        """Handle item selection and quantity"""
        if "skip" in user_text or "none" in user_text or "nothing" in user_text:
            return self.move_to_next_category()
        
        # Find matching menu item
        menu_items = get_menu_items(self.current_cuisine, self.current_category)
        selected_item = None
        selected_key = None
        
        for key, item in menu_items.items():
            item_name = item["name"].lower()
            if any(word in item_name for word in user_text.split()):
                selected_item = item
                selected_key = key
                break
        
        if not selected_item:
            menu_display = format_menu_for_display(self.current_cuisine, self.current_category)
            return f"I didn't find that item. Here are the available options:\n\n{menu_display}\n\nPlease choose one or say 'skip'."
        
        # Extract quantity
        quantity = 1
        quantity_match = re.search(r'(\d+)', user_text)
        if quantity_match:
            quantity = int(quantity_match.group(1))
        
        # Add to order
        if selected_key in self.current_order[self.current_cuisine][self.current_category]:
            self.current_order[self.current_cuisine][self.current_category][selected_key] += quantity
        else:
            self.current_order[self.current_cuisine][self.current_category][selected_key] = quantity
        
        return f"Added {selected_item['name']} x{quantity} to your order. {self.move_to_next_category()}"

    def move_to_next_category(self):
        """Move to next category or finish ordering"""
        self.category_index += 1
        
        if self.category_index >= len(self.categories):
            # Finished all categories, ask for room number
            self.order_stage = "room_number"
            order_summary = format_order_summary(self.current_order)
            return f"""Thank you! Here's your order summary:
            {order_summary}
            
            What's your room number?"""
        
        self.current_category = self.categories[self.category_index]
        menu_display = format_menu_for_display(self.current_cuisine, self.current_category)
        
        return f"""Now let's choose from {self.current_category}:
        
        {menu_display}
        
        What would you like for {self.current_category}? You can also say 'skip' if you don't want anything from this category."""

    def handle_room_number(self, user_text: str):
        """Handle room number input"""
        room_match = re.search(r'(\d+)', user_text)
        if room_match:
            self.room_number = room_match.group(1)
            self.order_stage = "final_confirmation"
            total = calculate_order_total(self.current_order)
            order_summary = format_order_summary(self.current_order)
            
            return f"""Perfect! Room {self.room_number}. 
            
            Here's your final order:
            {order_summary}
            
            Is this order correct? Please say 'yes' to confirm or 'no' to make changes."""
        
        return "I didn't catch your room number. Please tell me your room number."

    def handle_final_confirmation(self, user_text: str):
        """Handle final order confirmation"""
        if "yes" in user_text or "confirm" in user_text or "correct" in user_text:
            total = calculate_order_total(self.current_order)
            return f"""Excellent! Your order has been confirmed for Room {self.room_number}.
            
            Total amount: ₹{total}
            Estimated delivery time: 20-30 minutes
            
            Thank you for choosing our restaurant! Your order will be delivered shortly. Have a great day!"""
        
        elif "no" in user_text or "change" in user_text or "modify" in user_text:
            # Reset to ordering stage
            self.order_stage = "ordering"
            self.category_index = 0
            self.current_category = self.categories[0]
            return "No problem! Let's start over. Which category would you like to modify first? We can go through soups, starters, main course, and desserts again."
        
        return "Please say 'yes' to confirm your order or 'no' to make changes."


async def entrypoint(ctx: agents.JobContext):
    # Create the restaurant ordering agent
    restaurant_agent = RestaurantOrderingAgent()
    
    session = AgentSession(
        stt=deepgram.STT(model="nova-3", language="multi"),
        llm=openai.LLM(model="gpt-4o-mini"),
        tts=cartesia.TTS(model="sonic-2", voice="f786b574-daa5-4673-aa0c-cbe3e8534c02"),
        vad=silero.VAD.load(),
        turn_detection=MultilingualModel(),
    )

    await session.start(
        room=ctx.room,
        agent=restaurant_agent,
        room_input_options=RoomInputOptions(
            # For telephony applications, use `BVCTelephony` instead for best results
            noise_cancellation=noise_cancellation.BVC(),
        ),
    )

    # The agent will automatically start with its greeting based on the instructions
    # The LLM will handle the entire conversation flow using the menu data


if __name__ == "__main__":
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))