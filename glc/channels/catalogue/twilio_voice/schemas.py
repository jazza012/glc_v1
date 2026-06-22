"""Channel-specific Pydantic types for the twilio_voice adapter. Add types
here as needed; the canonical ChannelMessage / ChannelReply envelope
lives in glc.channels.envelope."""

from __future__ import annotations

# from pydantic import BaseModel
# class TwilioVoiceSpecificType(BaseModel):
#     ...

from pydantic import BaseModel
from typing import Optional, Literal


# -------------------------------------------------
# 1. Inbound Twilio webhook (call / message events)
# -------------------------------------------------
class TwilioInboundEvent(BaseModel):
    From: str
    To: str
    CallSid: Optional[str] = None
    AccountSid: Optional[str] = None
    CallStatus: Optional[str] = None  # ringing, in-progress, completed
    Direction: Optional[str] = None   # inbound / outbound


# -------------------------------------------------
# 2. Media Streams frame (real-time audio packets)
# -------------------------------------------------
class TwilioMediaStreamFrame(BaseModel):
    event: Literal["media"]
    stream_sid: Optional[str] = None
    call_sid: Optional[str] = None

    # base64 encoded mu-law audio (as Twilio sends)
    media_payload: str

    timestamp: Optional[str] = None


# -------------------------------------------------
# 3. Transcription result (internal pipeline)
# -------------------------------------------------
class TwilioTranscriptionResult(BaseModel):
    text: str
    voice_audio_ref: str  # MUST be artifact handle like "art:xxx"
    confidence: Optional[float] = None


# -------------------------------------------------
# 4. Outbound TwiML response (send() contract)
# -------------------------------------------------
class TwilioTwiMLResponse(BaseModel):
    twiml: str  # raw XML string

    # optional metadata for testing/debugging
    status: Optional[int] = 200
    code: Optional[int] = None
