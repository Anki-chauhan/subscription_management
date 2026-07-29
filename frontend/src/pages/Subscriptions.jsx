import { useEffect, useState } from "react";

import { getSubscriptions,cancelSubscription } from "../services/subscriptionService";
import PlanSelectionModal from "../components/PlanSelectionModal";

import { getRemainingTime } from "../utils/countdown";

function Subscriptions() {
    const [subscription, setSubscription] = useState(null);
    const [showUpgradeModal, setShowUpgradeModal] = useState(false);
    const [showDowngradeModal, setShowDowngradeModal] = useState(false);
    const [countdown, setCountdown] = useState(null);
    useEffect(() => {
        loadSubscription();
    }, []);
    useEffect(() => {

        if (!subscription) return;
    
        const updateCountdown = () => {
            setCountdown(
                getRemainingTime(
                    subscription.end_date
                )
            );
        };
    
        updateCountdown();
    
        const interval = setInterval(
            updateCountdown,
            1000
        );
    
        return () => clearInterval(interval);
    
    }, [subscription]);

    const loadSubscription = async () => {
        try {
            const data = await getSubscriptions();

            if (data.length > 0) {
                setSubscription(data[0]);
            }
        } catch (error) {
            console.error(error);
        }
    };

    if (!subscription) {
        return <h2>No Active Subscription</h2>;
    }

    const handleCancel = async () => {
        const confirmed = window.confirm(
            "Are you sure you want to cancel this subscription?"
        );
    
        if (!confirmed) {
            return;
        }
    
        try {
            await cancelSubscription(subscription.id);
    
            alert("Subscription cancelled successfully.");
    
            loadSubscription();
    
        } catch (error) {
    
            console.error(error);
    
            alert(
                error.response?.data?.message ||
                "Cancellation failed."
            );
        }
    };

    return (
        <div className="container">
            <h1 className="page-title">Current Subscription</h1>
            <div className="card">

            <p>
                <strong>Plan:</strong>{" "}
                {subscription.plan_snapshot.name}
            </p>

            <p>
                <strong>Status:</strong>{" "}
                {subscription.status}
            </p>
            
            {subscription.status === "TRIAL_ACTIVE" && countdown && (
            <p>
                <strong>Trial Ends In:</strong>{" "}

                {countdown.expired
                    ? "Expired"
                    : `${countdown.days}d
                    ${countdown.hours}h
                    ${countdown.minutes}m
                    ${countdown.seconds}s`
                }
            </p>
        )}

            <p>
                <strong>Start Date:</strong>{" "}
                {subscription.start_date}
            </p>

            <p>
                <strong>End Date:</strong>{" "}
                {subscription.end_date}
            </p>

            <h3>Features</h3>

            <ul>
                <li>
                    Projects:
                    {" "}
                    {subscription.plan_snapshot.max_projects}
                </li>

                <li>
                    API Limit:
                    {" "}
                    {subscription.plan_snapshot.api_limit}
                </li>

                <li>
                    Team Members:
                    {" "}
                    {subscription.plan_snapshot.team_members}
                </li>

                <li>
                    SSO:
                    {" "}
                    {subscription.plan_snapshot.has_sso
                        ? "Yes"
                        : "No"}
                </li>
            </ul>

            <button className="btn-success"
                onClick={() =>
                    setShowUpgradeModal(true)
                }
            >
                Upgrade
            </button>
            

            <button className="btn-warning"
                onClick={() =>
                    setShowDowngradeModal(true)
                }
            >
                Downgrade
            </button>

            <button className="btn-danger"
                onClick={handleCancel}>
                Cancel
            </button>

            <PlanSelectionModal
                isOpen={showUpgradeModal}
                onClose={() => setShowUpgradeModal(false)}
                currentTier={subscription.plan_snapshot.tier}
                subscriptionId={subscription.id}
                onSuccess={loadSubscription}
                mode="upgrade"
            />
            <PlanSelectionModal
                isOpen={showDowngradeModal}
                onClose={() => setShowDowngradeModal(false)}
                currentTier={subscription.plan_snapshot.tier}
                subscriptionId={subscription.id}
                onSuccess={loadSubscription}
                mode="downgrade"
            />
            </div>
        </div>
    );
}

export default Subscriptions;