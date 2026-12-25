# Sentinel

A compact login and sign-up interface prototype. The project includes a Python entry point and web interface files.

## Project guide

- `main.py` — Python entry point
- `Example/` — example materials

## Interface preview

The interface contains separate Login and Sign Up views. The original interface markup is preserved below for reference.

---

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sentinel | Login & Sign Up</title>
    <link rel="stylesheet" href="style.css">
    </head>
<body>
    <div class="container">
        <div class="form-box" id="loginForm">
            <h1 class="title">Login</h1>
            <div class="input-box">
                <label>Login</label>
                <input type="text" placeholder="Enter your login">
            </div>
            <div class="input-box">
                <label>Password</label>
                <input type="password" placeholder="Enter your password">
            </div>
            <button class="btn">Login</button>
            <p class="text">
                Forgot password?<br>
            Don’t have an account? <a href="#" onclick="switchToSignUp()">Sign Up</a>
            </p>
        </div>

        <div class="form-box hidden" id="signUpForm">
            <h1 class="title">Sign Up</h1>
            <div class="input-box">
                <label>Login</label>
                <input type="text" placeholder="Create a login">
        </div>
        <div class="input-box">
            <label>Password</label>
            <input type="password" placeholder="Create a password">
        </div>
        <button class="btn">Sign Up</button>
        <p class="text">
            Already have an account? <a href="#" onclick="switchToLogin()">Login</a>
        </p>
    </div>
</div>

<script>
    function switchToSignUp() {
        document.getElementById('loginForm').classList.add('hidden');
        document.getElementById('signUpForm').classList.remove('hidden');
    }

    function switchToLogin() {
        document.getElementById('signUpForm').classList.add('hidden');
        document.getElementById('loginForm').classList.remove('hidden');
    }
</script>
</body>
</html>
