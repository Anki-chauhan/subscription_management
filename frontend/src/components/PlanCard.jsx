function PlanCard({ plan, onSelect }) {
    return (
        <div className="card" >
            <h2>{plan.name}</h2>

            <p>
                <strong>Price:</strong> ${plan.price}
            </p>

            <p>
                <strong>Duration:</strong> {plan.duration_days} days
            </p>

            <hr />

            <h4>Features</h4>

            <ul>
                <li>Projects: {plan.max_projects}</li>
                <li>API Limit: {plan.api_limit}</li>
                <li>Team Members: {plan.team_members}</li>
                <li>
                    SSO: {plan.has_sso ? "Yes" : "No"}
                </li>
            </ul>

            <button className="btn-primary"
            onClick={() => onSelect(plan)}>
                Select
            </button>
        </div>
    );
}

export default PlanCard;