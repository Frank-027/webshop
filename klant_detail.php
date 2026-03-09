<?php
    include "db_connect.php";

    $klant_id = $_GET["id"];

    $sql = "
    SELECT klanten.naam,
    producten.naam AS product,
    producten.prijs,
    bestellingen.aantal
    FROM bestellingen
    JOIN klanten
    ON bestellingen.klant_id = klanten.klant_id
    JOIN producten
    ON bestellingen.product_id = producten.product_id
    WHERE klanten.klant_id = $klant_id
    ";

    $result = $conn->query($sql);
?>

<!DOCTYPE html>
<html>
<head>
    <title>Bestellingen</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <h1>Bestellingen van klant</h1>
    <table>
        <tr>
            <th>Product</th>
            <th>Prijs</th>
            <th>Aantal</th>
            <th>Totaal</th>
        </tr>

        <?php
            $totaal = 0;

            while($row = $result->fetch_assoc()) {
                $prijs = $row["prijs"];
                $aantal = $row["aantal"];
                $lijn_totaal = $prijs * $aantal;
                $totaal += $lijn_totaal;

                echo "<tr>";
                    echo "<td>".$row["product"]."</td>";
                    echo "<td>".$prijs."</td>";
                    echo "<td>".$aantal."</td>";
                    echo "<td>".$lijn_totaal."</td>";
                echo "</tr>";
            }

            echo "<tr>";
            echo "<td colspan='3'><b>TOTAAL</b></td>";
            echo "<td><b>".$totaal."</b></td>";
            echo "</tr>";
        ?>
    </table>
</body>
</html>