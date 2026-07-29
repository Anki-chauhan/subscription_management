import api from "../api/axios";

export const createSubscription = async (data) => {
    const response = await api.post(
        "subscriptions/create/",
        data
    );

    return response.data;
};

export const getSubscriptions = async () => {
    const response = await api.get(
        "subscriptions/"
    );

    return response.data;
};

export const getSubscription = async (id) => {
    const response = await api.get(
        `subscriptions/${id}/`
    );

    return response.data;
};

export const upgradeSubscription = async (
    id,
    planId
) => {
    const response = await api.post(
        `subscriptions/${id}/upgrade/`,
        {
            plan_id: planId,
        }
    );

    return response.data;
};

export const downgradeSubscription = async (
    id,
    planId
) => {
    const response = await api.post(
        `subscriptions/${id}/downgrade/`,
        {
            plan_id: planId,
        }
    );

    return response.data;
};

export const cancelSubscription = async (id) => {
    const response = await api.post(
        `subscriptions/${id}/cancel/`
    );

    return response.data;
};