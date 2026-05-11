from django import serializers
from .models import Project, Task
class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'status', 'owner', 'created_at']

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id', 'project', 'assignee', 'title', 'description', 'priority', 'is_completed', 'created_at']


    def validate_priority(self, value):
        if value not in ['low', 'medium', 'high']:
            raise serializers.ValidationError("Priority must be 'low', 'medium', or 'high'.")
        return value
    
    def validate_status(self, value):
        if value not in ['pending', 'in_progress', 'completed']:
            raise serializers.ValidationError("Status must be 'pending', 'in_progress', or 'completed'.")
        return value
    
    def validate(self, data):
        if 'priority' in data and data['priority'] == 'high' and 'is_completed' in data and data['is_completed']:
            raise serializers.ValidationError("High priority tasks cannot be marked as completed immediately.")
        return data
    
class ProjectDetailSerializer(serializers.ModelSerializer):
    tasks = TaskSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'status', 'owner', 'created_at', 'tasks']

class TaskDetailSerializer(serializers.ModelSerializer):
    project = ProjectSerializer(read_only=True)

    class Meta:
        model = Task
        fields = ['id', 'project', 'assignee', 'title', 'description', 'priority', 'is_completed', 'created_at']

