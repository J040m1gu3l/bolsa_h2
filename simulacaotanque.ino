// ========== PINOS ==========
const int PIN_S1 = 2;
const int PIN_S2 = 3;
const int PIN_B1 = 22;
const int PIN_L1 = 23;
const int PIN_L2 = 24;

void setup() {
  pinMode(PIN_S1, INPUT_PULLUP);
  pinMode(PIN_S2, INPUT_PULLUP);
  pinMode(PIN_B1, OUTPUT);
  pinMode(PIN_L1, OUTPUT);
  pinMode(PIN_L2, OUTPUT);
}

void loop() {
  int s1 = !digitalRead(PIN_S1);
  int s2 = !digitalRead(PIN_S2);

  // tanque vazio
  if (s1 == 0 && s2 == 0) {
    digitalWrite(PIN_B1, HIGH);
    digitalWrite(PIN_L1, LOW);
    digitalWrite(PIN_L2, LOW);
  }

  // tanque 50%
  else if (s1 == 1 && s2 == 0) {
    digitalWrite(PIN_B1, HIGH);
    digitalWrite(PIN_L1, HIGH);
    digitalWrite(PIN_L2, LOW);
  }

  // erro
  else if (s1 == 0 && s2 == 1) {
    digitalWrite(PIN_L1, HIGH);
    digitalWrite(PIN_L2, HIGH);
    delay(300);
    digitalWrite(PIN_L1, LOW);
    digitalWrite(PIN_L2, LOW);
    delay(300);
  }

  // tanque cheio
  else if (s1 == 1 && s2 == 1) {
    digitalWrite(PIN_B1, LOW);
    digitalWrite(PIN_L1, HIGH);
    digitalWrite(PIN_L2, HIGH);
  }

  delay(100);
}