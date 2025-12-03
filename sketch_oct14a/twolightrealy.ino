
// #include <ESP8266WiFi.h>
// #include <ESP8266WebServer.h>

// const char* ssid = "OnePlus Nord CE4 Lite 5G";
// const char* password = "12345678";

// ESP8266WebServer server(80);

// #define RELAY1 D1
// #define RELAY2 D2

// void setup() {
//   Serial.begin(115200);

//   pinMode(RELAY1, OUTPUT);
//   pinMode(RELAY2, OUTPUT);

//   digitalWrite(RELAY1, HIGH);  // OFF (active LOW)
//   digitalWrite(RELAY2, HIGH);  // OFF

//   WiFi.begin(ssid, password);
//   while (WiFi.status() != WL_CONNECTED) {
//     delay(500);
//     Serial.print(".");
//   }

//   Serial.println("\nConnected!");
//   Serial.print("IP: ");
//   Serial.println(WiFi.localIP());

//   server.on("/LIGHT1ON", []() {
//     digitalWrite(RELAY1, LOW);  
//     server.send(200, "text/plain", "LIGHT 1 ON");
//   });

//   server.on("/LIGHT1OFF", []() {
//     digitalWrite(RELAY1, HIGH); 
//     server.send(200, "text/plain", "LIGHT 1 OFF");
//   });

//   server.on("/LIGHT2ON", []() {
//     digitalWrite(RELAY2, LOW);  
//     server.send(200, "text/plain", "LIGHT 2 ON");
//   });

//   server.on("/LIGHT2OFF", []() {
//     digitalWrite(RELAY2, HIGH); 
//     server.send(200, "text/plain", "LIGHT 2 OFF");
//   });

//   server.begin();
// }

// void loop() {
//   server.handleClient();
// }
