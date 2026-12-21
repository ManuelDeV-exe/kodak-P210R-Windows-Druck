"""Pure batch policy helpers. No printer protocol or private data."""


def pause_after_successes(successful, job_index, total_jobs):
    """A pause is due before job 3, 5, 7... after complete pairs."""
    return 1 < job_index <= total_jobs and successful > 0 and successful % 2 == 0


def is_safe_handshake_failure(report, error):
    """Only a proven failure before ANY image transmission can be retried.

    The printer's 040428 response has no confirmed meaning. Never treat it
    as a success or a mandatory thermal status. An absent report is unsafe.
    """
    if not isinstance(report, dict) or not report:
        return False
    if report.get('image_bytes_sent', 1) != 0:
        return False
    if report.get('transfers'):
        return False
    text = str(report.get('error') or error or '').lower()
    return ('initial' in text or 'handshake' in text) and (
        'unexpected response' in text or 'unerwartete antwort' in text
        or 'timeout' in text or 'timed out' in text
    )