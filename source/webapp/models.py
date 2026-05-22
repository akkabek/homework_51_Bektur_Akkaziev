from django.db import models
import random


class Cat(models.Model):
    AVATAR_HAPPY = 'happy'
    AVATAR_NEUTRAL = 'neutral'
    AVATAR_SAD = 'sad'
    AVATAR_ANGRY = 'angry'
    AVATAR_SLEEPING = 'sleeping'

    name = models.CharField(max_length=100, verbose_name="Имя")
    age = models.IntegerField(default=1, verbose_name="Возраст (лет)")
    satiety = models.IntegerField(default=40, verbose_name="Уровень сытости")
    happiness = models.IntegerField(default=40, verbose_name="Уровень счастья")
    is_sleeping = models.BooleanField(default=False, verbose_name="Спит")

    def __str__(self):
        return self.name

    def _clamp(self, value):
        return max(0, min(100, value))

    def feed(self):
        if self.is_sleeping:
            return

        overfed = self.satiety + 15 > 100
        self.satiety = self._clamp(self.satiety + 15)

        if overfed:
            self.happiness = self._clamp(self.happiness - 30)
        else:
            self.happiness = self._clamp(self.happiness + 5)

        self.save()

    def play(self):
        if self.is_sleeping:
            self.is_sleeping = False
            self.happiness = self._clamp(self.happiness - 5)
            self.save()
            return

        if random.randint(1, 3) == 1:
            self.happiness = 0
        else:
            self.happiness = self._clamp(self.happiness + 15)

        self.satiety = self._clamp(self.satiety - 10)
        self.save()

    def sleep(self):
        self.is_sleeping = True
        self.save()

    def get_avatar(self):
        if self.is_sleeping:
            return self.AVATAR_SLEEPING
        if self.happiness >= 70:
            return self.AVATAR_HAPPY
        if self.happiness >= 40:
            return self.AVATAR_NEUTRAL
        if self.happiness >= 15:
            return self.AVATAR_SAD
        return self.AVATAR_ANGRY

    class Meta:
        verbose_name = "Кот"
        verbose_name_plural = "Коты"
