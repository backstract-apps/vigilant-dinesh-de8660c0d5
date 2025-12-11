"""
Auto-generated middleware file
Contains middleware functions and groups defined in the collection
"""

import os
from fastapi import Request, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Callable, List, Dict, Any
import jwt
from clerk_backend_api import Clerk
from clerk_backend_api.security.types import AuthenticateRequestOptions
import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


# Middleware: Rate Limiter Middleware
# Slug: rate_limiter_middleware
async def rate_limiter_middleware(request: Request) -> Dict[str, Any]:
    """
    Rate Limiter Middleware
    Generated from middleware ID: mid_d37e4644339741e6b971f01adbadb48d
    """
    try:
        from fastapi import FastAPI, Request, Response, HTTPException
        import os
        import time
        import asyncio
        from typing import Dict, Tuple
        from collections import defaultdict

        def setup_rate_limiter_middleware(app: FastAPI) -> FastAPI:
            """
            Setup Rate Limiter middleware with configurable capacity, refill rate, and exempted paths
            Uses token bucket algorithm for rate limiting
            """

            # Get configuration from environment variables
            capacity = int(
                os.getenv("RATE_LIMITER_CAPACITY", "2000")
            )  # Maximum requests per minute
            refill_rate = int(
                os.getenv("RATE_LIMITER_REFILL_RATE", "600")
            )  # Tokens added per minute
            exempted_path = os.getenv("RATE_LIMITER_EXEMPTED_PATH", "")

            # Validate configuration
            if capacity <= 0:
                capacity = 2000
            if refill_rate <= 0:
                refill_rate = 600
            if refill_rate > capacity:
                refill_rate = capacity  # Refill rate cannot exceed capacity

            # Token bucket storage: {client_id: (tokens, last_refill_time)}
            token_buckets: Dict[str, Tuple[float, float]] = defaultdict(
                lambda: (float(capacity), time.time())
            )

            # Lock for thread-safe access to token buckets
            bucket_lock = asyncio.Lock()

            def get_client_id(request: Request) -> str:
                """
                Get client identifier (IP address) for rate limiting
                """
                # Try to get real IP from various headers (for proxied requests)
                forwarded_for = request.headers.get("X-Forwarded-For")
                if forwarded_for:
                    # X-Forwarded-For can contain multiple IPs, take the first one
                    client_ip = forwarded_for.split(",")[0].strip()
                else:
                    real_ip = request.headers.get("X-Real-IP")
                    if real_ip:
                        client_ip = real_ip
                    else:
                        client_ip = request.client.host if request.client else "unknown"

                return client_ip

            def is_path_exempted(path: str, exempted_path: str) -> bool:
                """
                Check if the request path is exempted from rate limiting
                """
                if not exempted_path:
                    return False

                # Exact match or prefix match
                return path == exempted_path or path.startswith(
                    exempted_path.rstrip("/") + "/"
                )

            def refill_tokens(client_id: str) -> Tuple[float, float]:
                """
                Refill tokens for a client based on elapsed time
                Returns (current_tokens, last_refill_time)
                Note: This should be called within the bucket_lock context
                """
                current_time = time.time()
                tokens, last_refill = token_buckets[client_id]

                # Calculate time elapsed since last refill (in minutes)
                elapsed_minutes = (current_time - last_refill) / 60.0

                # Calculate tokens to add
                tokens_to_add = elapsed_minutes * refill_rate

                # Refill tokens (but don't exceed capacity)
                new_tokens = min(capacity, tokens + tokens_to_add)

                # Update last refill time
                new_last_refill = current_time

                # Update bucket
                token_buckets[client_id] = (new_tokens, new_last_refill)

                return (new_tokens, new_last_refill)

            async def consume_token(client_id: str) -> bool:
                """
                Try to consume a token from the client's bucket
                Returns True if token was consumed, False if rate limit exceeded
                """
                async with bucket_lock:
                    tokens, last_refill = refill_tokens(client_id)

                    if tokens >= 1.0:
                        # Consume one token
                        token_buckets[client_id] = (tokens - 1.0, last_refill)
                        return True
                    else:
                        # Rate limit exceeded
                        return False

            @app.middleware("http")
            async def rate_limiter_middleware(request: Request, call_next):
                # Get request path
                path = request.url.path

                # Check if path is exempted
                if is_path_exempted(path, exempted_path):
                    # Process request without rate limiting
                    response = await call_next(request)
                    return response

                # Get client identifier
                client_id = get_client_id(request)

                # Try to consume a token
                allowed = await consume_token(client_id)

                if not allowed:
                    # Rate limit exceeded
                    raise HTTPException(
                        status_code=429,
                        detail="Rate limit exceeded. Too many requests.",
                        headers={
                            "Retry-After": "60",  # Suggest retrying after 60 seconds
                            "X-RateLimit-Limit": str(capacity),
                            "X-RateLimit-Remaining": "0",
                        },
                    )

                # Process request
                response = await call_next(request)

                # Add rate limit headers to response
                async with bucket_lock:
                    tokens, _ = refill_tokens(client_id)
                    remaining = max(0, int(tokens))
                    response.headers["X-RateLimit-Limit"] = str(capacity)
                    response.headers["X-RateLimit-Remaining"] = str(remaining)

                return response

            return app

        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware: CORS Middleware
# Slug: cors_middleware
async def cors_middleware(request: Request) -> Dict[str, Any]:
    """
    CORS Middleware
    Generated from middleware ID: mid_81671de0ab614977ade9fc9b248cd01d
    """
    try:

        def setup_cors_middleware(app: FastAPI):
            """
            Setup CORS middleware with configuration from environment variables
            """

            # Get CORS configuration from environment variables
            origins = os.getenv("CORS_ORIGIN", "*").split(",")
            methods = os.getenv("CORS_METHOD", "GET,POST,PUT,DELETE,OPTIONS").split(",")
            allowed_headers = os.getenv("CORS_HEADERS", "*").split(",")
            exposed_headers = (
                os.getenv("CORS_EXPOSED_HEADERS", "").split(",")
                if os.getenv("CORS_EXPOSED_HEADERS")
                else []
            )
            credentials = os.getenv("CORS_CREDENTIALS", "false").lower() == "true"
            max_age = int(os.getenv("CORS_MAX_AGE", "3600"))

            # Add CORS middleware
            app.add_middleware(
                CORSMiddleware,
                allow_origins=origins,
                allow_credentials=credentials,
                allow_methods=methods,
                allow_headers=allowed_headers,
                expose_headers=exposed_headers,
                max_age=max_age,
            )

            return app

        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware Group Dependency Functions


async def default_dependency(request: Request) -> Dict[str, Any]:
    """
    Dependency function for middleware group: default
    Executes all middlewares in the group in sequence
    """
    result = {}

    # Execute cors_middleware
    middleware_result = await cors_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    # Execute rate_limiter_middleware
    middleware_result = await rate_limiter_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    return result
