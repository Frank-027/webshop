<?php

$host = "localhost";
$user = "frank027";
$password = "Ihve1108&";
$database = "webshop_db";

$conn = new mysqli($host, $user, $password, $database);

if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

?>