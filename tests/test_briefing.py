import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from briefing import build

class BriefingTests(unittest.TestCase):
    def test_report_contains_sections(self):
        report = build(fetcher=lambda query: [('Example headline','https://example.org/article','Example Publisher','2026-12-14 08:00 CST')])
        for section in ['New Technology','BESS','Marine','Data Center','OG&P','Chemical','Current workpoints','What happens next']:
            self.assertIn(section, report)
        self.assertIn('https://example.org/article', report)
    def test_feed_failure_is_visible(self):
        def fail(query): raise TimeoutError('test')
        report = build(fetcher=fail)
        self.assertIn('Coverage gap:', report)
        self.assertIn('TimeoutError', report)
if __name__ == '__main__': unittest.main()
