import { useEffect, useState } from "react";
import { Navigate, Outlet } from "react-router-dom";

const verifyToken = async () => {
    const accessToken = localStorage.getItem("access");

    if (!accessToken) {
        return false;
    }

    try {
        const response = await fetch("http://127.0.0.1:8000/verify-token/", {
            method: "GET",
            headers: {
                Authorization: `Bearer ${accessToken}`,
            },
        });

        return response.ok
    } catch (err) {
        console.error(err);
        return false; 
    }
}

const ProtectedRoute = () => {
    const [isAuthenticated, setIsAuthenticated] = useState<boolean | null>(null);

    useEffect(() => {
        const checkAuth = async () => {
            const valid = await verifyToken();
            setIsAuthenticated(valid);
        }
        checkAuth();
    }, []);

    if (isAuthenticated === null) {
        return <p>Checking authentication...</p>
    }

    return isAuthenticated ? <Outlet /> : <Navigate to='/login' replace />;
};

export default ProtectedRoute;