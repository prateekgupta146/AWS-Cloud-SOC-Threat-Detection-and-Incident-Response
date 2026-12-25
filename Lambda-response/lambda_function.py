import json
import logging

from event_parser import parse_guardduty_event
from response_handler import evaluate_response
from notification import send_security_notification


logger = logging.getLogger()

logger.setLevel(logging.INFO)


def lambda_handler(event, context):

    logger.info("AWS Cloud SOC Lambda execution started")

    try:

        finding = parse_guardduty_event(event)

        logger.info(
            "Security finding processed: %s",
            finding["finding_id"]
        )

        response = evaluate_response(finding)

        logger.info(
            "Incident priority assigned: %s",
            response["incident_priority"]
        )

        notification = send_security_notification(
            finding,
            response
        )

        result = {
            "status": "SUCCESS",
            "finding": finding,
            "response": response,
            "notification": notification
        }

        logger.info(
            "AWS Cloud SOC processing completed successfully"
        )

        return {
            "statusCode": 200,
            "body": json.dumps(result)
        }

    except ValueError as error:

        logger.warning(
            "Invalid security event: %s",
            str(error)
        )

        return {
            "statusCode": 400,
            "body": json.dumps({
                "status": "INVALID_EVENT",
                "message": str(error)
            })
        }

    except Exception:

        logger.exception(
            "AWS Cloud SOC Lambda execution failed"
        )

        raise
