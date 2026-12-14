function openEdit(id, title, author, category, isbn, quantity) {
  document.getElementById('edit-form').action = `/books/${id}/edit`;
  document.getElementById('edit-title').value = title;
  document.getElementById('edit-author').value = author;
  document.getElementById('edit-category').value = category;
  document.getElementById('edit-isbn').value = isbn || '';
  document.getElementById('edit-quantity').value = quantity;
  document.getElementById('edit-modal').classList.remove('hidden');
}
function closeEdit() { document.getElementById('edit-modal').classList.add('hidden'); }
