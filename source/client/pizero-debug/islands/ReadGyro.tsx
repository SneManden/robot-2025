import { useSignal } from "@preact/signals";
import { useEffect } from "preact/hooks";
import { Mqtt, MqttPackets, WebSocketMqttClient } from "jsr:@ymjacky/mqtt5";
import { Canvas, DrawFn } from "./Canvas.tsx";

type Gyro = { x: number, y: number, z: number };

function isGyro(value: unknown): value is Gyro {
  if (!value || typeof value !== "object") {
    return false;
  }

  if (!("x" in value) || !("y" !in value) || !("z" !in value)) {
    return false;
  }

  const { x, y, z} = value;
  if (typeof x != "number" || typeof y != "number" || typeof z != "number") {
    return false;
  }

  return true;
}

export function ReadGyro() {
  const gyroSignal = useSignal<Gyro>({ x: 0, y: 0, z: 0});
  const lastUpdated = useSignal<string | null>(null);
  const gyroSignalBuffer = useSignal<Gyro[]>([]);

  const topic = "crobot25/test";

  const client = new WebSocketMqttClient({
    url: new URL("ws://localhost:9001"),
    // clientId: 'clientA',
    // password: 'pass',
    // logger: console.debug,
    clean: true,
    protocolVersion: Mqtt.ProtocolVersion.MQTT_V3_1_1,
    keepAlive: 30,
  });

  const decoder = new TextDecoder();

  const GyroBufferMaxLength = 30;

  const drawFromGyro: (k:keyof Gyro) => DrawFn = (k) => {
    return (ctx, frameNumber) => {
      const { width: w, height: h } = ctx.canvas;

      ctx.clearRect(0, 0, w, h);
      ctx.fillStyle = "#fff";

      // Draw the axises
      ctx.strokeStyle = "#000";
      // x-axis
      ctx.beginPath();
      ctx.moveTo(0, h / 2);
      ctx.lineTo(w, h / 2);
      ctx.stroke();
      ctx.closePath();
      // y-axis
      ctx.beginPath();
      ctx.moveTo(25, 0);
      ctx.lineTo(25, h);
      ctx.stroke();
      ctx.closePath();

      // Draw values
      ctx.fillStyle = "#6f8cdd";

      const MAX_VALUE = 25; // Should represent maximum amplitude, i.e. y-axis portion shown is (-MAX_VALUE, MAX_VALUE)
      const spacing = w / GyroBufferMaxLength;
      const points = gyroSignalBuffer.value.map((gyro, index) => {
        const value = gyro[k];
        const x = index * spacing;
        const y = h/2 - (value / MAX_VALUE * h/2);
        return { x, y };
      });

      // line segments
      ctx.beginPath();
      ctx.moveTo(points[0].x, points[0].y);
      for (const { x, y } of points.slice(1)) {
        ctx.lineTo(x, y);
        ctx.moveTo(x, y);
      }
      ctx.stroke();
      ctx.closePath();

      // points
      for (const { x, y } of points) {
        ctx.beginPath();
        ctx.arc(x, y, 2, 0, 2*Math.PI);
        ctx.fill();
        ctx.closePath();
      }
      
    };
  }

  useEffect(() => {
    if (!client) {
      return;
    }
    
    async function main() {
      await client.connect();

      client.on("publish", (event:CustomEvent<MqttPackets.PublishPacket>) => {
        const packet = event.detail;
        const receiveMessage = decoder.decode(packet.payload);
        console.log("Received message:", { packetId: packet.packetId, topic: packet.topic, qos: packet.qos });

        if (packet.topic === topic) {
          const gyroValue = JSON.parse(receiveMessage);
          if (isGyro(gyroValue)) {
            gyroSignal.value = gyroValue;
            if (gyroSignalBuffer.value.length < GyroBufferMaxLength) {
              gyroSignalBuffer.value = [...gyroSignalBuffer.value, gyroValue];
            } else {
              gyroSignalBuffer.value = [...gyroSignalBuffer.value.slice(1, GyroBufferMaxLength), gyroValue];
            }
            lastUpdated.value = new Date().toISOString();
          }
        }
      });

      await client.subscribe([topic], Mqtt.QoS.AT_LEAST_ONCE);
    }

    main();

    return () => client.disconnect();
  }, [client]);

  if (!lastUpdated.value) {
    return <p>No data.</p>;
  }

  return (
    <div>
      <p>Last updated: { lastUpdated.value }</p>
      <ul>
        <li>
          <div>x: { gyroSignal.value.x.toFixed(2) }</div>
          <Canvas draw={drawFromGyro("x")} />
        </li>
        <li>
          <div>y: { gyroSignal.value.y.toFixed(2) }</div>
          <Canvas draw={drawFromGyro("y")} />
        </li>
        <li>
          <div>z: { gyroSignal.value.z.toFixed(2) }</div>
          <Canvas draw={drawFromGyro("z")} />
        </li>
      </ul>
    </div>
  );
}
