<?php
// Connect to Oracle using OCI8
$conn = oci_connect('system', 'jegatorcl', 'localhost/XEPDB1'); // replace with your Oracle DB connection string

if (!$conn) {
    $e = oci_error();
    die("Connection failed: " . $e['message']);
}

// Get form data
$name = $_POST['name'];
$phone = $_POST['phone'];
$email = $_POST['email'];

// Prepare SQL
$sql = 'INSERT INTO users (name, phone, email) VALUES (:name, :phone, :email)';
$stmt = oci_parse($conn, $sql);

// Bind variables
oci_bind_by_name($stmt, ':name', $name);
oci_bind_by_name($stmt, ':phone', $phone);
oci_bind_by_name($stmt, ':email', $email);

// Execute
$result = oci_execute($stmt);

if ($result) {
    echo "Data inserted successfully!";
} else {
    $e = oci_error($stmt);
    echo "Error inserting data: " . $e['message'];
}

oci_free_statement($stmt);
oci_close($conn);
?>
