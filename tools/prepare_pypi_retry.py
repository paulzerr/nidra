"""Wait for PyPI maintenance to end, then prepare one publisher-only retry."""
import json
import os
from pathlib import Path
import re
import subprocess
import time
from urllib.error import HTTPError
from urllib.request import urlopen


def uploads_available(status: dict) -> bool:
    backend = next(c for c in status['components'] if c['name'] == 'pypi.org - Backends')
    incident = any('upload' in i['name'].lower() and 'pypi' in i['name'].lower()
                   for i in status['incidents'] if i['status'] != 'resolved')
    return backend['status'] == 'operational' and not incident


def publisher_job(run: dict, jobs: list) -> dict:
    assert run['path'] == '.github/workflows/build.yml' and run['event'] == 'push'
    assert re.fullmatch(r'v\d+\.\d+\.\d+', run['head_branch']), 'Not a release tag'
    assert run['status'] == 'completed' and run['conclusion'] == 'failure'
    selected = [j for j in jobs if j['name'] == 'Publish package to PyPI']
    assert len(selected) == 1 and selected[0]['conclusion'] == 'failure'
    assert all(j['conclusion'] == 'success' for j in jobs if j['id'] != selected[0]['id']), 'QA/release prerequisites did not all pass'
    return selected[0]


def read_json(url: str) -> dict:
    with urlopen(url, timeout=30) as response:
        return json.load(response)


def main() -> None:
    repository = os.environ['GITHUB_REPOSITORY']
    run_id = os.environ['RELEASE_RUN_ID']
    assert repository == 'paulzerr/nidra' and run_id.isdigit()
    audit = Path('.qa/pypi-retry-audit')
    audit.mkdir(parents=True, exist_ok=True)
    for _ in range(66):
        status = read_json('https://status.python.org/api/v2/summary.json')
        (audit / 'pypi-status.json').write_text(json.dumps(status, indent=2) + '\n')
        if uploads_available(status):
            break
        print('PyPI uploads remain disabled; checking again in five minutes.', flush=True)
        time.sleep(300)
    else:
        raise SystemExit('PyPI maintenance continues; retry this helper after service recovery.')
    def get(resource: str) -> dict:
        return json.loads(subprocess.check_output(['gh', 'api', f'repos/{repository}/{resource}']))
    run = get('actions/runs/' + run_id)
    jobs = get('actions/runs/' + run_id + '/jobs?per_page=100')
    (audit / 'run-before.json').write_text(json.dumps(run, indent=2) + '\n')
    (audit / 'jobs-before.json').write_text(json.dumps(jobs, indent=2) + '\n')
    job = publisher_job(run, jobs['jobs'])
    version = run['head_branch'][1:]
    try:
        published = read_json(f'https://pypi.org/pypi/nidra/{version}/json')
    except HTTPError as error:
        if error.code != 404:
            raise
        (audit / 'pypi-version-before.json').write_bytes(error.read())
    else:
        (audit / 'pypi-version-before.json').write_text(json.dumps(published, indent=2) + '\n')
        raise SystemExit('Version is already on PyPI; inspect its files before retrying.')
    payload = {'enable_debug_logging': False}
    (audit / 'request.json').write_text(json.dumps(payload, indent=2) + '\n')
    endpoint = f'repos/{repository}/actions/jobs/{job["id"]}/rerun'
    (audit / 'update.json').write_text(json.dumps({'method': 'POST', 'endpoint': endpoint, 'body': payload}, indent=2) + '\n')
    summary = f'Retry only failed PyPI publisher job {job["id"]} for {version}, using the already QA-verified artifacts. No builds, QA or GitHub release jobs are rerun.\n\n`POST {endpoint}`\n\n```json\n{json.dumps(payload)}\n```\n'
    print(summary, flush=True)
    with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as stream:
        stream.write(summary)
    with open(os.environ['GITHUB_OUTPUT'], 'a') as stream:
        stream.write(f'endpoint={endpoint}\n')


if __name__ == '__main__':
    main()
