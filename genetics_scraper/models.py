from django.db import models

class Clownfish(models.Model):
    species_name = models.CharField(max_length=100)

    def __str__(self):
        return self.species_name

class ClownfishVariant(models.Model):
    clownfish = models.ForeignKey(Clownfish, on_delete=models.CASCADE)
    variant_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.variant_name} ({self.clownfish.species_name})"

class ClownfishProgeny(models.Model):
    name = models.CharField(max_length=100)
    parent1 = models.ForeignKey(
        ClownfishVariant,
        on_delete=models.SET_NULL,
        null=True,
        related_name='progeny_as_parent_1'
    )
    parent2 = models.ForeignKey(
        ClownfishVariant,
        on_delete=models.SET_NULL,
        null=True,
        related_name='progeny_as_parent_2'
    )
    genetic_details = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name