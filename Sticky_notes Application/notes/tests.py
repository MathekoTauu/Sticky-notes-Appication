from django.test import TestCase, Client
from django.urls import reverse
from .models import StickyNote
from django.utils import timezone

class StickyNoteModelTest(TestCase):
    def setUp(self):
        self.note = StickyNote.objects.create(title="Test Note", content="This is a test.")
        self.empty_note = StickyNote.objects.create(title="", content="")
    
    def test_sticky_note_creation(self):
        """Test that a sticky note can be created with all fields"""
        self.assertEqual(self.note.title, "Test Note")
        self.assertEqual(self.note.content, "This is a test.")
        self.assertIsNotNone(self.note.created_at)
    
    def test_sticky_note_with_empty_fields(self):
        """Test that a sticky note can be created with empty fields"""
        self.assertEqual(self.empty_note.title, "")
        self.assertEqual(self.empty_note.content, "")
    
    def test_sticky_note_str_representation(self):
        """Test the string representation of the model"""
        self.assertEqual(str(self.note), "Test Note")
        self.assertEqual(str(self.empty_note), "")
    
    def test_auto_timestamps(self):
        """Test that created_at is automatically set"""
        note = StickyNote.objects.create(title="Timestamp Test", content="Testing timestamps")
        self.assertIsNotNone(note.created_at)
        self.assertLessEqual(note.created_at, timezone.now())
    
    def test_note_ordering(self):
        """Test that notes are ordered by creation time"""
        StickyNote.objects.all().delete()  # Remove notes from setUp
        note1 = StickyNote.objects.create(title="First", content="First note")
        note2 = StickyNote.objects.create(title="Second", content="Second note")
        notes = StickyNote.objects.order_by('created_at')
        self.assertEqual(notes[0], note1)
        self.assertEqual(notes[1], note2)


class StickyNoteViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.note = StickyNote.objects.create(
            title="View Test Note", 
            content="This is a view test."
        )
        self.list_url = reverse('note_list')
        self.create_url = reverse('note_create')
        self.update_url = reverse('note_update', args=[self.note.id])
        self.delete_url = reverse('note_delete', args=[self.note.id])
    
    def test_note_list_view(self):
        """Test that the list view returns all notes"""
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'notes/note_list.html')
        self.assertContains(response, "View Test Note")
    
    def test_note_create_view_get(self):
        """Test that the create form is displayed correctly"""
        response = self.client.get(self.create_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'notes/note_form.html')
        self.assertContains(response, 'form')
    
    def test_note_create_view_post(self):
        """Test that a new note can be created via POST"""
        data = {
            'title': 'New Test Note',
            'content': 'This is a new test note.',
        }
        response = self.client.post(self.create_url, data)
        self.assertEqual(response.status_code, 302)  # Should redirect after creation
        
        # Verify the note was created
        self.assertTrue(StickyNote.objects.filter(title='New Test Note').exists())
        new_note = StickyNote.objects.get(title='New Test Note')
        self.assertEqual(new_note.content, 'This is a new test note.')
    
    def test_note_create_view_post_invalid(self):
        """Test that invalid form data is handled correctly"""
        data = {}  # Empty data
        response = self.client.post(self.create_url, data)
        self.assertEqual(response.status_code, 200)  # Should render form again
        self.assertContains(response, 'Title is required')
    
    def test_note_update_view_get(self):
        """Test that the update form is pre-filled with existing data"""
        response = self.client.get(self.update_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'notes/note_form.html')
        self.assertContains(response, 'View Test Note')
        self.assertContains(response, 'This is a view test.')
    
    def test_note_update_view_post(self):
        """Test that a note can be updated via POST"""
        data = {
            'title': 'Updated Title',
            'content': 'Updated content',
        }
        response = self.client.post(self.update_url, data)
        self.assertEqual(response.status_code, 302)  # Should redirect after update
        
        # Verify the note was updated
        updated_note = StickyNote.objects.get(id=self.note.id)
        self.assertEqual(updated_note.title, 'Updated Title')
        self.assertEqual(updated_note.content, 'Updated content')
    
    def test_note_delete_view(self):
        """Test that a note can be deleted"""
        response = self.client.post(self.delete_url)
        self.assertEqual(response.status_code, 302)  # Should redirect after deletion
        
        # Verify the note was deleted
        self.assertFalse(StickyNote.objects.filter(id=self.note.id).exists())
    
    def test_nonexistent_note_views(self):
        """Test that accessing non-existent notes returns 404"""
        nonexistent_url = reverse('note_update', args=[999])
        response = self.client.get(nonexistent_url)
        self.assertEqual(response.status_code, 404)
        
        response = self.client.post(nonexistent_url)
        self.assertEqual(response.status_code, 404)


class StickyNoteIntegrationTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.list_url = reverse('note_list')
        self.create_url = reverse('note_create')
    
    def test_full_crud_workflow(self):
        """Test the complete Create-Read-Update-Delete workflow"""
        # Create a note
        data = {'title': 'Workflow Test', 'content': 'Testing CRUD'}
        response = self.client.post(self.create_url, data)
        self.assertEqual(response.status_code, 302)
        
        # Read and verify creation
        note = StickyNote.objects.get(title='Workflow Test')
        self.assertEqual(note.content, 'Testing CRUD')
        
        # Update the note
        update_url = reverse('note_update', args=[note.id])
        update_data = {'title': 'Updated Workflow', 'content': 'Updated content'}
        response = self.client.post(update_url, update_data)
        self.assertEqual(response.status_code, 302)
        
        # Verify update
        updated_note = StickyNote.objects.get(id=note.id)
        self.assertEqual(updated_note.title, 'Updated Workflow')
        
        # Delete the note
        delete_url = reverse('note_delete', args=[note.id])
        response = self.client.post(delete_url)
        self.assertEqual(response.status_code, 302)
        
        # Verify deletion
        self.assertFalse(StickyNote.objects.filter(id=note.id).exists())


class StickyNoteEdgeCaseTest(TestCase):
    def test_long_title_and_content(self):
        """Test with very long title and content"""
        long_title = "A" * 200 
        long_content = "B" * 1000
        note = StickyNote.objects.create(title=long_title[:100], content=long_content)
        self.assertEqual(len(note.title), 100)  
        self.assertEqual(note.content, long_content)
    
    def test_special_characters(self):
        """Test with special characters in title and content"""
        special_title = "Test & Note <with> 'special' \"characters\""
        special_content = "Content with \n newlines and \t tabs"
        note = StickyNote.objects.create(title=special_title, content=special_content)
        self.assertEqual(note.title, special_title)
        self.assertEqual(note.content, special_content)
    
    def test_multiple_notes_same_title(self):
        """Test that multiple notes can have the same title"""
        note1 = StickyNote.objects.create(title="Duplicate", content="First")
        note2 = StickyNote.objects.create(title="Duplicate", content="Second")
        self.assertNotEqual(note1.id, note2.id)
        self.assertEqual(StickyNote.objects.filter(title="Duplicate").count(), 2)