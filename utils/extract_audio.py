
import ffmpeg

def extract_audio(input_video: str, output_audio: str) -> dict:
    try:
        ffmpeg.input(input_video).output(output_audio, format='wav').run(overwrite_output=True)
        return {"success": True, "message": f"Audio extracted successfully into '{output_audio}'."}
    except ffmpeg.Error as e:
        return {"success": False, "message": f"FFmpeg error: {e.stderr.decode()}"}
    except Exception as e:
        return {"success": False, "message": str(e)}
