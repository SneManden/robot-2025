import { define } from "../utils.ts"
import { ReadGyro } from "../islands/ReadGyro.tsx";

export default define.page(() => {
  return (
    <main>
      <h1>Gyro sensor output</h1>
      <ReadGyro />
    </main>
  );
});
