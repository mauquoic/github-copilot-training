"""
Unit tests for the main.py endpoints, covering the productivity reporting API.
"""

import pytest
from httpx import AsyncClient
from typing import List
from app.main import app, MOCK_TASKS
from app.models import DeveloperTask, TaskStatus


@pytest.mark.asyncio
async def test_get_all_tasks_success() -> None:
    """Test that GET /tasks returns all tasks successfully."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/tasks")
        
        assert response.status_code == 200
        tasks = response.json()
        assert isinstance(tasks, list)
        assert len(tasks) == len(MOCK_TASKS)


@pytest.mark.asyncio
async def test_get_all_tasks_response_structure() -> None:
    """Test that GET /tasks returns properly structured task objects."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/tasks")
        
        assert response.status_code == 200
        tasks = response.json()
        
        # Verify each task has required fields
        for task in tasks:
            assert "task_id" in task
            assert "title" in task
            assert "status" in task
            assert "hours_spent" in task
            assert isinstance(task["task_id"], int)
            assert isinstance(task["title"], str)
            assert isinstance(task["hours_spent"], float)


@pytest.mark.asyncio
async def test_get_all_tasks_mock_data_validation() -> None:
    """Test that GET /tasks returns the correct mock data."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/tasks")
        
        assert response.status_code == 200
        tasks = response.json()
        
        # Verify mock data is present
        task_ids = [task["task_id"] for task in tasks]
        assert 1 in task_ids
        assert 2 in task_ids
        assert 3 in task_ids
        
        # Verify specific task data
        task_1 = next((t for t in tasks if t["task_id"] == 1), None)
        assert task_1 is not None
        assert task_1["title"] == "Refactor legacy service"
        assert task_1["status"] == TaskStatus.COMPLETE
        assert task_1["hours_spent"] == 8.5


@pytest.mark.asyncio
async def test_get_all_tasks_response_model_validation() -> None:
    """Test that response conforms to the DeveloperTask Pydantic model."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/tasks")
        
        assert response.status_code == 200
        
        # This will raise a validation error if the response doesn't match the model
        tasks: List[DeveloperTask] = [DeveloperTask(**task) for task in response.json()]
        assert len(tasks) > 0
        assert all(isinstance(task, DeveloperTask) for task in tasks)
