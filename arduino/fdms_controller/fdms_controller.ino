/*
  Face Mask Detection and Sanitisation System - Arduino Controller

  Representative Arduino Uno sketch reconstructed from the project concept.
  Commands are received over serial from a Python/Android gateway.

  Commands:
    GRANT     - show access granted feedback
    DENY      - show access denied feedback
    SANITISE  - activate sanitiser relay briefly
*/

#include <LiquidCrystal.h>

const int relayPin = 8;
const int greenLedPin = 9;
const int redLedPin = 10;
const int buzzerPin = 11;

LiquidCrystal lcd(12, 7, 6, 5, 4, 3);

void setup() {
  pinMode(relayPin, OUTPUT);
  pinMode(greenLedPin, OUTPUT);
  pinMode(redLedPin, OUTPUT);
  pinMode(buzzerPin, OUTPUT);

  digitalWrite(relayPin, LOW);
  digitalWrite(greenLedPin, LOW);
  digitalWrite(redLedPin, LOW);
  digitalWrite(buzzerPin, LOW);

  Serial.begin(9600);
  lcd.begin(16, 2);
  lcd.print("FDMS Ready");
}

void loop() {
  if (!Serial.available()) {
    return;
  }

  String command = Serial.readStringUntil('\n');
  command.trim();
  command.toUpperCase();

  if (command == "GRANT") {
    grantAccess();
  } else if (command == "DENY") {
    denyAccess();
  } else if (command == "SANITISE") {
    activateSanitiser();
  }
}

void grantAccess() {
  digitalWrite(greenLedPin, HIGH);
  digitalWrite(redLedPin, LOW);
  noTone(buzzerPin);

  lcd.clear();
  lcd.print("Access Granted");
  lcd.setCursor(0, 1);
  lcd.print("Please sanitise");
}

void denyAccess() {
  digitalWrite(greenLedPin, LOW);
  digitalWrite(redLedPin, HIGH);
  tone(buzzerPin, 1200, 500);

  lcd.clear();
  lcd.print("Access Denied");
  lcd.setCursor(0, 1);
  lcd.print("Check mask/temp");
}

void activateSanitiser() {
  digitalWrite(relayPin, HIGH);
  delay(1200);
  digitalWrite(relayPin, LOW);
}

