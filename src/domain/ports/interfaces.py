from abc import ABC, abstractmethod
from typing import Optional, Dict, Any, Type, TypeVar
from pydantic import BaseModel
from src.domain.models.schemas import AirQualityReading, WeatherForecast

T = TypeVar("T", bound=BaseModel)

class LLMPort(ABC):
    """Abstract port defining contracts for Generative AI model providers."""

    @abstractmethod
    def generate_text(
        self,
        prompt: str,
        system_instruction: Optional[str] = None,
        temperature: float = 0.2
    ) -> str:
        """Generates an unstructured text completion with optional telemetry logging.

        Args:
            prompt: Text prompt string.
            system_instruction: Optional system instruction persona.
            temperature: Sampling temperature float.

        Returns:
            Generated text completion string.
        """
        pass

    @abstractmethod
    def generate_structured(
        self,
        prompt: str,
        response_schema: Type[T],
        system_instruction: Optional[str] = None,
        temperature: float = 0.1
    ) -> T:
        """Generates structured output constrained and validated against a Pydantic schema.

        Args:
            prompt: Text prompt string.
            response_schema: Target Pydantic model class for validation.
            system_instruction: Optional system instruction persona.
            temperature: Sampling temperature float.

        Returns:
            Instantiated and validated Pydantic model of type T.
        """
        pass

class AirQualityPort(ABC):
    """Abstract port defining contracts for air quality telemetry and weather providers."""

    @abstractmethod
    def get_current_reading(self, city: str) -> AirQualityReading:
        """Retrieves real-time or benchmark air quality reading for a metropolitan area.

        Args:
            city: Metropolitan area name.

        Returns:
            AirQualityReading entity populated with aqi, concentrations, WHO ratio, and timestamp.
        """
        pass

    @abstractmethod
    def get_station_reading(self, station_name: str, city: str = "Delhi-NCR") -> AirQualityReading:
        """Retrieves hyper-local telemetry for a specific continuous monitoring station.

        Args:
            station_name: Hyper-local continuous air monitoring station name.
            city: Parent metropolitan area name.

        Returns:
            AirQualityReading entity with station-specific microclimate data.
        """
        pass

    @abstractmethod
    def get_nocturnal_forecast(self, city: str, station_name: Optional[str] = None) -> WeatherForecast:
        """Retrieves overnight temperature, wind speed, and nocturnal radiation inversion risk.

        Args:
            city: Metropolitan area name.
            station_name: Optional monitoring station name.

        Returns:
            WeatherForecast entity with night minimum temperature, wind speed, mixing height, and inversion severity.
        """
        pass
