import asyncio
import websockets
import json
from typing import Callable, Dict

class PriceFeed:
    def __init__(self):
        self.connections = {}
        self.callbacks = []
    
    async def connect_exchange(self, exchange: str, url: str):
        """Establish WebSocket connection"""
        # Implementation
        pass
    
    def on_price(self, callback: Callable):
        """Register price update callback"""
        self.callbacks.append(callback)
# Performance optimization
# 2024 update
