// ===============================
// Shelf AI Upload
// ===============================

async function upload() {

    const fileInput = document.getElementById("imageInput");
    const formData = new FormData();

    formData.append("file", fileInput.files[0]);

    const response = await fetch("http://127.0.0.1:8000/upload", {
        method: "POST",
        body: formData
    });

    const data = await response.json();

    document.getElementById("result").innerHTML = `
        <h3>Products Detected: ${data.product_count}</h3>
        <h3>Status: ${data.status}</h3>
        <h3>Predicted Empty In: ${data.prediction}</h3>
    `;
}


// ===============================
// RFID Inventory — Add Stock
// ===============================

async function addStock() {

    const pid = document.getElementById("pid").value;
    const name = document.getElementById("name").value;
    const qty = document.getElementById("qty").value;

    await fetch(
        `http://127.0.0.1:8000/rfid/add?pid=${pid}&name=${name}&qty=${qty}`,
        { method: "POST" }
    );

    // instant refresh
    await viewInventory();
}


// ===============================
// RFID Inventory — Sell Stock
// ===============================

async function sellStock() {

    const pid = document.getElementById("pid").value;
    const qty = document.getElementById("qty").value;

    const res = await fetch(
        `http://127.0.0.1:8000/rfid/sell?pid=${pid}&qty=${qty}`,
        { method: "POST" }
    );

    const data = await res.json();

    alert(data.message);

    // instant refresh
    await viewInventory();
}


// ===============================
// Inventory Display
// ===============================

async function viewInventory() {

    const res = await fetch("http://127.0.0.1:8000/inventory");
    const data = await res.json();

    const container = document.getElementById("inventory");

    container.innerHTML = "<h3>Inventory Status</h3>";

    data.inventory.forEach(item => {

        const stockColor =
            item[2] === 0 ? "red" :
            item[2] < 3 ? "orange" :
            "green";

        container.innerHTML += `
            <div style="margin:6px 0">
                ID: ${item[0]} |
                ${item[1]} |
                Stock:
                <span style="color:${stockColor}; font-weight:bold">
                    ${item[2]}
                </span>
            </div>
        `;
    });
}
