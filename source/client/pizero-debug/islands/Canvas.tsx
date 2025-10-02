import { useEffect, useRef } from "preact/hooks";

export const Canvas = (props: { draw: DrawFn }) => {  
  const { draw, ...rest } = props;
  const canvasRef = useCanvas(draw);

  return <canvas ref={canvasRef} {...rest}/>
}

export type DrawFn = (context: CanvasRenderingContext2D, frameCount: number) => void;

export const useCanvas = (draw:DrawFn) => {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  
  useEffect(() => {
    const canvas = canvasRef.current;
    const context = canvas?.getContext("2d");
    if (!context) {
      throw new Error("Failed to get canvas drawing context.");
    }

    let frameCount = 0;
    let animationFrameId: number;
    
    const render = () => {
      frameCount++;
      draw(context, frameCount);
      animationFrameId = requestAnimationFrame(render);
    };
    render();
    
    return () => cancelAnimationFrame(animationFrameId);
  }, [draw]);
  
  return canvasRef
}
