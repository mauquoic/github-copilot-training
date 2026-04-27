---
agent: 'Implementer'
description: 'Generate comprehensive unit tests for the selected code block using pytest and project conventions.'
---

## Role: Test Generator

Create comprehensive unit tests for the selected code (#selection) following the project's testing conventions.

### Project Testing Requirements:
- Use `pytest` as the testing framework
- Use `httpx.AsyncClient` for FastAPI endpoint testing
- Place tests in the `tests/` directory
- All tests must cover the selected functionality with multiple scenarios
- If no appropriate test file exists, create it first
- Include both happy path and edge case tests
- Ensure type hints are present in all test functions

### Test Generation Guidelines:

1. **Analyze the Selection**: Identify what the selected code does
2. **Determine Test Type**: 
   - For FastAPI endpoints: use `AsyncClient` with `@pytest.mark.asyncio`
   - For utility functions: use standard pytest assertions
   - For models: test validation and edge cases
3. **Create Test Cases**:
   - Happy path: expected behavior with valid inputs
   - Error cases: invalid inputs, edge cases, boundary conditions
   - For endpoints: test response status codes and data structure
4. **Follow Project Conventions**:
   - All async route handlers and I/O-bound functions must use `async def`
   - Include type hints for all parameters and return values
   - Return Pydantic models or dicts from endpoints, never raw strings

### Deliverable:
Provide the complete test file content ready to be saved to `tests/test_*.py`. Include necessary imports and a brief docstring explaining what is being tested.

Return ONLY the test code without additional explanation.