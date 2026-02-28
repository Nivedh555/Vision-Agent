import inspect
from vision_agents.core.agents import Agent

# Get Agent __init__ signature
sig = inspect.signature(Agent.__init__)
print("Agent.__init__ parameters:")
for param_name, param in sig.parameters.items():
    if param_name != 'self':
        annotation = param.annotation if param.annotation != inspect.Parameter.empty else 'any'
        print(f"  - {param_name}: {annotation}")

# See what methods are available
print("\nAgent public methods:")
for method_name in sorted([m for m in dir(Agent) if not m.startswith('_') and callable(getattr(Agent, m))]):
    try:
        method = getattr(Agent, method_name)
        sig = inspect.signature(method)
        print(f"  - {method_name}{sig}")
    except:
        print(f"  - {method_name}")
