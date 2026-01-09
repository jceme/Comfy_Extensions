from comfy_api.latest import io

class FpsHelper(io.ComfyNode):
    """
    A helper node to calculate the number of frames for a given duration in seconds and fps.
    """

    @classmethod
    def define_schema(cls) -> io.Schema:
        return io.Schema(
            node_id="FpsHelper",
            display_name="FPS Helper",
            category="video",
            inputs=[
                io.Float.Input(
                    "sec",
                    default=5.0,
                    min=0.0,
                    step=0.1,
                    display_mode=io.NumberDisplay.number,
                    tooltip="Duration in seconds.",
                    lazy=True,
                ),
                io.Int.Input(
                    "fps",
                    default=16,
                    min=1,
                    step=1,
                    display_mode=io.NumberDisplay.number,
                    tooltip="Frames per second.",
                    lazy=True,
                ),
            ],
            outputs=[
                io.Int.Output(display_name="length", tooltip="Total number of frames."),
                io.Float.Output(display_name="fps", tooltip="Frames per second."),
            ],
        )

    @classmethod
    def execute(cls, sec, fps) -> io.NodeOutput:
        length = int(sec * fps) + 1
        return io.NodeOutput(length, fps)
