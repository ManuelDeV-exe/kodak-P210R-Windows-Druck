import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from queue_control import is_safe_handshake_failure,pause_after_successes


class QueueControlTests(unittest.TestCase):
    def test_exactly_two_then_pause(self):
        self.assertFalse(pause_after_successes(0,1,6))
        self.assertFalse(pause_after_successes(1,2,6))
        self.assertTrue(pause_after_successes(2,3,6))
        self.assertFalse(pause_after_successes(3,4,6))
        self.assertTrue(pause_after_successes(4,5,6))
        self.assertFalse(pause_after_successes(6,7,6))
    def test_handshake_without_transfer_is_retryable(self):
        report={'error':"RuntimeError('initial: unexpected response 0404280000000000')",'image_bytes_sent':0,'transfers':[]}
        self.assertTrue(is_safe_handshake_failure(report,report['error']))
    def test_no_retry_after_any_image_data(self):
        r={'error':'initial: unexpected response 0404280000000000','image_bytes_sent':650,'transfers':[]}
        self.assertFalse(is_safe_handshake_failure(r,r['error']))
        r['image_bytes_sent']=0;r['transfers']=[{'offset':0}]
        self.assertFalse(is_safe_handshake_failure(r,r['error']))
    def test_no_retry_when_report_missing_or_ambiguous(self):
        self.assertFalse(is_safe_handshake_failure({},'initial: unexpected response'))
        self.assertFalse(is_safe_handshake_failure({'error':'foo','image_bytes_sent':0,'transfers':[]},'foo'))
        self.assertFalse(is_safe_handshake_failure({'error':'initial: unexpected response','transfers':[]},'foo'))

if __name__=='__main__':unittest.main()