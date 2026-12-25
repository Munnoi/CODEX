import React, { useState, type ChangeEvent, type FormEvent } from "react";

const Login = () => {
  const [loginCreds, setLoginCreds] = useState({
    email: "",
    password: "",
  });

  const handleEmailChange = (e: ChangeEvent<HTMLInputElement>) => {
    setLoginCreds({
      ...loginCreds,
      email: e.target.value,
    });
  };

  const handlePasswordChange = (e: ChangeEvent<HTMLInputElement>) => {
    setLoginCreds({
      ...loginCreds,
      password: e.target.value,
    });
  };

  const onLoginSubmitHandler = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();

    try {
      const response = await fetch("http://127.0.0.1:8000/login/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(loginCreds),
      });

      if (!response.ok) {
        alert("Submission failed!");
        return;
      }

      const data = await response.json();

      // setting tokens in the browser ls.
      localStorage.setItem("access", data.access);
      localStorage.setItem("refresh", data.refresh);

      console.log("Submitted!");
    } catch (error) {
      if (error instanceof Error) {
        console.error(error.message);
      }
    }
  };

  return (
    <div>
      <form onSubmit={onLoginSubmitHandler}>
        <input
          type="text"
          placeholder="Email..."
          value={loginCreds.email}
          onChange={handleEmailChange}
          required
        />
        <input
          type="password"
          placeholder="Password..."
          value={loginCreds.password}
          onChange={handlePasswordChange}
          required
        />
        <button type="submit">Login</button>
      </form>
    </div>
  );
};

export default Login;
