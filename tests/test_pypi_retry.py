import unittest
from tools.prepare_pypi_retry import publisher_job, uploads_available


class PyPIRetryTests(unittest.TestCase):
    def test_maintenance_and_upload_incidents_block_retry(self):
        status = {'components': [{'name': 'pypi.org - Backends', 'status': 'under_maintenance'}], 'incidents': []}
        self.assertFalse(uploads_available(status))
        status['components'][0]['status'] = 'operational'
        status['incidents'] = [{'name': 'PyPI Uploads Temporarily Disabled', 'status': 'identified'}]
        self.assertFalse(uploads_available(status))
        status['incidents'][0]['status'] = 'resolved'
        self.assertTrue(uploads_available(status))

    def test_only_publisher_failure_can_be_retried(self):
        run = {'path': '.github/workflows/build.yml', 'event': 'push', 'head_branch': 'v0.2.4', 'status': 'completed', 'conclusion': 'failure'}
        jobs = [{'id': 1, 'name': 'qa / report', 'conclusion': 'success'}, {'id': 2, 'name': 'Publish package to PyPI', 'conclusion': 'failure'}]
        self.assertEqual(publisher_job(run, jobs)['id'], 2)
        jobs[0]['conclusion'] = 'failure'
        with self.assertRaises(AssertionError):
            publisher_job(run, jobs)
        jobs[0]['conclusion'] = 'success'
        run['path'] = '.github/workflows/preview.yml'
        with self.assertRaises(AssertionError):
            publisher_job(run, jobs)


if __name__ == '__main__':
    unittest.main()
