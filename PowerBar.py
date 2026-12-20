import pygame

class PowerBar:
    """Classe che rappresenta una barra di potenza.

    Attributi:
        max_power (int): La potenza massima della barra.
        current_power (int): La potenza corrente della barra.
    
    Metodi:
        increase_power(amount): Aumenta la potenza corrente di una quantità specificata.
        decrease_power(amount): Diminuisce la potenza corrente di una quantità specificata.
        is_full(): Restituisce True se la barra è piena, altrimenti False.
        is_empty(): Restituisce True se la barra è vuota, altrimenti False.
        disegna(screen, x, y, width, height): Disegna la barra di potenza sullo schermo.
    """
    def __init__(self, max_power):
        self.max_power = max_power
        self.current_power = 0
        self.height = 40  # Altezza predefinita della barra di potenza
        self.width = 200  # Larghezza predefinita della barra di potenza
        self.bar_color = (0, 255, 0)
        self.bg_color = (255, 0, 0)
        self.border_color = (0, 0, 0)
        self.currentpowercolor = (0, 255, 0)

    def increase_power(self, amount):
        """Aumenta la potenza corrente di una quantità specificata.

        Args:
            amount (int): Quantità di potenza da aggiungere.
        """
        self.current_power = min(self.current_power + amount, self.max_power)
        

    def decrease_power(self, amount):
        """Diminuisce la potenza corrente di una quantità specificata.

        Args:
            amount (int): Quantità di potenza da diminuire.
        """
        self.current_power = max(self.current_power - amount, 0)
        if self.current_power == 0:
            self.bar_color = self.bg_color
      
        

    def is_full(self):
        """Restituisce True se la barra è piena, altrimenti False."""
        return self.current_power == self.max_power

    def is_empty(self):
        """Restituisce True se la barra è vuota, altrimenti False."""
        return self.current_power == 0

    def disegna(self, screen, x, y, width=None, height=None):
        """Disegna la barra di potenza sullo schermo.

        Args:
            screen (pygame.Surface): La superficie su cui disegnare la barra.
            x (int): Coordinata x della barra.
            y (int): Coordinata y della barra.
            width (int, opzionale): Larghezza della barra. Se None, usa la larghezza predefinita.
            height (int, opzionale): Altezza della barra. Se None, usa l'altezza predefinita.
        """
        if width is None:
            width = self.width
        if height is None:
            height = self.height
        powerwidth = int(width * (self.current_power / self.max_power))
        # print(f"Current power: {self.current_power}, Power width: {powerwidth}")
        pygame.draw.rect(screen, self.bg_color, (x, y, width, height))
        pygame.draw.rect(screen, self.bar_color, (x, y, powerwidth, height))
        pygame.draw.rect(screen, self.border_color, (x, y, width, height), 2)