import {
    BrowserRouter,
    Routes,
    Route,
} from "react-router-dom";

import Dashboard from "../pages/Dashboard";
import Plans from "../pages/Plans";
import Subscriptions from "../pages/Subscriptions";
import Navbar from "../components/Navbar";

function AppRouter() {
    return (
        <BrowserRouter>
            <Navbar />

            <Routes>

                <Route
                    path="/"
                    element={<Dashboard />}
                />

                <Route
                    path="/plans"
                    element={<Plans />}
                />

                <Route
                    path="/subscriptions"
                    element={<Subscriptions />}
                />

            </Routes>

        </BrowserRouter>
    );
}

export default AppRouter;