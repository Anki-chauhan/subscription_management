import { useEffect, useState } from "react";

import { getPlans } from "../services/planService";
import { createSubscription } from "../services/subscriptionService";

import { CUSTOMER_ID } from "../constants/customer";
import PlanCard from "../components/PlanCard";

function Plans() {
    const [plans, setPlans] = useState([]);

    useEffect(() => {
        loadPlans();
    }, []);

    const loadPlans = async () => {
        try {
            const data = await getPlans();
            setPlans(data);
        } catch (error) {
            console.error(error);
        }
    };

    const handleSelect = async (plan) => {
    try {
        const response = await createSubscription({
            customer_id: CUSTOMER_ID,
            plan_id: plan.id,
        });

        console.log(response);

        alert("Subscription created successfully.");

    } catch (error) {

        console.error(error);

        alert(
            error.response?.data?.message ||
            "Failed to create subscription."
        );
    }
};

    return (
        <div className="container">
            <h1 className="page-title">Available Plans</h1>

            {plans.map((plan) => (
                <PlanCard
                    key={plan.id}
                    plan={plan}
                    onSelect={handleSelect}
                />
            ))}
        </div>
    );
}

export default Plans;