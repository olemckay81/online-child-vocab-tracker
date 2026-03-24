from django.db import models

# Create your models here.
class Child(models.Model):
    childName = models.CharField(max_length=228)

    def __str__(self):
        return self.childName

class Word(models.Model):
    wordCategory = [
        (0, 'noun'),
        (1, 'pronoun'),
        (2, 'verb'),
        (3, 'adjective'),
        (4, 'adverb')
    ]
    word = models.CharField(max_length=258)
    category = models.CharField(choices=wordCategory, default='noun', max_length=258)
    child = models.ForeignKey(Child, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return "{} - {}".format(self.word, self.child)