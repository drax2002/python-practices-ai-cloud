from prompt_builder import validate_server, build_incident_prompt

def mock_llm_response(prompt, server):
    if not prompt or not isinstance(prompt, str):
        raise ValueError('A valid prompt is required.')
    
    issues = []
    recommendations = []

    if server["cpu"] >= 90:
        issues.append("High CPU utilization.")
        recommendations.append("Review CPU utilization in CloudWatch.")
    if server["memory"] >= 90: 
        issues.append("High memory utilization.")
        recommendations.append("Review memory utilization in CloudWatch.")
    if server ["disk"] >= 90:
        issues.append("High memory utilization.")
        recommendations.append("Review memory utilization in CloudWatch.")
    if not issues:
        issues.append("No critical metric detected.")
        recommendations.append("Continue monitoring server metrics.")

    analysis = " ".join(issues)

    return {
        "status": "success",
        "model": "mock-llm",
        "analysis": analysis,
        "recommendations": recommendations,
        "additional metrics": [
             "Check CloudWatch CPU utilization.",
            "Review memory and disk utilization.",
            "Inspect application and system logs."
        ],
        "fallback": True
        
    }

    



def main():
    server = {
        "name": "EC2-Web-01",
        "instance_type": "t3.medium",
        "cpu": 90,
        "memory": 90,
        "disk": 90,
        "status": "CRITICAL"
    }

    try:
        validate_server(server)
        prompt = build_incident_prompt(server)
        response = mock_llm_response(prompt, server)

        print("=== Mock AI Incident Analysis ===")
        print(f"Status: {response['status']}")
        print(f"Model: {response['model']}")
        print(f"Analysis: {response['analysis']}")

        print("\nRecommendations:")

        for index, recommendation in enumerate(
            response["recommendations"], start=1
        ):
            print(f"{index}. {recommendation}")

    except ValueError as error:
        print(f"Request error: {error}")


if __name__ == "__main__":
    main()