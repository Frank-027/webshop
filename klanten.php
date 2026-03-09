<?php
include "db_connect.php";

$sql = "SELECT * FROM klanten";
$result = $conn->query($sql);
?>

<!DOCTYPE html>
<html>
<head>
    <title>Klanten</title>
    <link rel="stylesheet" href="style.css">
</head>

<body>
    <h1>Klantenlijst</h1>
    <table>
        <tr>
            <th>ID</th>
            <th>Naam</th>
            <th>Email</th>
            <th>Details</th>
        </tr>
        <?php
            while($row = $result->fetch_assoc()) {
                echo "<tr>";
                echo "<td>".$row["klant_id"]."</td>";
                echo "<td>".$row["naam"]."</td>";
                echo "<td>".$row["email"]."</td>";

                echo "<td><a href='klant_detail.php?id=".$row["klant_id"]."'>Bekijk</a></td>";

                echo "</tr>";
        }
        ?>
    </table>
</body>
</html>