# NTT DATA Business Solutions: ServiceNow portfolio site (mock)

Design mock for review. Not a live site: forms send nothing, and the pink
"review notes" mark every item still to be confirmed by the client.

Keep this repository private.

## What's here

| Path | What it is |
| --- | --- |
| `index.html` | The whole mock (27 pages in one file). Uploaded together with `assets/`. |
| `assets/` | The official NTT DATA logo and ServiceNow partner badge, as supplied. The logo's empty margin is trimmed; nothing else is altered. |
| `build.py` | Generates `index.html` from the page content and the parts in `src/`. |
| `src/` | Styles, the home page body, the small script and the three illustrative panels. |
| `.github/workflows/deploy.yml` | Uploads `index.html` and `assets/` to the dev domain on every change to `main`. |

## Making a change

Edit `build.py` (page content) or the files in `src/` (styles, home page), then:

```bash
python3 build.py
```

Commit and push to `main`. The upload runs by itself and takes about a minute.
`index.html` is rebuilt during the upload, so edit the sources, not `index.html`.

## Upload settings

The upload uses three repository secrets (Settings > Secrets and variables > Actions):

- `FTP_SERVER`: the FTP server name from the hosting control panel
- `FTP_USERNAME`: the full FTP username, including the `@domain` part
- `FTP_PASSWORD`: that FTP account's password

The FTP account should be limited to the folder the mock lives in, so the
upload cannot touch anything else on the hosting.
