# NTT DATA ServiceNow site (mock)

Design mock for review. Not a live site: forms send nothing, and the pink
"review notes" mark every item still to be confirmed by the client.

Keep this repository private.

## What's here

| Path | What it is |
| --- | --- |
| `index.html` | The whole mock (27 pages in one file). Uploaded together with `assets/`. |
| `content.py` | All the copy: the three pillars, audiences, industries, solutions and stories, taken from the client's messaging grid. |
| `assets/` | The official NTT DATA logo and ServiceNow partner badge, as supplied. The logo's empty margin is trimmed; nothing else is altered. |
| `build.py` | The page templates. Generates `index.html` from `content.py` and the parts in `src/`. |
| `src/` | Styles, the small script and the three illustrative panels. |
| `.github/workflows/deploy.yml` | Uploads `index.html` and `assets/` to the dev domain on every change to `main`. |

## Making a change

Edit `content.py` (words), `build.py` (page layouts) or the files in `src/` (styles), then:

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
