from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.utils.timezone import localtime
from .models import TodoList, TodoItem, TodoItemUpdate
import json

def index(request):
    lists = TodoList.objects.all()
    # Default to the first list if none is selected
    active_list_id = request.GET.get('list_id')
    if not active_list_id and lists.exists():
        active_list_id = lists.first().id
    elif active_list_id:
        active_list_id = int(active_list_id)

    context = {
        'lists': lists,
        'active_list_id': active_list_id,
    }
    return render(request, 'todo/index.html', context)

def add_list(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        list_type = request.POST.get('list_type', TodoList.TYPE_CHECKLIST)
        if name:
            new_list = TodoList.objects.create(name=name, list_type=list_type)
            return redirect(f'/?list_id={new_list.id}')
    return redirect('/')

def add_item(request, list_id):
    if request.method == 'POST':
        text = request.POST.get('text')
        todo_list = get_object_or_404(TodoList, id=list_id)
        if text:
            # Ustawiamy order na sam koniec
            last_order = todo_list.items.last().order if todo_list.items.exists() else 0
            TodoItem.objects.create(todo_list=todo_list, text=text, order=last_order + 1)
    return redirect(f'/?list_id={list_id}')

def toggle_item(request, item_id):
    if request.method == 'POST':
        item = get_object_or_404(TodoItem, id=item_id)
        item.is_done = not item.is_done
        item.save()
        return JsonResponse({'status': 'ok', 'is_done': item.is_done})
    return JsonResponse({'status': 'error'})

def reorder_items(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        item_ids = data.get('item_ids', [])
        # Update order in the database
        for index, item_id in enumerate(item_ids):
            TodoItem.objects.filter(id=item_id).update(order=index)
        return JsonResponse({'status': 'ok'})
    return JsonResponse({'status': 'error'})

def rename_list(request, list_id):
    if request.method == 'POST':
        lst = get_object_or_404(TodoList, id=list_id)
        new_name = request.POST.get('name')
        if new_name:
            lst.name = new_name
            lst.save()
    return redirect(f'/?list_id={list_id}')

def delete_list(request, list_id):
    lst = get_object_or_404(TodoList, id=list_id)
    lst.delete()
    return redirect('/')

def edit_item(request, item_id):
    if request.method == 'POST':
        item = get_object_or_404(TodoItem, id=item_id)
        new_text = request.POST.get('text')
        if new_text:
            item.text = new_text
            item.save()
    return redirect(f'/?list_id={item.todo_list.id}')

def delete_item(request, item_id):
    item = get_object_or_404(TodoItem, id=item_id)
    list_id = item.todo_list.id
    item.delete()
    return redirect(f'/?list_id={list_id}')

def get_item_updates(request, item_id):
    item = get_object_or_404(TodoItem, id=item_id)
    updates = [
        {'id': u.id, 'text': u.text, 'created_at': localtime(u.created_at).strftime('%d.%m.%Y %H:%M')}
        for u in item.updates.all()
    ]
    return JsonResponse({'item_text': item.text, 'updates': updates})

def add_item_update(request, item_id):
    if request.method == 'POST':
        item = get_object_or_404(TodoItem, id=item_id)
        data = json.loads(request.body)
        text = data.get('text', '').strip()
        if text:
            u = TodoItemUpdate.objects.create(item=item, text=text)
            return JsonResponse({
                'status': 'ok',
                'id': u.id,
                'text': u.text,
                'created_at': localtime(u.created_at).strftime('%d.%m.%Y %H:%M'),
            })
    return JsonResponse({'status': 'error'})

def delete_item_update(request, update_id):
    if request.method == 'POST':
        u = get_object_or_404(TodoItemUpdate, id=update_id)
        u.delete()
        return JsonResponse({'status': 'ok'})
    return JsonResponse({'status': 'error'})

def move_item(request, item_id):
    if request.method == 'POST':
        item = get_object_or_404(TodoItem, id=item_id)
        data = json.loads(request.body)
        target_list = get_object_or_404(TodoList, id=data.get('list_id'))
        if target_list.list_type == TodoList.TYPE_CHECKLIST:
            last_order = target_list.items.last().order if target_list.items.exists() else 0
            item.todo_list = target_list
            item.order = last_order + 1
            item.save()
            return JsonResponse({'status': 'ok'})
    return JsonResponse({'status': 'error'})

def reorder_lists(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        list_ids = data.get('list_ids', [])
        for index, list_id in enumerate(list_ids):
            TodoList.objects.filter(id=list_id).update(order=index)
        return JsonResponse({'status': 'ok'})
    return JsonResponse({'status': 'error'})

def save_note(request, list_id):
    if request.method == 'POST':
        lst = get_object_or_404(TodoList, id=list_id)
        content_type = request.content_type or ''
        if 'application/json' in content_type:
            data = json.loads(request.body)
            lst.note_content = data.get('content', '')
        else:
            lst.note_content = request.POST.get('content', '')
        lst.save()
        return JsonResponse({'status': 'ok'})
    return JsonResponse({'status': 'error'})