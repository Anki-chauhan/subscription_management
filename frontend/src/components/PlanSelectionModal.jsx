import { useEffect, useState } from "react";

import { getPlans } from "../services/planService";
import { upgradeSubscription,downgradeSubscription } from "../services/subscriptionService";

function PlanSelectionModal({isOpen,onClose,currentTier,subscriptionId,onSuccess,mode,}) {
    const [plans, setPlans] = useState([]);

    useEffect(() => {
        if (isOpen) {
            loadPlans();
        }
    }, [isOpen]);

    const loadPlans = async () => {
        try {
            const data = await getPlans();

            let filteredPlans = [];

            if (mode === "upgrade") {
                filteredPlans = data.filter(
                    (plan) => plan.tier > currentTier
                );
            }

            if (mode === "downgrade") {
                filteredPlans = data.filter(
                    (plan) => plan.tier < currentTier &&
    plan.name.toLowerCase() !== "trial"
                );
            }

            setPlans(filteredPlans);
        } catch (error) {
            console.error(error);
        }
    };

    if (!isOpen) {
        return null;
    }


    const handleSelect = async (plan) => {
        try {
    
            if (mode === "upgrade") {
                await upgradeSubscription(
                    subscriptionId,
                    plan.id
                );
            }
    
            if (mode === "downgrade") {
                await downgradeSubscription(
                    subscriptionId,
                    plan.id
                );
            }
    
            alert(
                `${mode} successful.`
            );
    
            onClose();
    
            onSuccess();
    
        } catch (error) {
    
            console.error(error);
    
            alert(
                error.response?.data?.message ||
                `${mode} failed.`
            );
        }
    };
    return (
        <div
            style={{
                position: "fixed",
                inset: 0,
                background: "rgba(0,0,0,0.4)",
                display: "flex",
                justifyContent: "center",
                alignItems: "center",
            }}
        >
            <div
                style={{
                    background: "white",
                    padding: "20px",
                    borderRadius: "8px",
                    width: "500px",
                }}
            >
                <h2>
                    {mode === "upgrade"
                        ? "Upgrade Subscription"
                        : "Downgrade Subscription"}
                </h2>

                <hr />
                {plans.length === 0 && (
                    <p>
                        No plans available.
                    </p>
                )}
                {plans.map((plan) => (
                    <div
                        key={plan.id}
                        style={{
                            border: "1px solid #ddd",
                            padding: "10px",
                            marginTop: "10px",
                        }}
                    >
                        <h3>{plan.name}</h3>

                        <p>
                            Price : ${plan.price}
                        </p>

                        <p>
                            Duration : {plan.duration_days} days
                        </p>

                        <button
                            onClick={() => handleSelect(plan)}
                        >
                            {mode === "upgrade"
                                ? "Upgrade"
                                : "Downgrade"}
                        </button>
                    </div>
                ))}

                <br />

                <button onClick={onClose}>
                    Close
                </button>

            </div>
        </div>
    );
}

export default PlanSelectionModal;