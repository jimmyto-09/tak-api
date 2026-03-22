from time import time
from flask import request, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total de requests HTTP",
    ["method", "endpoint", "status"]
)

REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "Latencia de requests HTTP en segundos",
    ["method", "endpoint"]
)

TASK_CREATED_COUNT = Counter(
    "tasks_created_total",
    "Total de tareas creadas"
)

TASK_COMPLETED_COUNT = Counter(
    "tasks_completed_total",
    "Total de tareas completadas"
)


def setup_metrics(app):
    @app.before_request
    def start_timer():
        request.start_time = time()

    @app.after_request
    def record_metrics(response):
        endpoint = request.path
        method = request.method
        status = response.status_code

        if endpoint != "/metrics":
            REQUEST_COUNT.labels(
                method=method,
                endpoint=endpoint,
                status=status
            ).inc()

            latency = time() - getattr(request, "start_time", time())
            REQUEST_LATENCY.labels(
                method=method,
                endpoint=endpoint
            ).observe(latency)

        return response

    @app.route("/metrics", methods=["GET"])
    def metrics():
        return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)