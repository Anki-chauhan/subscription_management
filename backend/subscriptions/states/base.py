from abc import ABC, abstractmethod


class SubscriptionState(ABC):
    """
    Base class for all subscription states.
    """

    @abstractmethod
    def upgrade(self, subscription, new_plan):
        pass

    @abstractmethod
    def downgrade(self, subscription, new_plan):
        pass

    @abstractmethod
    def cancel(self, subscription):
        pass