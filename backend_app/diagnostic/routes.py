import logging

import pymysql
from flask import Blueprint, jsonify, request

from backend_app.diagnostic.service import create_request, list_requests
from backend_app.diagnostic.validators import (
    clamp_limit,
    normalize_payload,
    required_missing,
)
from backend_app.utils.http import json_error, parse_json_body

diagnostic_bp = Blueprint(
    "diagnostic_requests",
    __name__,
    url_prefix="/api/diagnostic-requests",
)


@diagnostic_bp.route("", methods=["POST"])
def create_diagnostic_request():
    """
    Endpoint para recibir los datos del formulario y guardarlos en la tabla diagnostic_requests.
    """
    body = parse_json_body()
    if body is None:
        return json_error("Se requiere un body JSON válido", 400)

    missing = required_missing(body)
    if missing:
        return json_error("Faltan campos obligatorios", 400, missing_fields=missing)

    payload = normalize_payload(body)

    try:
        new_id = create_request(payload)
    except pymysql.MySQLError as exc:
        logging.exception("Error al guardar diag request")
        return json_error(
            "Error al guardar en la base de datos",
            500,
            details=str(exc),
        )

    return jsonify({
        "success": True,
        "id": new_id,
        "message": "Diagnostic request creado correctamente",
    }), 201


@diagnostic_bp.route("", methods=["GET"])
def list_diagnostic_requests():
    """
    Endpoint sencillo para ver los últimos registros.
    ?limit=10 (opcional)
    """
    limit = clamp_limit(request.args.get("limit"))

    try:
        rows = list_requests(limit)
    except pymysql.MySQLError as exc:
        logging.exception("Error al leer diag requests")
        return json_error(
            "Error al leer de la base de datos",
            500,
            details=str(exc),
        )

    return jsonify(rows), 200
