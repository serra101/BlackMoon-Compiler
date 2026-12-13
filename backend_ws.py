"""WebSocket endpoint helpers extracted from backend.py."""

from __future__ import annotations

import logging
from typing import Dict

from fastapi import WebSocket, WebSocketDisconnect

from backend_handler import TerminalHandler

logger = logging.getLogger(__name__)


async def terminal_websocket_endpoint(
    websocket: WebSocket,
    active_connections: Dict[int, TerminalHandler],
) -> None:
    connection_id = id(websocket)

    try:
        await websocket.accept()
        logger.info(f"📱 New WebSocket connection: {connection_id}")

        try:
            await websocket.send_text("BLACKMOON_WS_READY\n")
        except Exception as e:
            logger.error(f"Failed to send WS ready message: {e}")

        handler = TerminalHandler(websocket)
        active_connections[connection_id] = handler

        while True:
            try:
                data = await websocket.receive_text()
                logger.info(f"📩 Received from {connection_id}: {data[:100]}")
                await handler.handle_message(data)

            except WebSocketDisconnect:
                logger.info(f"📤 WebSocket disconnected: {connection_id}")
                break
            except Exception as e:
                logger.error(f"❌ WebSocket error for {connection_id}: {e}")
                await websocket.send_text(f"❌ Error: {str(e)}\n")

    except Exception as e:
        logger.error(f"❌ Connection error {connection_id}: {e}")

    finally:
        if connection_id in active_connections:
            handler = active_connections.pop(connection_id)
            await handler.cleanup()
            logger.info(f"🧹 Cleaned up connection: {connection_id}")
