metrics = ("cpu","memory","disk")

def validate_server(server):

    for metric in metrics:
        value = server.get(metric)

        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{metric} must be a number.")
        if not 0 <= value <= 100:
            raise ValueError(f"{metric} must be between 0 and 100.")
        

def build_incident_prompt(server):
    return f"""You are an AWS Cloud Infrastructure Incident Assistant.

Analyze the following server:

Server: {server["name"]}
Instance Type: {server["instance_type"]}
CPU Usage: {server["cpu"]}%
Memory Usage: {server["memory"]}%
Disk Usage: {server["disk"]}%
Health Status: {server["status"]}

Tasks:
1. Explain why this server may be experiencing an incident.
2. Provide three investigation recommendations.
3. Identify which additional metrics or logs would help.

Important:
Do not invent facts that are not supported by the metrics above.
Clearly distinguish observed metrics from hypotheses.
Do not execute infrastructure changes."""

def main():
    server = {
    "name": "EC2-Web-01",
    "instance_type": "t3.medium",
    "cpu": 90,
    "memory": 88,
    "disk": 72,
    "status": "CRITICAL"
}
    try:
        validate_server(server)
        prompt = build_incident_prompt(server)
        print(prompt)
    except ValueError as error:
        print(f"Validation error: {error}")


if __name__ == "__main__":
    main()


def build_llm_prompt(server):
    incident_prompt = build_incident_prompt(server)

    instructions = (
        "\n\nReturn only these three sections:\n"
        "1. Observed facts\n"
        "2. Possible causes (unconfirmed)\n"
        "3. Investigation steps (exactly two)\n"
        "Do not add any other sections. "
        "Do not claim an outage or root cause without evidence. "
        "Use one action per investigation step. "
        "Keep the entire response under 150 words."
    )

    return f"{incident_prompt}{instructions}"