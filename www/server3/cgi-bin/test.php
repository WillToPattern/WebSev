#! /usr/bin/php
<?php
    echo "Content-type: text/html\r\n\r\n";

    function generateRandomPassword($length = 12) {
        $chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+-=[]{}|;';
        $password = '';
        for ($i = 0; $i < $length; $i++) {
            $password .= $chars[rand(0, strlen($chars) - 1)];
        }
        return $password;
    }

    $password = generateRandomPassword();

    echo "<h1>Password Generator</h1>";
    echo "<p>Generated Password: <strong>" . htmlspecialchars($password) . "</strong></p>";
?>
