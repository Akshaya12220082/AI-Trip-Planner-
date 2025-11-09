import os
from utils.place_info_search import GooglePlaceSearchTool, TavilyPlaceSearchTool
from typing import List
from langchain.tools import tool
from dotenv import load_dotenv

class PlaceSearchTool:
    def __init__(self):
        load_dotenv()
        self.google_api_key = os.environ.get("GPLACES_API_KEY")
        
        # Initialize Google Places search only if API key is available
        # It will handle validation internally and gracefully fail if invalid
        try:
            self.google_places_search = GooglePlaceSearchTool(self.google_api_key) if self.google_api_key else None
        except Exception as e:
            print(f"Warning: Could not initialize Google Places API: {e}")
            self.google_places_search = None
        
        self.tavily_search = TavilyPlaceSearchTool()
        self.place_search_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:
        """Setup all tools for the place search tool"""
        @tool
        def search_attractions(place:str) -> str:
            """Search attractions of a place"""
            # Try Google Places API first if available
            if self.google_places_search and self.google_places_search.places_tool:
                try:
                    attraction_result = self.google_places_search.google_search_attractions(place)
                    if attraction_result:
                        return f"Following are the attractions of {place} as suggested by google: {attraction_result}"
                except Exception as e:
                    pass  # Fall through to Tavily search
            
            # Fallback to Tavily search
            tavily_result = self.tavily_search.tavily_search_attractions(place)
            return f"Following are the attractions of {place}: {tavily_result}"
        
        @tool
        def search_restaurants(place:str) -> str:
            """Search restaurants of a place"""
            # Try Google Places API first if available
            if self.google_places_search and self.google_places_search.places_tool:
                try:
                    restaurants_result = self.google_places_search.google_search_restaurants(place)
                    if restaurants_result:
                        return f"Following are the restaurants of {place} as suggested by google: {restaurants_result}"
                except Exception as e:
                    pass  # Fall through to Tavily search
            
            # Fallback to Tavily search
            tavily_result = self.tavily_search.tavily_search_restaurants(place)
            return f"Following are the restaurants of {place}: {tavily_result}"
        
        @tool
        def search_activities(place:str) -> str:
            """Search activities of a place"""
            # Try Google Places API first if available
            if self.google_places_search and self.google_places_search.places_tool:
                try:
                    activity_result = self.google_places_search.google_search_activity(place)
                    if activity_result:
                        return f"Following are the activities in and around {place} as suggested by google: {activity_result}"
                except Exception as e:
                    pass  # Fall through to Tavily search
            
            # Fallback to Tavily search
            tavily_result = self.tavily_search.tavily_search_activity(place)
            return f"Following are the activities of {place}: {tavily_result}"
        
        @tool
        def search_transportation(place:str) -> str:
            """Search transportation of a place"""
            # Try Google Places API first if available
            if self.google_places_search and self.google_places_search.places_tool:
                try:
                    transportation_result = self.google_places_search.google_search_transportation(place)
                    if transportation_result:
                        return f"Following are the modes of transportation available in {place} as suggested by google: {transportation_result}"
                except Exception as e:
                    pass  # Fall through to Tavily search
            
            # Fallback to Tavily search
            tavily_result = self.tavily_search.tavily_search_transportation(place)
            return f"Following are the modes of transportation available in {place}: {tavily_result}"
        
        return [search_attractions, search_restaurants, search_activities, search_transportation]