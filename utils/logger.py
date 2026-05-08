from datetime import datetime

class WorkflowLogger:
    @staticmethod
    def log(agent_name: str, message: str) -> str:
        """
        Formats a log message for the frontend.
        Example: [23:01:05] [Planner Agent] generating roadmap...
        """
        timestamp = datetime.now().strftime("%H:%M:%S")
        return f"[{timestamp}] [{agent_name}] {message}"

# Export a convenience function
def format_log(agent: str, msg: str) -> str:
    return WorkflowLogger.log(agent, msg)
