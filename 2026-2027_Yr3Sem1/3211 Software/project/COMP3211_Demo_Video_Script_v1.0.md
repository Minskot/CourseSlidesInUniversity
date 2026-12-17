# COMP3211 Demonstration Video Script (Deliverable 3.d)

> Maximum length is 4 minutes, MP4 format. This script runs to 3:40, leaving room for editing.
> Goal: show the most convincing features completely, rather than reciting every command.

## 1. Before Recording

| Item | Recommendation |
|---|---|
| Resolution | 1920×1080, terminal font 18–20pt so the text is legible after compression |
| Data directory | Use a separate directory so no real data appears on screen: `java -cp build/classes Main --workspace-dir demo-video` |
| Clean start | Run `cls` before recording so the session begins on an empty screen |
| Typing | Type each command by hand rather than pasting; viewers need to see what was typed |
| Privacy | No desktop icons, chat windows, or unrelated project paths in frame |
| Editing | Cut the thinking pauses between commands; keep the final cut under 4 minutes |

Build and launch first:

```powershell
cd "<directory containing comp3211-pim>"
./build.ps1
java -cp build/classes Main --workspace-dir demo-video
```

## 2. Shot List

### 0:00–0:15 Opening

**On screen**: empty terminal showing the startup prompt.

**Narration**:
> This is the COMP3211 command-line personal information manager. It stores four kinds of record, supports boolean search over their fields, and keeps separate workspaces apart.

### 0:15–0:55 Creating a workspace and four records

**Commands**:

```text
workspace create study
add task "Revise chapter 3" --deadline "20/11/2026 12:00" --name "Revision"
add event "Project meeting" --start "21/11/2026 14:00" --alarm "21/11/2026 13:30" --name "Meeting"
add contact "Chan Tai Man" --address "PolyU" --mobile "+852 0000 1111"
add text "Buy milk and eggs" --name "Shopping"
```

**Narration**:
> Every record gets a globally unique id. The fields are mutually exclusive by type: a task has a deadline, an event has a start time and an alarm, a contact only has an address and a mobile number.

**Why this shot**: the four `Created:` lines show the id sequence and the per-type field sets side by side.

### 0:55–1:30 Boolean search

**Commands**:

```text
search type = task
search deadline < "01/12/2026 00:00"
search type = task && !(deadline > "01/12/2026 00:00")
search (type = text || type = contact) && name contains "a"
search description contains "revise"
```

**Narration**:
> Conditions combine with not, and, and or, in that order of precedence, and parentheses override it. Text matching is case-insensitive; time fields support less than, greater than, and equals.

**Why this shot**: each command follows immediately from the previous result, so viewers see the result set narrowing.

### 1:30–1:55 The search scope rule

**Commands**:

```text
workspace create work
workspace switch work
add text "Another record" --name "Revision"
search name contains "Revision"
search (name contains "Revision")
```

**Narration**:
> Only a completely bare name-contains search spans every workspace, and cross-workspace hits are annotated with their origin. Add parentheses or any logical operator and the search drops back to the current workspace. It is an easy rule to miss and an important one.

**Why this shot**: the second result carries `workspace="study"` and the third does not; the contrast is the point.

### 1:55–2:20 Updates and failure atomicity

**Commands**:

```text
workspace switch study
update 1 --deadline "21/11/2026 18:00"
update 1 --deadline "31/02/2026 10:00"
print 1
update 1 --type "text"
```

**Narration**:
> An update validates first, builds a replacement object, and swaps it in. So when invalid input is rejected, not one field of the original record changes: that impossible deadline did not corrupt the data. The id and the type cannot be changed at all.

**Why this shot**: `print 1` still shows 21/11/2026 18:00, which is the most convincing single frame in the video.

### 2:20–2:45 Delete confirmation

**Commands**:

```text
delete name "Shopping"
N
print all
delete name "Shopping"
Y
print all
```

**Narration**:
> Before deleting, the system shows the target and asks for confirmation. Only a Y actually deletes; anything else cancels. That guard is deliberate.

### 2:45–3:15 Saving, exiting, and reloading

**Commands**:

```text
save
exit
```

**Then relaunch**:

```powershell
java -cp build/classes Main --workspace-dir demo-video
```

**Commands**:

```text
workspace switch study
print all
```

**Narration**:
> Saving is atomic: the new content goes to a temporary file that then replaces the old one, so an interrupted save cannot damage the existing file. After a restart every record is back, including the contact's leading plus sign.

### 3:15–3:35 Closing

**Command** (optional):

```text
help
```

**Narration**:
> The implementation uses only the Java standard library, and the model layer never touches the terminal, so it can be unit-tested on its own. Model line coverage is 98.35 percent.

**Final frame**: leave the `help` output on screen.

## 3. Recording Checklist

Run these in order without skipping:

```text
workspace create study
add task "Revise chapter 3" --deadline "20/11/2026 12:00" --name "Revision"
add event "Project meeting" --start "21/11/2026 14:00" --alarm "21/11/2026 13:30" --name "Meeting"
add contact "Chan Tai Man" --address "PolyU" --mobile "+852 0000 1111"
add text "Buy milk and eggs" --name "Shopping"
search type = task
search deadline < "01/12/2026 00:00"
search type = task && !(deadline > "01/12/2026 00:00")
search (type = text || type = contact) && name contains "a"
workspace create work
workspace switch work
add text "Another record" --name "Revision"
search name contains "Revision"
search (name contains "Revision")
workspace switch study
update 1 --deadline "21/11/2026 18:00"
update 1 --deadline "31/02/2026 10:00"
print 1
update 1 --type "text"
delete name "Shopping"
N
print all
delete name "Shopping"
Y
save
exit
```

After relaunching:

```text
workspace switch study
print all
help
```

## 4. Post-production Notes

1. **The cut must be under 4 minutes.** Going over is penalised, so drop a command rather than overrun.
2. Leave about half a second before each command so the input is readable, and pause about a second on the result.
3. Add captions, at least for the commands and the key conclusions, so the video still makes sense with the sound off.
4. Export settings: H.264, 1920×1080, 30 fps, 4–6 Mbps, and keep the file under 100 MB.
5. Rehearse the whole run once before recording, and delete the `demo-video` directory to start from a clean state.

## 5. If You Only Have Two Minutes

Cut the cross-workspace comparison (1:30–1:55) and the closing (3:15–3:35). Keep record creation, boolean search, failure atomicity, delete confirmation, and save-then-reload. Those five carry the most marks.
