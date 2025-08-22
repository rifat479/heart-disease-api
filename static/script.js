document.getElementById("predictForm").addEventListener("submit", async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const data = {};
    formData.forEach((value, key) => data[key] = value);

    const response = await fetch("/predict", {
        method: "POST",
        body: new URLSearchParams(data)
    });

    const result = await response.json();
    const resultDiv = document.getElementById("result");
    if(result.error){
        resultDiv.innerText = "Error: " + result.error;
    } else {
        resultDiv.innerText = result.result;
    }
});
