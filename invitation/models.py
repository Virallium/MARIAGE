from django.db import models
import uuid

class Invites(models.Model):
    idInvites = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=100)
    postnom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)

    catg_choices = (
        ("invité", "Invité"),
        ("famille", "Famille"),
        ("ami", "Ami"),
        ("connaissance", "Connaissance"),
        ("assistant", "Assistant"),
        (
            "eglise",
            (
                ("Choral Etandart", "Chorale"),
                ("Temple", "Temple"),
            ),
        ),
        ("special", "Spécial"),
    )
    categorie = models.CharField(max_length=100, choices=catg_choices)

    class Meta:
        ordering = ["categorie", "nom"]

    def __str__(self):
        return f"{self.nom} {self.prenom} - {self.get_categorie_display()}"


class Table(models.Model):
    idTable = models.AutoField(primary_key=True)
    capacite = models.PositiveIntegerField()
    description = models.CharField(max_length=50)

    class Meta:
        ordering = ["capacite"]

    def __str__(self):
        return f"{self.description} ({self.capacite} places)"


class Invitation(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    type_invitation_choices = (
        ("Couple", "Couple"),
        ("Singleton", "Singleton"),
    )
    type_invitation = models.CharField(max_length=25, choices=type_invitation_choices)
    idInvites = models.ForeignKey(
        Invites,
        verbose_name="Invité",
        on_delete=models.CASCADE,
        related_name="invitations",
    )
    idTable = models.ForeignKey(
        Table,
        verbose_name="Table",
        on_delete=models.CASCADE,
        related_name="invitations",
    )

    class Meta:
        ordering = ["type_invitation"]

    def __str__(self):
        return f"{self.idInvites.nom} - {self.type_invitation}"