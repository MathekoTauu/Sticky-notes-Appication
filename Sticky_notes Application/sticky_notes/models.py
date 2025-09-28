from django.db import models
from django.test import TestCase

class StickyNote(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()

    def __str__(self):
        return self.title

class StickyNoteModelTest(TestCase):
    def setUp(self):
        self.note = StickyNote.objects.create(
            title=" Sample Title",
            content="Sample Content"
        )

    def test_sticky_note_creation(self):
        self.assertEqual(self.note.title, "Sample Title")
        self.assertEqual(self.note.content, "Sample Content")

    def test_sticky_note_str_method(self):
        self.assertEqual(str(self.note), "Sample Title")

    def test_sticky_note_created_at(self):
        self.assertIsNotNone(self.note.created_at)

    def test_sticky_note_update(self):
        self.note.title = "Updated Title"
        self.note.content = "Updated Content"
        self.note.save()
        updated_note = StickyNote.objects.get(pk=self.note.pk)
        self.assertEqual(updated_note.title, "Updated Title")
        self.assertEqual(updated_note.content, "Updated Content")

    def test_sticky_note_delete(self):
        pk = self.note.pk
        self.note.delete()
        self.assertFalse(StickyNote.objects.filter(pk=pk).exists())