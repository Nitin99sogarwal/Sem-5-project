
// #include <ESP8266WiFi.h>
// #include <Servo.h>

// Servo servo;

// const char* ssid = "Airtel_mohi_1015";
// const char* password = "Air@29485";

// WiFiServer server(80);

// void setup() {
//   Serial.begin(115200);
//   Serial.println();
//   Serial.println("ESP8266 Starting...");
  
//   servo.attach(2);  // D4 pin for servo

//   Serial.print("Connecting to WiFi: ");
//   Serial.println(ssid);

//   WiFi.begin(ssid, password);

//   // Wait until connected
//   while (WiFi.status() != WL_CONNECTED) {
//     delay(500);
//     Serial.print(".");
//   }

//   Serial.println();
//   Serial.println("WiFi Connected Successfully!");
//   Serial.print("ESP8266 IP Address: ");
//   Serial.println(WiFi.localIP());   // <-- This prints the IP address

//   server.begin();
//   Serial.println("Server Started...");
// }

// void loop() {
//   WiFiClient client = server.available();
//   if (!client) return;

//   String request = client.readStringUntil('\r');
//   client.flush();

//   Serial.print("Request: ");
//   Serial.println(request);

//   if (request.indexOf("/gate?cmd=1") != -1) {
//     servo.write(180);
//     Serial.println("Gate Open (Servo 180°)");
//   }
//   else if (request.indexOf("/gate?cmd=0") != -1) {
//     servo.write(0);
//     Serial.println("Gate Closed (Servo 0°)");
//   }

//   // Response to laptop
//   client.println("HTTP/1.1 200 OK");
//   client.println("Content-Type: text/html");
//   client.println();
//   client.println("OK");
// }


