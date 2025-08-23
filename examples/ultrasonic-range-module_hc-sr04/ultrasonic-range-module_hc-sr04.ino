const int trans_pin = 10; //Trig
const int recv_pin = 11; //Echo
float dist_m; //distance variable
float duration_us; //time var

void setup() {
  Serial.begin(9600);
  pinMode(trans_pin,OUTPUT); //transmit is ouput
  pinMode(recv_pin,INPUT); //receive is input
}

void loop() {
  // ou only need to supply a short 10uS
  // pulse to the trigger input to start the ranging, and then the module will send out
  // an 8 cycle burst of ultrasound at 40 kHz and raise its echo. The Echo is a
  // distance object that is pulse width and the range in proportion
  //       ___                                                      ___
  // _____|   |____________________________________________________|   |___...  <-- trigger input to module: 10 us TTL
  //               _   _   _   _   _   _   _   _
  // _____________| |_| |_| |_| |_| |_| |_| |_| |__________________________...  <-- sonic burst from module: 8 cycle sonic burst
  //                                                 _________
  // _______________________________________________|         |____________...  <-- echo pulse output to user
  //
  digitalWrite(trans_pin,LOW); // ensure no errant transmission
  delayMicroseconds(5);

  digitalWrite(trans_pin,HIGH); // transmit
  delayMicroseconds(10);

  digitalWrite(trans_pin,LOW); // stop transmission
  duration_us = pulseIn(recv_pin,HIGH); // listen for pulses, duration in us (microseconds, 1/10^6 second)

  // dist (meter) = delta_t (seconds) * c (m/s) / 2, where c = 340 m/s
  dist_m = (duration_us/1000000) * 340 / 2;

  Serial.print(dist_m);
  Serial.println(" m");

  delay(1000); // Wait time for next measurement, min 60 ms
}
