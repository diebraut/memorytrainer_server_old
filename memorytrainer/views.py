# memorytrainer/views.py
from django.core.serializers import serialize
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from .models import TreeNode, ExercisePackage


def index(request):
    roots = TreeNode.objects.filter(parent__isnull=True)
    roots_json = serialize('json', roots)  # Root-Knoten in JSON umwandeln
    return render(request, 'index.html', {'roots_json': roots_json})

def get_package_details(request, package_id):
    try:
        package = ExercisePackage.objects.get(id=package_id)
        data = {
            'packageName': package.packageName,
            'packageDescription': package.packageDescription,
            'createDate': package.createDate.strftime('%Y-%m-%d'),
            'changeDate': package.changeDate.strftime('%Y-%m-%d'),
        }
        return JsonResponse(data)
    except ExercisePackage.DoesNotExist:
        return JsonResponse({'error': 'Package not found'}, status=404)

def get_subcategories(request, category_id):
    category = get_object_or_404(TreeNode, id=category_id)
    subcategories = category.children.all()

    # Hauptkategorie-Daten OHNE ExercisePackages
    category_data = {
        "model": "memorytrainer.treenode",
        "pk": category.id,
        "fields": {
            "text": category.text,
            "parent": category.parent_id
        }
    }

    # Unterkategorien mit ihren eigenen ExercisePackages
    subcategories_data = [
        {
            "model": "memorytrainer.treenode",
            "pk": subcategory.id,
            "fields": {
                "text": subcategory.text,
                "parent": subcategory.parent_id
            },
            "exercise_packages": [
                {
                    "model": "memorytrainer.exercisepackage",
                    "pk": package.id,
                    "fields": {
                        "packageName": package.packageName,
                        "packageDescription": package.packageDescription,
                        "createDate": package.createDate.strftime('%Y-%m-%d'),
                        "changeDate": package.changeDate.strftime('%Y-%m-%d'),
                        "treeNode": package.treeNode_id
                    }
                }
                for package in ExercisePackage.objects.filter(treeNode=subcategory)
            ]
        }
        for subcategory in subcategories
    ]

    return JsonResponse({
        "category": category_data,
        "subcategories": subcategories_data
    })


def get_details(request, category_id, subcategory_id):
    category = get_object_or_404(TreeNode, id=category_id)
    subcategory = get_object_or_404(TreeNode, id=subcategory_id, parent=category)
    return render(request, 'details.html', {'category': category, 'subcategory': subcategory})
