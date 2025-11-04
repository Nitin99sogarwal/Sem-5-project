// 👇 Enter your ESP8266 IP here
const ESP_IP = "http://192.168.1.82";  // <- update with your ESP IP

function toggleDevice(state, id) {
  // Future: you can use 'id' if you have multiple relays
  let url = `${ESP_IP}/${state}`;

  fetch(url)
    .then(response => {
      if (response.ok) {
        alert(`✅ Device ${id} turned ${state.toUpperCase()} successfully!`);
      } else {
        alert("⚠️ Failed to send command");
      }
    })
    .catch(() => {
      alert("❌ ESP8266 not reachable. Check Wi-Fi or IP.");
    });
}
