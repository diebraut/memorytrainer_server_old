from django.db import models
from django.utils import timezone

class TreeNode(models.Model):
    text = models.CharField(max_length=255)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children')

    def __str__(self):
        return self.text

class ExercisePackage(models.Model):
    packageName = models.CharField(max_length=255)
    packageDescription = models.TextField()
    createDate = models.DateField(default=timezone.now)
    changeDate = models.DateField(default=timezone.now)
    treeNode = models.ForeignKey(TreeNode, on_delete=models.CASCADE, related_name='exercise_packages')

    def __str__(self):
        return self.packageName

class KnowledgeTree:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(KnowledgeTree, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        self.roots = []
        self._initialize_tree()

    def _initialize_tree(self):
        # Überprüfen, ob die Baumstruktur bereits in der Datenbank existiert
        if TreeNode.objects.exists():
            self.roots = TreeNode.objects.filter(parent__isnull=True)
        else:
            # Initialisiere die Baumstruktur
            root1 = TreeNode.objects.create(text="1. Naturwissenschaften")
            root2 = TreeNode.objects.create(text="2. Geisteswissenschaften")
            root3 = TreeNode.objects.create(text="3. Sozialwissenschaften")
            root4 = TreeNode.objects.create(text="4. Technologie und Ingenieurwesen")
            root5 = TreeNode.objects.create(text="5. Lebenswissenschaften")
            root6 = TreeNode.objects.create(text="6. Bildung und Allgemeinwissen")

            # Unterknoten für root1
            unterkat_1_1 = TreeNode.objects.create(text="Unterkat. 1.1", parent=root1)
            unterkat_1_2 = TreeNode.objects.create(text="Unterkat. 1.2", parent=root1)

            unterkat_1_1_1 = TreeNode.objects.create(text="Unterkat. 1.1.1", parent=unterkat_1_1)
            TreeNode.objects.create(text="Unterkat. 1.1.2", parent=unterkat_1_1)
            unterkat_1_1_3 = TreeNode.objects.create(text="Unterkat. 1.1.3", parent=unterkat_1_1)

            TreeNode.objects.create(text="Unterkat. 1.2.1", parent=unterkat_1_2)
            unterkat_1_2_2 = TreeNode.objects.create(text="Unterkat. 1.2.2", parent=unterkat_1_2)

            # Unterknoten für root2
            unterkat_2_1 = TreeNode.objects.create(text="Unterkat. 2.1", parent=root2)
            unterkat_2_1_1 = TreeNode.objects.create(text="Unterkat. 2.1.1", parent=unterkat_2_1)

            self.roots = [root1, root2, root3, root4, root5, root6]

            # Initialisiere die ExercisePackages
            self._initialize_exercise_packages()

    def _initialize_exercise_packages(self):
        # ExercisePackages für Unterkat. 1.1
        unterkat_1_1 = TreeNode.objects.get(text="Unterkat. 1.1")
        ExercisePackage.objects.create(
            packageName="packName_1",
            packageDescription="Inhalts Beschreibung etwas länger",
            createDate="2017-11-11",
            changeDate="2025-01-01",
            treeNode=unterkat_1_1
        )
        ExercisePackage.objects.create(
            packageName="packName_2",
            packageDescription="Inhalts Beschreibung etwas länger",
            createDate="2019-11-11",
            changeDate="2025-01-01",
            treeNode=unterkat_1_1
        )

        # ExercisePackages für Unterkat. 1.1.1
        unterkat_1_1_1 = TreeNode.objects.get(text="Unterkat. 1.1.1")
        ExercisePackage.objects.create(
            packageName="packName_1",
            packageDescription="Inhalts Beschreibung etwas länger",
            createDate="2017-11-11",
            changeDate="2025-01-01",
            treeNode=unterkat_1_1_1
        )
        ExercisePackage.objects.create(
            packageName="packName_2",
            packageDescription="Inhalts Beschreibung etwas länger",
            createDate="2019-11-11",
            changeDate="2025-01-01",
            treeNode=unterkat_1_1_1
        )
        ExercisePackage.objects.create(
            packageName="packName_3",
            packageDescription="Inhalts Beschreibung etwas länger",
            createDate="2019-11-11",
            changeDate="2025-01-01",
            treeNode=unterkat_1_1_1
        )

        # ExercisePackages für Unterkat. 1.1.3
        unterkat_1_1_3 = TreeNode.objects.get(text="Unterkat. 1.1.3")
        ExercisePackage.objects.create(
            packageName="packName_1",
            packageDescription="Inhalts Beschreibung etwas länger",
            createDate="2017-11-11",
            changeDate="2025-01-01",
            treeNode=unterkat_1_1_3
        )
        ExercisePackage.objects.create(
            packageName="packName_2",
            packageDescription="Inhalts Beschreibung etwas länger",
            createDate="2019-11-11",
            changeDate="2025-01-01",
            treeNode=unterkat_1_1_3
        )

        # ExercisePackages für Unterkat. 1.2.2
        unterkat_1_2_2 = TreeNode.objects.get(text="Unterkat. 1.2.2")
        ExercisePackage.objects.create(
            packageName="packName_1",
            packageDescription="Inhalts Beschreibung etwas länger",
            createDate="2017-11-11",
            changeDate="2025-01-01",
            treeNode=unterkat_1_2_2
        )
        ExercisePackage.objects.create(
            packageName="packName_2",
            packageDescription="Inhalts Beschreibung etwas länger",
            createDate="2019-11-11",
            changeDate="2025-01-01",
            treeNode=unterkat_1_2_2
        )
        ExercisePackage.objects.create(
            packageName="packName_3",
            packageDescription="Inhalts Beschreibung etwas länger",
            createDate="2017-11-11",
            changeDate="2025-01-01",
            treeNode=unterkat_1_2_2
        )
        ExercisePackage.objects.create(
            packageName="packName_4",
            packageDescription="Inhalts Beschreibung etwas länger",
            createDate="2019-11-11",
            changeDate="2025-01-01",
            treeNode=unterkat_1_2_2
        )

        # ExercisePackages für Unterkat. 2.1.1
        unterkat_2_1_1 = TreeNode.objects.get(text="Unterkat. 2.1.1")
        ExercisePackage.objects.create(
            packageName="packName_1",
            packageDescription="Inhalts Beschreibung etwas länger",
            createDate="2017-11-11",
            changeDate="2025-01-01",
            treeNode=unterkat_2_1_1
        )
        ExercisePackage.objects.create(
            packageName="packName_2",
            packageDescription="Inhalts Beschreibung etwas länger",
            createDate="2019-11-11",
            changeDate="2025-01-01",
            treeNode=unterkat_2_1_1
        )
        ExercisePackage.objects.create(
            packageName="packName_3",
            packageDescription="Inhalts Beschreibung etwas länger",
            createDate="2017-11-11",
            changeDate="2025-01-01",
            treeNode=unterkat_2_1_1
        )

    def save_knowledge(self):
        # Die Baumstruktur wird bereits in der Datenbank gespeichert, da Django-Modelle verwendet werden.
        pass

    def print_tree(self, node=None, level=0):
        if node is None:
            for root in self.roots:
                self.print_tree(root, level)
        else:
            print("  " * level + node.text)
            for child in node.children.all():
                self.print_tree(child, level + 1)
            for exercise_package in node.exercise_packages.all():
                print("  " * (level + 1) + f"ExercisePackage: {exercise_package.packageName}")

# Beispielhafte Verwendung
# knowledge_tree = KnowledgeTree()
# knowledge_tree.print_tree()


