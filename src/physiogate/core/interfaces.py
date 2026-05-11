from abc import ABC, abstractmethod
import numpy as np

class BaseRecording(ABC):
    """The abstract contract for any physiological recording."""
    
    @property
    @abstractmethod
    def sampling_rate(self) -> float:
        pass

    @property
    @abstractmethod
    def channel_names(self) -> list[str]:
        pass

    @abstractmethod
    def get_data_chunk(self, start_sec: float, end_sec: float) -> np.ndarray:
        """Lazy-loading: only pulls what we need into RAM."""
        pass
