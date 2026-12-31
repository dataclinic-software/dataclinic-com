"""Guides for dataclinic.com. Each: direct answer first, safe steps, what not to do, software steps, honest limits, FAQ."""
from config import *
from pages import pv_fig

HDD_DL = HDD["installer"]
LAB = (f'Data Clinic\'s own lab is in the UK (<a href="{CO_UK}/">dataclinic.co.uk</a>); elsewhere, '
       'choose a professional data recovery lab near you.')

STOP = ('<div class="callout warn"><b>Stop if the drive is physically failing.</b> Clicking, grinding or beeping, '
        'a drive Windows doesn\'t detect or shows as 0 MB, or one that keeps disconnecting has a hardware fault. '
        'Running any software on it can make things worse — <a href="/guides/is-my-hard-drive-failing/">read this first</a>.</div>')

SW_STEPS = """<ol class="numbered">
<li><b>Download and install</b> <a href="/hard-drive-recovery-software/">Data Clinic Recovery for Hard Drives</a> on a <i>different</i> drive from the one you're recovering.</li>
<li><b>Choose drive.</b> Connect the drive and choose it in the list. The software reads the drive's health report straight away; if the drive reports failure, it stops there (there's <a href="/hard-drive-recovery-software/#failing-drive">one NVMe SSD exception</a>).</li>
<li><b>Look for files.</b> {scan}</li>
<li><b>Pick files.</b> Browse the results with previews, folders and filters, and tick what you want. Every file shows whether it can really be recovered. Scanning and previewing are free.</li>
<li><b>Save files</b> to a different drive. This is the only step that needs a licence.</li>
</ol>"""

GUIDES = [
# ------------------------------------------------------------------ 1
dict(slug="recover-deleted-files-recycle-bin", product="hdd",
 title="How to Recover Files Deleted from the Recycle Bin (or with Shift+Delete)",
 h1="Recover files deleted from the Recycle Bin or with Shift+Delete",
 desc="Emptied the Recycle Bin or used Shift+Delete? What to check first, why to stop using the drive, and how to recover deleted files on Windows — including the honest limits.",
 answer="Emptying the Recycle Bin or pressing Shift+Delete doesn't wipe a file straight away on a hard drive: Windows marks the space as free, and the file stays there until something new is written over it. Stop using the drive, check the backups below, then scan the drive with recovery software from a different computer or drive. On an SSD, the honest answer is different — see the limits.",
 body=f"""
<h2>First: check the places Windows keeps copies</h2>
<ul>
<li><b>The Recycle Bin itself</b>, if you haven't emptied it: right-click the file and choose Restore.</li>
<li><b>OneDrive, Google Drive or Dropbox</b>: each has its own recycle bin or deleted-files view on the website, usually keeping files for 30 days or more.</li>
<li><b>File History or a backup drive</b>: right-click the folder the file was in and choose <i>Properties → Previous Versions</i>.</li>
</ul>

<h2>Then stop writing to the drive</h2>
<p>Every file you save, download or install could land on the space your deleted file still occupies. Don't install recovery software on that drive, and don't save recovered files back onto it.</p>
<div class="callout"><b>Was the file on your C: drive?</b> Recovery for Hard Drives never scans the drive Windows is running from — reading and writing to it all the time would put your files at risk. Shut the computer down, take the drive out and connect it to another Windows PC with a USB adapter, where it can be scanned safely. If that isn't practical, ask someone who can, or a professional. <a href="/guides/recover-deleted-files-hard-drive/">How to recover from your computer's own drive →</a></div>

<h2>Recover the files with Recovery for Hard Drives</h2>
{SW_STEPS.format(scan="Run a <b>quick scan</b>. It reads the drive's file tables and lists deleted files with their original names and folders — including files emptied from the Recycle Bin on NTFS, exFAT and FAT32 drives. If what you need isn't there, try a <b>deep scan</b> (under “Other ways”), which also finds files by their content.")}
<p>Not sure where to look? Turn on <b>Ask Rex AI</b> and type what you lost — <i>"the folder called Accounts 2025 I deleted yesterday"</i>. Rex proposes a plan, and nothing starts until you press Yes.</p>
<p>Already tried another program, such as Recuva, and found nothing? <a href="/guides/recuva-not-finding-files/">Why a scan comes back empty, and when a second tool can help →</a></p>

<h2>Honest limits</h2>
<ul>
<li><b>Overwritten files are gone.</b> If new data has been written over a deleted file, no software can bring it back. The software marks such files rather than pretending.</li>
<li><b>SSDs usually erase deleted files within minutes.</b> Most laptops now use SSDs, which clear deleted data themselves (TRIM). The software checks and marks those files “erased by the drive”. <a href="/guides/ssd-deleted-files-trim/">Why SSDs are different →</a></li>
<li><b>Recovered files carry today's date</b>, not their original date.</li>
</ul>
""",
 faq=[("Does Shift+Delete delete a file permanently?", "It skips the Recycle Bin, but on a hard drive the data stays where it was until it's overwritten, so it can often be recovered. On an SSD it's usually erased by the drive within minutes."),
      ("How long do I have to recover a deleted file?", "On a hard drive, until something overwrites it — which could be minutes on a busy system drive, or months on an external drive you don't use. Stop using the drive as soon as you notice."),
      ("Can I recover deleted files without software?", "Only from a copy: the Recycle Bin, a cloud service's deleted-files folder, File History or another backup. Once those are empty, you need recovery software."),
      ("Is the scan free?", "Yes. Scanning and previewing are free; a licence is needed only to save the recovered files.")]),
# ------------------------------------------------------------------ 2
dict(slug="recover-formatted-hard-drive", product="hdd", twin=CO_UK + "/recover-files-from-formatted-hard-drive/",
 title="How to Recover Files From a Formatted Hard Drive (and What Not to Do)",
 h1="Recover files from a formatted hard drive",
 desc="Formatted the wrong drive? A quick format leaves most data in place. What not to do, how quick and full formats differ, and how to get files back on Windows.",
 answer="A quick format only rebuilds the drive's file table; the files themselves usually stay on the drive until they're overwritten. Stop using the drive, don't copy anything onto it, and run a deep scan. A full format in Windows 10 or 11 writes zeros over the whole drive — after that, nothing is recoverable.",
 body=f"""
<h2>What not to do</h2>
<ul>
<li><b>Don't copy files back onto the drive</b> or start using it again — that overwrites the old data.</li>
<li><b>Don't format it again</b>, “just to be sure”, and don't run a full format.</li>
<li><b>Don't run disk repair tools</b> such as CHKDSK. They write to the drive.</li>
</ul>
{STOP}

<h2>Quick format or full format?</h2>
<p>Windows' <i>Quick Format</i> box is ticked by default. A quick format writes a new, empty file table and leaves the rest of the drive alone — which is why recovery usually works. A full format (unticking Quick Format) also writes zeros to every sector on Windows Vista and later; that data is gone for good.</p>
<p>The file system matters too:</p>
<ul>
<li><b>NTFS</b> (most Windows drives): a format clears the file table, so file names and folders can't come back. A deep scan finds files by their content and gives them numbered names such as <code>Rescued_0001.jpg</code>, in a folder called <code>[Found by content]</code>.</li>
<li><b>exFAT and FAT32</b> (many external drives and USB sticks): after a quick format, the old folder listings often survive. The deep scan finds them and brings many files back with their names, under <code>[Old folder listings]</code> — except files that sat in the drive's top folder.</li>
<li><b>SSDs</b>: a quick format erases the whole drive (TRIM). Formatted SSDs are usually not recoverable.</li>
</ul>

<h2>Recover the files</h2>
{SW_STEPS.format(scan="Choose <b>deep scan</b> (under “Other ways”). It reads the drive's file tables first — so anything they still list keeps its name — then reads the whole drive and recognises files by their content. On a large drive this takes hours; you can stop at any time and keep what's been found.")}
<p>Deep scan recognises dozens of formats — photos and camera raw, video, music, PDF and Office documents, Outlook PST, archives — and you can add signatures for your own file types.</p>

<h2>Honest limits</h2>
<ul>
<li>Anything copied onto the drive since the format has overwritten something.</li>
<li>Large videos are often stored in fragments; a deep scan may recover them incomplete. If a recovered video won't play, see <a href="/guides/repair-corrupted-mp4-video/">how to repair a corrupted MP4 or MOV</a>.</li>
<li>Files found only by content have no original names or folders.</li>
</ul>
<p>Tried Recuva or another free tool after the format and found little? <a href="/guides/recuva-not-finding-files/">Recuva not finding files →</a></p>
""",
 faq=[("Can a formatted hard drive be recovered?", "Usually, after a quick format, if nothing much has been written to it since. After a full format in Windows Vista or later, no — the data has been overwritten with zeros."),
      ("Why are my recovered files called Rescued_0001?", "On an NTFS drive, formatting clears the file table where names are kept. Files found by their content alone come back with numbered names."),
      ("I reinstalled Windows on the drive. Can I still recover files?", "Some, sometimes — but installing Windows writes many gigabytes, so a lot will have been overwritten. Take the drive out and scan it from another PC."),
      ("Does it work on a formatted SSD?", "Usually not. A quick format on an SSD tells the drive to erase everything, and it does.")]),
# ------------------------------------------------------------------ 3
dict(slug="drive-shows-raw", product="hdd", twin=CO_UK + "/raw-drive-recovery/",
 title="Drive Showing as RAW? How to Recover Your Files Without Formatting",
 h1="Drive showing as RAW? Get your files back without formatting",
 desc="Disk Management says your drive is RAW and Windows wants to format it. Why it happens, what not to do, and how to copy your files off safely.",
 answer="A drive shows as RAW when Windows can't recognise its file system — usually because the file system is damaged, the drive was unplugged mid-write, or it's formatted in a way Windows doesn't read (such as a Mac drive). The files are normally still there. Don't format it and don't run CHKDSK; scan it with recovery software and copy the files to another drive.",
 body=f"""
<h2>Why drives go RAW</h2>
<ul>
<li><b>Damaged file system</b> — often after the drive was unplugged without “Safely remove”, or a power cut.</li>
<li><b>A Mac-formatted drive</b> (APFS or HFS+) plugged into Windows. Windows shows it as RAW or unreadable — the drive is fine. <a href="/guides/read-mac-drive-on-windows/">Read a Mac drive on Windows →</a></li>
<li><b>A failing drive</b> that can't read its own file table. If it's slow, clicking, or disconnecting, that's the cause.</li>
</ul>
{STOP}

<h2>What not to do</h2>
<ul>
<li><b>Don't click “Format disk”</b> when Windows offers.</li>
<li><b>Don't run CHKDSK.</b> Windows may suggest it, and it sometimes “fixes” a damaged file system by discarding the parts it doesn't understand — including your files.</li>
<li><b>Don't initialise or repartition</b> the drive in Disk Management.</li>
</ul>

<h2>Recover the files</h2>
{SW_STEPS.format(scan="Start with the recommended scan. A <b>quick scan</b> can read file tables Windows has given up on — including Mac APFS, HFS+ and HFS — and lists files with their names and folders. If the file table is too damaged, a <b>deep scan</b> reads the whole drive and finds files by their content.")}
<p>Once your files are safely copied off, you can format the drive and use it again — if its health report is good.</p>

<h2>Honest limits</h2>
<ul><li>If the drive is RAW because it's failing, software is the wrong tool — the drive needs a lab. {LAB}</li>
<li>BitLocker-encrypted drives can look RAW too; Recovery for Hard Drives can't read BitLocker.</li></ul>
""",
 faq=[("Can I fix a RAW drive without losing data?", "Copy the files off first, with recovery software, then format the drive. Trying to “fix” it in place risks the files."),
      ("Will CHKDSK fix a RAW drive?", "Usually it reports that it can't run on RAW drives. When it does run on a damaged drive, it can delete what it can't make sense of — so don't use it before your files are safe."),
      ("My external drive shows RAW on Windows but works on a Mac.", "Then it's Mac-formatted. Windows can't read APFS or HFS+, but Recovery for Hard Drives can, and can copy the files onto a Windows drive.")]),
# ------------------------------------------------------------------ 4
dict(slug="you-need-to-format-the-disk", product="hdd",
 title="“You Need to Format the Disk Before You Can Use It” — Don't Click Format",
 h1="“You need to format the disk in drive E: before you can use it”",
 desc="Windows says you need to format the disk before you can use it. Click Cancel. Why it appears, and how to get your files off safely first.",
 answer="Click <b>Cancel</b>. This message means Windows can't read the drive's file system — not that the files are gone. Formatting would make recovery much harder. Work out which of the causes below applies, then copy the files off with recovery software before you format anything.",
 body=f"""
<h2>The usual causes</h2>
<ol>
<li><b>The drive was formatted on a Mac</b> (APFS or HFS+). Windows can't read it, so it offers to format it. Nothing is wrong with the drive. <a href="/guides/read-mac-drive-on-windows/">Read it on Windows →</a></li>
<li><b>The file system is damaged</b> — often after unplugging the drive while it was busy, or a power cut. The files are usually intact. <a href="/guides/drive-shows-raw/">RAW drive guide →</a></li>
<li><b>The drive is failing</b> and can't read its own file table. Look for the warning signs below.</li>
<li><b>It's encrypted</b> with BitLocker or another tool and hasn't been unlocked.</li>
</ol>
{STOP}

<h2>Get the files off safely</h2>
{SW_STEPS.format(scan="Run the recommended scan. The software reads file systems Windows can't — damaged NTFS, exFAT and FAT32, and Mac APFS, HFS+ and HFS — and shows files with their names. If the file table is badly damaged, use a <b>deep scan</b>.")}
<p>A USB stick that shows this message is usually a damaged file system too — that's exactly what the deep scan is for. But a stick that shows <b>0 MB</b> or keeps disconnecting has failed physically; software can't fix that.</p>

<h2>After your files are safe</h2>
<p>Once everything you need is copied to another drive, formatting the drive will make it usable again — if its health report is good. If the software reported warning signs, replace the drive instead.</p>
""",
 faq=[("If I click Format, are my files gone?", "A quick format makes recovery harder but often still possible — stop using the drive and run a deep scan. A full format overwrites everything."),
      ("Why does this happen to a drive that worked yesterday?", "Most often it was unplugged while Windows was writing to it, or it was used on a Mac. Sometimes it's the first sign of a failing drive."),
      ("Can CHKDSK fix it?", "It can make it worse. Get the files off first.")]),
# ------------------------------------------------------------------ 5
dict(slug="recover-deleted-files-external-hard-drive", product="hdd", twin=CO_UK + "/recover-deleted-files-from-external-hard-drive/",
 title="Deleted Files from an External Hard Drive? How to Get Them Back",
 h1="Recover deleted files from an external hard drive",
 desc="Deleted files from an external hard drive or USB drive? Where they might still be, why you should stop using the drive, and how to recover them on Windows.",
 answer="Files deleted from an external hard drive are usually still on it until they're overwritten — and external drives are often recoverable because they're used less than the main drive. Stop copying anything onto it, check its Recycle Bin, then scan it with recovery software.",
 body=f"""
<h2>Check the Recycle Bin first — it depends on the drive</h2>
<p>Windows treats external <b>hard drives</b> like internal ones: files deleted normally go to the Recycle Bin, so check there first. Files deleted from <b>USB memory sticks</b> skip the Recycle Bin and are deleted straight away. Either way, Shift+Delete skips it.</p>

<h2>Stop using the drive</h2>
<p>Don't save, copy or download anything onto it. Leave it unplugged until you're ready to scan, and save recovered files to a different drive.</p>
{STOP}

<h2>Recover the files</h2>
{SW_STEPS.format(scan="Run a <b>quick scan</b>: it lists deleted files the drive's file table still knows about, with their names and folders. If something's missing, a <b>deep scan</b> also searches the whole drive by file content. If the drive shows any warning signs, the software suggests <b>imaging it first</b> — copying it once to a file — so a weak drive isn't read over and over.")}

<p>Deleted the files from the computer's own drive instead? <a href="/guides/recover-deleted-files-hard-drive/">Recover deleted files from your computer's hard drive →</a></p>

<h2>External SSDs are different</h2>
<p>Portable SSDs often erase deleted files themselves within minutes (TRIM). The software checks every deleted file and marks those the drive has erased. <a href="/guides/ssd-deleted-files-trim/">More on SSDs →</a></p>

<h2>Honest limits</h2>
<ul><li>Overwritten files can't be recovered by anyone.</li>
<li>A drive that clicks, isn't detected or disconnects needs a lab. {LAB}</li></ul>
""",
 faq=[("Do files deleted from an external drive go to the Recycle Bin?", "From an external hard drive, usually yes. From a USB memory stick, no — they're deleted immediately."),
      ("Can I recover files from an external drive that was dropped?", "If it now clicks, isn't detected or makes unusual noises, don't use software — a dropped drive often has damaged heads. That's a lab job."),
      ("Does it work with Seagate, WD, Toshiba and other brands?", "Yes — the brand doesn't matter for deleted files. What matters is that the drive still works.")]),
# ------------------------------------------------------------------ 6
dict(slug="read-mac-drive-on-windows", product="hdd", twin=CO_UK + "/read-mac-drive-on-windows/",
 title="How to Read a Mac Drive on Windows 10/11 (APFS & HFS+)",
 h1="Read a Mac drive on Windows and copy your files off",
 desc="Windows says your Mac drive needs formatting? Don't. Read APFS and HFS+ (Mac OS Extended) drives on Windows 10/11 and copy your files off. Free scan and preview.",
 answer="Windows can't read drives formatted on a Mac (APFS, HFS+ or HFS), so it shows them as unreadable or asks you to format them — don't. The drive is fine. Recovery for Hard Drives reads Mac drives on Windows and copies the files onto a Windows drive, including files the Mac had deleted where an old copy of the file table survives.",
 body=f"""
<h2>Why Windows can't open it</h2>
<p>Macs use their own file systems: <b>APFS</b> on recent Macs and <b>HFS+</b> (“Mac OS Extended”) on older ones and many Time Machine drives. Windows has no built-in support for either, so it reports the drive as RAW or says you need to format it. <b>Click Cancel.</b></p>

<h2>Copy the files off on Windows</h2>
{SW_STEPS.format(scan="Run a <b>quick scan</b>. It reads APFS, HFS+ and HFS directly and lists every file still on the drive, with names and folders. Deleted Mac files come back with their names where an old copy of the file table survives (APFS and HFS+).")}
<p>Recovered files are saved to a Windows drive (NTFS or exFAT), ready to use straight away.</p>

<h2>Limits</h2>
<ul>
<li><b>FileVault-encrypted</b> volumes are identified but can't be read.</li>
<li>A few files Apple stores compressed may not come back; APFS <b>Fusion Drives</b> need a lab.</li>
<li>The software runs on Windows only — a Mac edition isn't available yet.</li>
</ul>
<p>If you only need to move files between a Mac and a PC in future, format a drive as <b>exFAT</b> — both systems read and write it.</p>
""",
 faq=[("Can Windows read a Mac hard drive?", "Not without extra software. Windows doesn't support APFS or HFS+."),
      ("Can I recover deleted files from a Mac drive on Windows?", "Often, yes: deleted Mac files come back with their names where an old copy of the file table survives (APFS and HFS+). If the Mac drive is an internal SSD, deleted files are usually erased by the drive itself."),
      ("Will it change anything on the Mac drive?", "No. It reads the drive strictly read-only and saves files to a different drive.")]),
# ------------------------------------------------------------------ 7
dict(slug="recover-formatted-usb-stick", product="hdd", twin=CO_UK + "/recover-formatted-usb-stick/",
 title="Formatted a USB Stick by Mistake? How to Recover Your Files",
 h1="Formatted a USB stick by mistake? How to get the files back",
 desc="Formatted the wrong USB flash drive? After a quick format most files are still there. How to recover them on Windows, and when a stick has failed for good.",
 answer="If you quick-formatted a USB stick, your files are usually still on it — and because most sticks use exFAT or FAT32, many can come back with their original names. Stop using the stick, don't copy anything onto it, and run a deep scan.",
 body=f"""
<h2>Why sticks are often recoverable</h2>
<p>A quick format writes a fresh, empty file table. On exFAT and FAT32 — how most USB sticks come — the old folder listings often survive, so the deep scan can bring many files back with their names, under <code>[Old folder listings]</code>. Files that sat in the stick's top folder come back without names.</p>

<h2>Recover the files</h2>
{SW_STEPS.format(scan="Choose <b>deep scan</b> (under “Other ways”). It reads the file table first, then the whole stick, finding old folder listings and recognising files by their content. Sticks have no health report, so the health check will say it's not available — that's normal.")}

<h2>When a stick has failed</h2>
<p>A stick that shows <b>0 MB</b>, isn't recognised, or keeps disconnecting has a hardware fault. Software can't fix that. A stick that Windows <i>asks to format</i> is different — that's usually a damaged file system, and exactly what the deep scan is for. <a href="/guides/you-need-to-format-the-disk/">Don't format it →</a></p>

<h2>Memory cards</h2>
<p>For SD and microSD cards from cameras and phones, use our free <a href="/memory-card-recovery-software/">memory card tool</a>.</p>
""",
 faq=[("Can you unformat a USB stick?", "Not in place — but you can recover the files from it onto another drive, which gets you the same result safely."),
      ("I formatted the stick and copied new files onto it.", "Some old files will be overwritten. Stop now and scan; what's left may still be recoverable."),
      ("Why does the health check say “not available”?", "USB sticks don't have a health report (SMART) the way hard drives do.")]),
# ------------------------------------------------------------------ 8
dict(slug="ssd-deleted-files-trim", product="hdd",
 title="Can Deleted Files Be Recovered From an SSD? The Honest Answer",
 h1="Can deleted files be recovered from an SSD?",
 desc="Why most SSDs erase deleted files within minutes (TRIM), when recovery is still possible, and how to check — the honest answer from a data recovery company.",
 answer="Usually not. Most SSDs use TRIM: when you delete a file, Windows tells the drive the space is free and the drive erases it, typically within minutes. A quick format on an SSD erases the whole drive the same way. What <i>can</i> often be recovered from an SSD is data lost another way — a damaged file system, a drive showing as RAW, or a partition that's gone missing.",
 body=f"""
<h2>What TRIM does</h2>
<p>An SSD can't simply overwrite old data; it has to erase blocks before reusing them. To keep the drive fast, Windows sends a <b>TRIM</b> command for deleted space, and the SSD clears it in the background. Once that happens, the deleted file is gone — for any software and any lab.</p>

<h2>When SSD recovery is possible</h2>
<ul>
<li><b>Damaged or RAW file systems</b> — the files weren't deleted, just made unreadable. <a href="/guides/drive-shows-raw/">RAW drive guide →</a></li>
<li><b>A lost or deleted partition</b> where the data area hasn't been trimmed.</li>
<li><b>Some external SSDs and older systems</b> where TRIM wasn't passed through. Many modern USB enclosures do pass it, so don't count on this.</li>
</ul>

<h2>Check, rather than guess</h2>
<p>Recovery for Hard Drives scans SSDs and checks each deleted file it finds. Files the drive has already erased are marked <b>“erased by the drive”</b>, so you can see what's genuinely recoverable before you pay — the scan and preview are free.</p>
<p>If the SSD is the one Windows runs from, take it out and connect it to another PC — the software never scans the running system drive. <a href="/guides/recover-deleted-files-hard-drive/">How to do that safely →</a></p>

<h2>Protect yourself next time</h2>
<p>Because SSD deletions are so final, a backup is the only reliable protection: File History or another backup tool, plus a cloud service with a deleted-files folder.</p>
""",
 faq=[("Does a lab have special tools to undo TRIM?", "No. Once an SSD has erased the blocks, the data no longer exists on the chips."),
      ("Is TRIM always on?", "On Windows 10 and 11 with an internal SSD, almost always. Some external enclosures and older systems don't pass it through."),
      ("Can I recover files from a formatted SSD?", "Usually not — a quick format on an SSD trims the whole drive.")]),
# ------------------------------------------------------------------ 9
dict(slug="recover-deleted-photos-sd-card", product="card",
 title="How to Recover Deleted Photos from an SD Card (Free Tool)",
 h1="Recover deleted or formatted photos from an SD card",
 desc="Deleted photos or formatted an SD or microSD card? Stop using the card, then recover photos and videos for free on Windows. What works, and what doesn't.",
 answer="Take the card out of the camera or phone straight away — every new photo can overwrite one you're trying to recover. Then connect it to a Windows PC with a card reader and scan it with the free Data Clinic Recovery for Memory Cards: a quick scan for deleted photos, a deep scan for a formatted card.",
 body=f"""
<h2>Do this first</h2>
<ul>
<li><b>Stop using the card.</b> Don't take more photos, and don't format it in the camera.</li>
<li><b>Use a card reader</b> on a Windows 10 or 11 PC. A phone or camera connected by cable often can't be scanned directly.</li>
</ul>

<h2>Recover the photos — free</h2>
<ol class="numbered">
<li><b>Download</b> the free <a href="/memory-card-recovery-software/">Data Clinic Recovery for Memory Cards</a> and install it on your PC (not on the card).</li>
<li><b>Connect the card.</b> Only removable cards appear — your PC's own drives are never touched.</li>
<li><b>Quick scan</b> for recently deleted files. It finds any type of file the card's file table still lists, with original names and folders.</li>
<li><b>Deep scan</b> if the card was formatted or the quick scan comes up short. It recognises 17 formats: JPEG, PNG, GIF, TIFF, HEIC, Canon CR2/CR3, Nikon NEF, Sony ARW, DNG, MP4, MOV, AVI, MP3, WAV, PDF and Word.</li>
<li><b>Save</b> the photos to your PC — never back onto the card.</li>
</ol>
<p>Every photo the deep scan finds is checked all the way through. Damaged photos are marked as damaged and shown as they'll actually be saved, so you know what you're getting.</p>

<h2>Honest limits</h2>
<ul>
<li>Photos that have been overwritten can't be recovered.</li>
<li>Deep-scan results come back without their original file names.</li>
<li>Videos stored in fragments can come back incomplete. A recovered video that won't play may still be repairable — <a href="/guides/repair-corrupted-mp4-video/">repair a corrupted MP4 or MOV →</a></li>
<li>A recovered photo that opens half grey, or won't open, may also be repairable — <a href="/guides/jpeg-photo-wont-open/">repair a JPEG that won't open →</a></li>
<li>A recovered camera RAW file (CR2, NEF, ARW, DNG) that won't open? <a href="/guides/raw-photo-wont-open/">Rescue the picture inside it →</a></li>
<li>Lots of recovered photos or videos that won't open? <a href="/guides/recovered-photos-wont-open/">Why recovered files come back broken, and what can be fixed →</a></li>
<li>A card that shows <b>0 MB</b>, isn't recognised or gives constant errors has failed physically — no software can fix that. If many recovered photos are damaged, the card itself may be failing; stop using it.</li>
</ul>
<p>Camera raw formats not in the list above, or a card in a USB card reader with other file types? <a href="/hard-drive-recovery-software/">Recovery for Hard Drives</a> can also scan a card in a reader and recognises many more formats.</p>
""",
 faq=[("Can I recover photos after formatting an SD card?", "Often, yes, if you haven't taken new photos since. Run a deep scan."),
      ("Is the memory card software really free?", "Yes — no trial, no registration and no upsell inside the app."),
      ("Can I recover photos from my phone's internal storage?", "Not with this software — it works on removable SD and microSD cards. Phone internal storage is encrypted and needs different methods."),
      ("Does it work on a Mac?", "Not yet — it runs on Windows 10 and 11.")]),
# ------------------------------------------------------------------ 10
dict(slug="is-my-hard-drive-failing", product="hdd",
 title="Is My Hard Drive Failing? The Signs, and When to Stop",
 h1="Is my hard drive failing? The signs, and when to stop",
 desc="Clicking, slow, freezing or not detected? The signs of a failing hard drive, what SMART warnings mean, and why you should stop before running recovery software.",
 answer="Clicking, grinding or beeping noises, a drive that isn't detected or shows 0 MB, one that keeps disconnecting, or a health (SMART) report that says failing are signs of a physical fault. Stop using the drive: every hour it runs can make recovery harder, and no software can repair hardware. Slowness and occasional read errors are early warnings — copy your data off once, carefully, and replace the drive.",
 body=f"""
<h2>Signs of a physical fault — stop now</h2>
<ul>
<li><b>Clicking, grinding, scraping or beeping.</b> Often failing heads or a seized motor. Repeated power-ons can scratch the platters.</li>
<li><b>Not detected</b> by the computer, or detected with the wrong size or <b>0 MB</b>.</li>
<li><b>Keeps disconnecting</b> or makes Windows freeze when plugged in.</li>
<li><b>A SMART report that says failing.</b></li>
</ul>
<p>These need a professional data recovery lab, which can image the drive with hardware built for failing drives. {LAB}</p>

<h2>Early warnings — act carefully</h2>
<ul>
<li>The drive has become very slow, or copying stalls on some files.</li>
<li>Occasional read errors, or files that won't open.</li>
<li>SMART shows a caution, such as reallocated or pending sectors.</li>
</ul>
<p>Back up anything important <b>once</b>, then replace the drive. If the data isn't backed up anywhere else, read the drive as few times as possible.</p>
<p>To read a drive's SMART report in plain words, use our free <a href="/drive-health-check/">Drive Health Check</a>: it checks every drive in the PC, gives each one a verdict (Healthy, Back it up now, Stop using it, or Can't read the health report) and never writes to any drive.</p>

<h2>How Recovery for Hard Drives handles this</h2>
<ul>
<li>It reads the drive's own health report when you choose it, before anything is scanned, and <b>refuses to scan a drive that reports failure</b> (there's <a href="/hard-drive-recovery-software/#failing-drive">one NVMe SSD exception</a>).</li>
<li>If a drive shows warning signs, it recommends <b>imaging it first</b>: one careful read into an image file on another drive, so every scan works from the copy. Unreadable areas are mapped, interrupted images resume, and imaging is free.</li>
<li>If the drive reports 0 MB, returns read errors or disconnects on its own, the software says so and tells you to stop using the drive.</li>
</ul>

<h2>What not to do</h2>
<ul>
<li>Don't put the drive in the freezer, tap it, or open it — opening a drive outside a clean room ruins it.</li>
<li>Don't run CHKDSK or “repair” tools on a failing drive.</li>
<li>Don't keep trying different recovery programs; each scan works the failing hardware. <a href="/guides/recuva-not-finding-files/">When a second tool is worth it, and when it isn't →</a></li>
</ul>
""",
 faq=[("Can software fix a clicking hard drive?", "No. Clicking is almost always a mechanical fault. Software makes the drive work harder; a lab replaces or works around the failed parts."),
      ("What is SMART?", "Self-Monitoring, Analysis and Reporting Technology — a health report most hard drives and SSDs keep about themselves. Recovery for Hard Drives reads it before scanning. Some USB cases don't pass it through, and USB sticks don't have one."),
      ("My drive is just slow. Is it failing?", "Possibly. Check its SMART report; if it shows reallocated or pending sectors, copy your data off once and replace the drive."),
      ("Should I try recovery software on a failing drive?", "Not if it reports failure, clicks, or isn't detected. If it only shows early warnings, image it once and recover from the image.")]),
# ------------------------------------------------------------------ 11
dict(slug="recuva-not-finding-files", product="hdd", twin=CO_UK + "/recuva-alternative/", published="2026-11-26",
 title="Recuva Not Finding Your Files? Why It Happens and What to Try Next",
 h1="Recuva not finding your files? Why, and what to try next",
 desc="Recuva found nothing, or the files won't open? The usual reasons, which ones another tool can fix and which no software can, and how to get a safe second opinion for free.",
 answer="When Recuva comes back empty, the reason usually matters more than the program. Files that have been overwritten, or deleted from an SSD, are gone and no other tool can change that. But if you only ran the normal scan, filtered by file type, or the drive was formatted, shows as RAW or came from a Mac, a deep scan or a tool that reads the drive differently can often find more. Stop writing to the drive first — and if it clicks, stalls or disconnects, stop altogether.",
 body=f"""
<h2>Do this first</h2>
<ul>
<li><b>Stop writing to the drive.</b> Don't install anything on it, save to it, or keep using it. Each write can land on the files you want.</li>
<li><b>Listen to it.</b> Clicking, beeping, a scan that crawls or freezes at the same point, or a drive that drops out of Windows are signs of a physical fault.</li>
</ul>
{STOP}

<h2>Why Recuva finds nothing — and whether anything else can</h2>
<p>Match what happened to the closest cause. Some are worth a second try; some aren't, and it's better to know that before you pay for anything.</p>
<div style="overflow-x:auto"><table class="tbl">
<thead><tr><th>Likely cause</th><th>What's going on</th><th>Can another tool help?</th></tr></thead>
<tbody>
<tr><td>Only the normal scan was run</td><td>A normal scan reads the drive's file table. Recuva's own help says that if it didn't find your files, you can turn on <b>Deep Scan</b> in the Options dialog, which "will take much longer (possibly, hours)" (<a href="https://support.ccleaner.com/articles/en_US/Master_Article/using-recuva-s-advanced-mode" rel="nofollow noopener" target="_blank">CCleaner support</a>).</td><td>Try Recuva's Deep Scan first, once, on a healthy drive.</td></tr>
<tr><td>The search was narrowed</td><td>Recuva's wizard and advanced mode let you pick a file type, a file name and a drive. A wrong guess — "Pictures" when the file was a PDF, or the wrong drive letter — hides what you want.</td><td>Rerun with all files and the right drive.</td></tr>
<tr><td>The drive is an SSD</td><td>Most SSDs erase deleted files themselves within minutes (TRIM). <a href="/guides/ssd-deleted-files-trim/">Why SSDs are different →</a></td><td>Usually not. The data no longer exists.</td></tr>
<tr><td>The files were overwritten</td><td>Windows has reused the space for something new.</td><td>No — not any software, and not a lab.</td></tr>
<tr><td>The drive was formatted</td><td>The format replaced the file table, so the old list of files has gone. <a href="/guides/recover-formatted-hard-drive/">Formatted drive guide →</a></td><td>Often, with a deep scan that recognises files by their content.</td></tr>
<tr><td>Windows says the drive is RAW or needs formatting</td><td>The file system can't be read, often after the drive was unplugged mid-write. <a href="/guides/drive-shows-raw/">RAW drive guide →</a></td><td>Often, on a healthy drive. Don't format it.</td></tr>
<tr><td>The drive came from a Mac</td><td>It's formatted APFS or HFS+, which Windows can't read. <a href="/guides/read-mac-drive-on-windows/">Mac drive on Windows →</a></td><td>Yes, with a tool that reads Mac file systems.</td></tr>
<tr><td>The drive isn't listed, shows 0 bytes, or the scan stalls</td><td>A fault in the drive itself.</td><td>No. Stop — this needs a lab.</td></tr>
</tbody></table></div>
<p>Files that won't open after recovery were usually partly overwritten, stored in fragments, or read from a drive that is starting to fail. Recuva colours each result — "green for excellent, orange for acceptable, and red for unlikely" — and doesn't show previews for images it likely can't recover (<a href="https://support.ccleaner.com/articles/en_US/Master_Article/using-recuva-s-advanced-mode" rel="nofollow noopener" target="_blank">CCleaner support</a>). Red results rarely improve in another program.</p>

<h2>What not to do</h2>
<ul>
<li><b>Don't install the next tool on the same drive</b>, or save recovered files back onto it.</li>
<li><b>Don't run scan after scan with different programs</b> on a drive that is slow, noisy or disconnecting. Each pass works failing hardware harder.</li>
<li><b>Don't format the drive or run CHKDSK</b> to “fix” it first. Both write to it.</li>
</ul>

<h2>A free second opinion with Recovery for Hard Drives</h2>
<p>If the cause is one that another tool can help with — a formatted, RAW or Mac drive, or a deep scan that came up short — <a href="/hard-drive-recovery-software/">Data Clinic Recovery for Hard Drives</a> reads the drive a different way, and scanning and previewing are free, so you can see what it finds before you pay anything.</p>
<div class="hcshots">
<figure><img src="/img/hdd-01-drive-picker.jpg" alt="The drive picker lists only drives that can safely be read" width="925" height="511" loading="lazy"><figcaption>Choose drive: the drive Windows runs from never appears, and the health report is read before anything is scanned.</figcaption></figure>
<figure><img src="/img/hdd-02-results-screen.jpg" alt="Scan results with previews, folders and filters" width="1400" height="724" loading="lazy"><figcaption>Pick files: previews, folders and filters, and every file shows whether it can really be recovered.</figcaption></figure>
</div>
{SW_STEPS.format(scan="Start with the recommended scan. A <b>quick scan</b> reads the file tables of NTFS, exFAT and FAT32 drives — and Mac APFS, HFS+ and HFS — and lists files with their names and folders. If that isn't enough, a <b>deep scan</b> (under “Other ways”) reads the file tables first, then the whole drive, recognising photos, video, music, PDF and Office documents, Outlook files and archives by their content. If the drive shows warning signs, the software recommends <b>imaging it first</b>, so it is read only once.")}
<p>Not sure which scan to use? Turn on <b>Ask Rex AI</b> and describe what you lost. Rex proposes a plan and nothing starts until you press Yes. Licences to save files start at £39.99 for 28 days, with no renewal — <a href="/pricing/">see prices</a>.</p>

<h2>Honest limits</h2>
<ul>
<li>No software, ours included, brings back overwritten files or files an SSD has erased. The software marks these rather than pretending.</li>
<li>It never scans the drive Windows is running from. If the file was on your C: drive, take the drive out and connect it to another Windows PC.</li>
<li>It can't read BitLocker-encrypted drives. Files found only by content come back with numbered names, not their originals.</li>
<li>If the drive clicks, isn't detected or is physically damaged, stop — use a data recovery lab. {LAB}</li>
</ul>
<p>If Recuva has already found your files and they open properly, you're done: save them to another drive and there is nothing more to buy.</p>
""",
 faq=[("Why does Recuva say it found no files?", "Usually because the files were overwritten, the drive is an SSD that has erased them, the scan was limited to one file type or the wrong drive, or the drive was formatted, is RAW or came from a Mac. Only the last few are worth another try."),
      ("Should I turn on Recuva's Deep Scan?", "Yes, once, if the drive is healthy and the normal scan came up short. Recuva's help says it is set in the Options dialog and can take hours. Don't run it on a drive that clicks or keeps disconnecting."),
      ("What do Recuva's green, orange and red dots mean?", "Recuva's help describes them as excellent, acceptable and unlikely chances of recovery. Red files have usually been at least partly overwritten, and another program is unlikely to do better."),
      ("Can another program find files Recuva missed?", "Sometimes — mainly on formatted, RAW or Mac-formatted drives, where a different scan method or file system support makes the difference. Never for overwritten files or files an SSD has erased. With Recovery for Hard Drives the scan and preview are free, so you can check before you pay."),
      ("Recuva recovered my files but they won't open. Why?", "They were probably partly overwritten, stored in fragments, or read from a drive that is starting to fail. If the drive has been slow or noisy, stop using it and read the signs of a failing drive."),
      ("Is Recovery for Hard Drives free?", "Scanning and previewing are free. Saving recovered files needs a licence, from £39.99 for 28 days. It runs on Windows 10 and 11, 64-bit.")]),
# ------------------------------------------------------------------ 12
dict(slug="repair-corrupted-mp4-video", product="repair", published="2026-12-03",
 title="Repair a Corrupted MP4 or MOV Video That Won't Play (After a Power Loss)",
 h1="Repair a corrupted MP4 or MOV video that won't play",
 desc="Camera, phone, dashcam or drone lost power while recording and the video won't play? Why it happens, what not to do, and how to rebuild MP4/MOV video and sound on Windows.",
 answer="When a camera, phone, dashcam or drone loses power — or the card is pulled out — while recording, the video's <b>index</b> (the list of where every frame is) never gets written. The picture and sound are usually still in the file, but no player can find them, so it won't open. Make a copy, keep the original safe, and rebuild the index using a good video from the same device, recorded at the same resolution and frame rate. A few seconds of reference video is enough.",
 body=f"""
<h2>Which problem do you have?</h2>
<div style="overflow-x:auto"><table class="tbl">
<thead><tr><th>What you see</th><th>Likely cause</th><th>What to do</th></tr></thead>
<tbody>
<tr><td>The file is a normal size (often hundreds of MB) but won't open in any player</td><td>Recording stopped suddenly — battery died, power cut, card removed — so the index was never written</td><td>Repair it with a reference video (below)</td></tr>
<tr><td>It plays, then stops early or freezes at the same point</td><td>The file was cut short, often during copying or recovery</td><td>The part that's there can be kept; the missing end can't be brought back</td></tr>
<tr><td>The file is 0 KB, or missing altogether</td><td>Nothing was saved, or the file was deleted</td><td>Nothing to repair — try to <a href="#deleted">recover it first</a></td></tr>
<tr><td>The card or drive isn't detected, shows 0 MB or keeps disconnecting</td><td>A hardware fault in the card or drive</td><td>Stop — see the box below</td></tr>
</tbody></table></div>

<h2>Do this first</h2>
<ul>
<li><b>Copy the broken video to your PC</b> and keep the original card or folder as it is. Work on copies only.</li>
<li><b>Stop recording on that card.</b> New footage can overwrite what's left of anything else you need from it.</li>
<li><b>Find a reference video</b>: a good, playable video from the <i>same</i> camera, phone, dashcam or drone, recorded at the <i>same resolution and frame rate</i>. A few seconds is enough. If you don't have one, record a short clip now with the same settings.</li>
</ul>
<div class="callout warn"><b>Stop if the card or drive is physically failing.</b> A memory card, USB stick or drive that isn't recognised, shows 0 MB, gives constant errors or keeps disconnecting has a hardware fault, and no software can fix it. Stop using it — use a data recovery lab. {LAB}</div>

<h2>What not to do</h2>
<ul>
<li><b>Don't format the card in the camera</b> “to fix it” before every file you need is copied off.</li>
<li><b>Don't rename the file</b> to another extension, or convert it to another format, hoping it will play. It's the missing index that stops it, not the name or the player.</li>
<li><b>Don't edit or overwrite the original.</b> Every repair attempt should start from an untouched copy.</li>
<li><b>Think twice before uploading private footage</b> to a website to be repaired. With software on your own PC, the video never leaves it.</li>
</ul>

<h2>Rebuild the video with Photo &amp; Video Repair</h2>
<p><a href="/photo-video-repair/">Data Clinic Photo &amp; Video Repair</a> rebuilds MP4 and MOV videos (H.264 and HEVC) recorded when the power was lost — picture and sound. Checking the file and previewing the repair are free.</p>
<ol class="numbered">
<li><b>Download and install</b> Photo &amp; Video Repair on a Windows 10 or 11 PC. It doesn't need administrator rights.</li>
<li><b>Add the broken video</b> — or a whole folder, or drag files onto the window. Each file gets a plain verdict: <i>Opens fine</i>, <i>Can be repaired</i>, <i>Needs a reference file</i> or <i>Can't be repaired</i>.</li>
<li><b>Add the reference video</b> when it asks. A video recorded when the power was lost will say it needs one.</li>
<li><b>Preview the result.</b> It rebuilds the index frame by frame and tells you the length, number of frames and resolution, so you can see what you're getting before you save.</li>
<li><b>Save the repaired copy.</b> It's saved as a new file with “(repaired)” in the name; your original is never changed. Saving needs a Data Clinic licence key — the same key as Recovery for Hard Drives. <a href="/pricing/">See the licences</a>.</li>
</ol>
<div class="hcshots">
{pv_fig("pvr-06-video-power-cut-needs-a-good-video", "<b>Power cut while recording.</b> The index is missing, so it asks for a good video from the same camera.")}
{pv_fig("pvr-07-video-rebuilt-picture-and-sound", "<b>Rebuilt.</b> 134 frames, picture and sound, previewed before saving.")}
</div>

<h2>If the result isn't right</h2>
<ul>
<li><b>The picture looks scrambled:</b> the reference video was recorded with different settings. Try another reference from the same device, at the same resolution and frame rate.</li>
<li><b>A short click in the sound</b> where the recording was cut off is normal.</li>
<li><b>No sound:</b> if the sound couldn't be rebuilt, the program tells you before you save, rather than saying “fixed”.</li>
</ul>

<h2 id="deleted">If the video was deleted, or the card was formatted</h2>
<p>Photo &amp; Video Repair repairs files you already have — it doesn't find deleted ones. Recover the video first, then repair it if it won't play:</p>
<ul>
<li><b>SD or microSD card</b> (cameras, dashcams, drones, action cameras): the free <a href="/memory-card-recovery-software/">Recovery for Memory Cards</a>. <a href="/guides/recover-deleted-photos-sd-card/">Card recovery guide →</a></li>
<li><b>Hard drive, SSD or USB stick:</b> <a href="/hard-drive-recovery-software/">Recovery for Hard Drives</a>. <a href="/guides/recover-formatted-usb-stick/">Formatted USB stick guide →</a></li>
</ul>
<p>Large videos are often stored in pieces, so a deep scan can bring them back incomplete. That missing footage can't be repaired back in. <a href="/guides/recovered-photos-wont-open/">Why recovered photos and videos come back broken →</a></p>

<h2>Honest limits</h2>
<ul>
<li><b>Footage that was never written, or has been overwritten, is gone</b> — with this or any other program.</li>
<li>A video that was simply cut short plays up to where it stops; the rest can't be added back.</li>
<li>You need a reference video from the same device at the same settings. Without one, a power-cut video can't be rebuilt.</li>
<li>If a file can't be repaired, the program says so and suggests a professional data recovery lab.</li>
<li>It runs on Windows 10 and 11, 64-bit. Copy videos off a phone or Mac to a Windows PC first.</li>
</ul>
<p>Photos that won't open either? The same program repairs JPEG photos and rescues pictures from damaged camera RAW files. <a href="/guides/jpeg-photo-wont-open/">Repair a JPEG that won't open →</a> · <a href="/guides/raw-photo-wont-open/">Rescue a RAW photo that won't open →</a></p>
""",
 faq=[("Why won't my MP4 play after the battery died?", "An MP4 or MOV file keeps its index — the list of where every frame is — and the camera or phone writes it when recording stops normally. If the power goes first, the index is never written, so players can't open the file even though the picture and sound are usually still there."),
      ("Can a corrupted MP4 be repaired without a reference video?", "Not when the index is missing after a power loss: the reference video, from the same device at the same resolution and frame rate, tells the program how the footage was recorded. A video that was only cut short plays up to where it stops."),
      ("Does it work on dashcam, drone, action camera and phone videos?", "It works on MP4 and MOV files using H.264 or HEVC, which most of these devices record. What matters is having a good video from the same device at the same settings to use as the reference."),
      ("Will repairing change my original video?", "No. The repaired video is saved as a new file with “(repaired)” in the name, and the original is never changed."),
      ("Is it free?", "Checking the video and previewing the repair are free. Saving the repaired copy needs a Data Clinic licence key — the same key as Recovery for Hard Drives, so one key works for both."),
      ("The repaired video looks scrambled. What now?", "The reference video was recorded with different settings. Use another reference from the same device, recorded at the same resolution and frame rate.")]),
dict(slug="jpeg-photo-wont-open", product="repair", twin=CO_UK + "/repair-corrupted-jpeg-photos/", published="2026-12-10",
 title="JPEG Photo Won't Open or Shows Half Grey? How to Repair It",
 h1="JPEG photo won't open, or opens half grey? How to repair it",
 desc="A photo that's half grey, won't open, or is refused by your phone or printer? Why JPEGs break after recovery or a removed card, what not to do, and how to repair them on Windows.",
 answer="A JPEG that opens <b>half grey</b> was cut short: the end of the file is missing, usually after a recovery or because a card was removed while copying. The intact part can be kept and the file closed properly so it opens everywhere — but the grey part can't be brought back. A JPEG that <b>won't open at all</b> usually has a damaged start, the part that tells a viewer how to read it; the picture data after it is often still fine, and it can be given a new start using a good photo from the same camera. Work on a copy, never the original.",
 body=f"""
<h2>Which problem do you have?</h2>
<div style="overflow-x:auto"><table class="tbl">
<thead><tr><th>What you see</th><th>Likely cause</th><th>What can be done</th></tr></thead>
<tbody>
<tr><td>The top of the photo is fine, the rest is grey</td><td>The file was cut short — often after a recovery, or a card removed while copying</td><td>Keep the intact part and close the file properly. The grey part is gone.</td></tr>
<tr><td>Windows shows part of it, but your phone, editor or printing service refuses it</td><td>Same: the end of the file is missing</td><td>The repaired copy opens everywhere, and looks the same as before</td></tr>
<tr><td>No program can open it at all, but the file is a normal size</td><td>The start of the file is damaged</td><td>Give it a new start, using a good photo from the same camera</td></tr>
<tr><td>A camera RAW file (CR2, NEF, ARW, DNG) won't open</td><td>Too little of the RAW picture data is readable</td><td>Rescue the smaller complete copy the camera stored inside the file</td></tr>
<tr><td>The file is 0 KB, or missing</td><td>Nothing was saved, or the photo was deleted</td><td>Nothing to repair — <a href="#deleted">recover it first</a></td></tr>
</tbody></table></div>

<h2>Do this first</h2>
<ul>
<li><b>Copy the broken photos to your PC</b> and keep the originals as they are. Work on copies only.</li>
<li><b>Stop taking pictures on that card.</b> New photos can overwrite anything else you still need from it.</li>
<li><b>Find a reference photo</b> if a photo won't open at all: a good photo taken with the <i>same camera</i>, at the <i>same size and quality settings</i> — ideally on the same day. Photos that are only half grey don't need one.</li>
</ul>
<div class="callout warn"><b>Stop if the card or drive is physically failing.</b> A memory card, USB stick or drive that isn't recognised, shows 0 MB, gives constant errors or keeps disconnecting has a hardware fault, and no software can fix it. If lots of photos from the same card come out grey or broken, the card itself may be failing — stop using it and use a data recovery lab. {LAB}</div>

<h2>What not to do</h2>
<ul>
<li><b>Don't rename the file</b> to .png or another extension, or “convert” it, hoping it will open. It's the damage inside the file that stops it, not the name.</li>
<li><b>Don't open and re-save the half-grey photo</b> in an editor over the original. Keep the original untouched in case you want to try again.</li>
<li><b>Don't format the card</b> or let the camera “repair” it before every file you need is copied off.</li>
<li><b>Think twice before uploading private photos</b> to a website to be repaired. With software on your own PC, they never leave it.</li>
</ul>

<h2>Repair the photo with Photo &amp; Video Repair</h2>
<p><a href="/photo-video-repair/">Data Clinic Photo &amp; Video Repair</a> repairs damaged JPEG photos and rescues pictures from damaged camera RAW files. Checking the files and previewing the repairs are free.</p>
<ol class="numbered">
<li><b>Download and install</b> Photo &amp; Video Repair on a Windows 10 or 11 PC. It doesn't need administrator rights.</li>
<li><b>Add the broken photos</b> — one, a whole folder, or drag them onto the window. Each file gets a plain verdict: <i>Opens fine</i>, <i>Can be repaired</i>, <i>Needs a reference file</i> or <i>Can't be repaired</i>. It tells you in plain words what's wrong: cut short, damaged part-way through, or damaged at the start.</li>
<li><b>Add a reference photo</b> if it asks for one. Only photos with a damaged start need it.</li>
<li><b>Preview the repair.</b> You see the repaired photo before you save it, and for a cut-short photo it tells you roughly how much survives.</li>
<li><b>Save the repaired copies</b> — one or all of them. They're saved as new files with “(repaired)” in the name; your originals are never changed. Saving needs a Data Clinic licence key — the same key as Recovery for Hard Drives. <a href="/pricing/">See the licences</a>.</li>
</ol>
<div class="hcshots">
{pv_fig("pvr-02-photo-cut-short-verdict", "<b>Half grey: cut short.</b> About 73% of this photo survives. The repaired copy opens in every program, phone and printing service; the grey part is gone for good.")}
{pv_fig("pvr-03-photo-wont-open-needs-a-good-photo", "<b>Won&rsquo;t open at all: damaged start.</b> It asks for a good photo from the same camera.")}
{pv_fig("pvr-04-photo-repaired-with-a-good-photo", "<b>Before and after.</b> Windows couldn&rsquo;t show this photo at all; with a new start, the picture is back.")}
{pv_fig("pvr-05-raw-camera-copy-rescued", "<b>RAW rescue.</b> The 800 &times; 600 copy the camera stored inside a CR2 file, saved as a new photo.")}
</div>

<h2>Camera RAW files</h2>
<p>Cameras store a smaller, complete JPEG copy inside each RAW file (CR2, NEF, ARW, DNG). When too little of a RAW file's own picture data can be read, Photo &amp; Video Repair rescues that copy and saves it as a new photo, and tells you its size before you save. It's smaller than the full RAW image, but it's the whole picture. The same works for a JPEG that can't be repaired but still holds its own preview. <a href="/guides/raw-photo-wont-open/">More on RAW files that won't open →</a></p>

<h2 id="deleted">If the photos were deleted, or the card was formatted</h2>
<p>Photo &amp; Video Repair repairs files you already have — it doesn't find deleted ones. Recover the photos first, then repair any that open broken:</p>
<ul>
<li><b>SD or microSD card:</b> the free <a href="/memory-card-recovery-software/">Recovery for Memory Cards</a>. <a href="/guides/recover-deleted-photos-sd-card/">Card recovery guide →</a></li>
<li><b>Hard drive, SSD or USB stick:</b> <a href="/hard-drive-recovery-software/">Recovery for Hard Drives</a>. <a href="/guides/recover-formatted-usb-stick/">Formatted USB stick guide →</a></li>
</ul>
<p>Recovery programs that find photos by their content can bring back photos that are incomplete, because part of the photo was overwritten or stored elsewhere on the card. Those are the half-grey photos this guide is about. <a href="/guides/recovered-photos-wont-open/">More on recovered photos and videos that won't open →</a></p>

<h2>Honest limits</h2>
<ul>
<li><b>The grey part of a cut-short photo can't be brought back</b> — that picture data was never saved, or has been overwritten. The repair keeps what's there and makes the file open everywhere.</li>
<li>A photo whose start is damaged needs a reference photo from the same camera at the same settings. Without one, it can't be given a new start.</li>
<li>A rescued RAW copy is smaller than the full RAW image.</li>
<li>If a file can't be repaired, the program says so and suggests a professional data recovery lab.</li>
<li>It runs on Windows 10 and 11, 64-bit. Copy photos off a phone or Mac to a Windows PC first.</li>
</ul>
<p>Video won't play either? The same program rebuilds MP4 and MOV videos cut off by a power loss. <a href="/guides/repair-corrupted-mp4-video/">Repair a corrupted MP4 or MOV →</a></p>
""",
 faq=[("Why is half my photo grey?", "The photo was cut short — the end of the file is missing, often after a recovery or when a card was removed while copying. Viewers draw the missing part as grey. The repair keeps every intact part and closes the file properly so it opens everywhere, and tells you roughly how much survives. The grey part can't be brought back."),
      ("Can a JPEG that won't open at all be repaired?", "Often, if the damage is at the start of the file and the picture data after it is fine. Add a reference photo — a good photo taken with the same camera, at the same size and quality settings, ideally on the same day — and the repair gives the photo a new start while keeping its own picture data."),
      ("Why does my phone or printing service refuse a photo that opens on my PC?", "Windows may show part of a cut-short photo, but many phones, editors and printing services refuse a file that isn't closed properly. The repaired copy is closed properly, so it opens everywhere."),
      ("Can it repair RAW files (CR2, NEF, ARW, DNG)?", "When too little of a RAW file's own picture data is readable, it rescues the smaller complete copy the camera stored inside the file and saves it as a new photo. It tells you the size of that copy before you save."),
      ("Will repairing change my original photos?", "No. Repaired copies are saved as new files with “(repaired)” in the name, and the originals are never changed."),
      ("Is it free?", "Checking your photos and previewing the repairs are free. Saving repaired copies needs a Data Clinic licence key — the same key as Recovery for Hard Drives, so one key works for both.")]),
dict(slug="raw-photo-wont-open", product="repair", published="2026-12-17",
 title="RAW Photo Won't Open? Rescue a Corrupted CR2, NEF or ARW File",
 h1="RAW photo won't open? What you can still rescue from a corrupted CR2, NEF or ARW file",
 desc="A camera RAW file (CR2, NEF, ARW, DNG) won't open or shows as corrupted? Check it isn't just unsupported, what not to do, and how to rescue the picture on Windows.",
 answer="First check the file is really damaged. A RAW photo that your camera shows but your editor refuses is often just <b>a camera model the editor doesn't support yet</b> — update the editor or try the camera maker's own software. A RAW file that is <b>truly damaged</b> — after a card was removed while writing, a failing card or an incomplete recovery — usually can't be opened as a RAW again. But cameras store a smaller, complete JPEG copy inside each RAW file, and that copy can often be rescued as a new photo. Work on copies, never the originals.",
 body=f"""
<h2>Which problem do you have?</h2>
<div style="overflow-x:auto"><table class="tbl">
<thead><tr><th>What you see</th><th>Likely cause</th><th>What to do</th></tr></thead>
<tbody>
<tr><td>The camera shows the photo, but your editor says the file is unsupported or can't be read</td><td>The editor doesn't know your camera model yet — common with new cameras</td><td>Update the editor, or open it with the camera maker's own software. The file is probably fine.</td></tr>
<tr><td>A small thumbnail shows, but the photo won't open, or opens striped, garbled or half grey</td><td>The RAW picture data is damaged or cut short</td><td><a href="#rescue">Rescue the camera's copy</a> stored inside the file</td></tr>
<tr><td>Lots of photos from the same card are broken</td><td>The card may be failing, or was removed while the camera was writing</td><td>Copy everything off now and stop using the card</td></tr>
<tr><td>The file is 0 KB</td><td>Nothing was saved</td><td>Nothing to repair or rescue</td></tr>
<tr><td>The photos are gone, or the card was formatted</td><td>Deleted or formatted</td><td><a href="#deleted">Recover them first</a></td></tr>
</tbody></table></div>

<h2>Do this first</h2>
<ul>
<li><b>Copy the RAW files to your PC</b> and keep the originals as they are. Work on copies only.</li>
<li><b>Stop shooting on that card.</b> New photos can overwrite anything else you still need from it.</li>
<li><b>Try a second program.</b> If the photo opens in the camera maker's software or another up-to-date RAW editor, the file isn't damaged and nothing needs repairing.</li>
<li><b>Look for a JPEG twin.</b> If the camera was set to RAW + JPEG, the matching JPEG may be on the card too.</li>
</ul>
<div class="callout warn"><b>Stop if the card or drive is physically failing.</b> A memory card, USB stick or drive that isn't recognised, shows 0 MB, gives constant errors or keeps disconnecting has a hardware fault, and no software can fix it. If lots of photos from the same card come out broken, stop using the card and use a data recovery lab. {LAB}</div>

<h2>What not to do</h2>
<ul>
<li><b>Don't rename the file</b> to .jpg or another extension hoping it will open. That changes the name, not the damage.</li>
<li><b>Don't format the card</b> or let the camera “repair” it before every file you need is copied off.</li>
<li><b>Don't run CHKDSK</b> or other disk repair on the card. It writes to the card and can discard damaged entries — including your photos.</li>
<li><b>Don't delete the damaged RAW files</b> once you've rescued a copy. Keep them in case you want to try again later.</li>
</ul>

<h2 id="rescue">Rescue the picture with Photo &amp; Video Repair</h2>
<p>When too little of a RAW file's own picture data can be read, <a href="/photo-video-repair/">Data Clinic Photo &amp; Video Repair</a> rescues the smaller complete copy the camera stored inside the file and saves it as a new photo. It works with RAW files such as CR2, NEF, ARW and DNG. Checking files and previewing are free.</p>
<ol class="numbered">
<li><b>Download and install</b> Photo &amp; Video Repair on a Windows 10 or 11 PC. It doesn't need administrator rights.</li>
<li><b>Add the RAW files</b> — one, a whole folder, or drag them onto the window. Each file gets a plain verdict: <i>Opens fine</i>, <i>Can be repaired</i>, <i>Needs a reference file</i> or <i>Can't be repaired</i>.</li>
<li><b>Preview the rescued copy.</b> It tells you the size of the camera's copy before you save, so you know what you'll get.</li>
<li><b>Save the copies</b> — one or all of them. They're saved as new files with “(repaired)” in the name; your originals are never changed. Saving needs a Data Clinic licence key — the same key as Recovery for Hard Drives. <a href="/pricing/">See the licences</a>.</li>
</ol>
<div class="hcshots">
{pv_fig("pvr-01-add-files-and-see-what-can-be-saved", "<b>Add files.</b> Every photo and video gets a plain verdict.")}
{pv_fig("pvr-05-raw-camera-copy-rescued", "<b>RAW rescue.</b> The 800 &times; 600 copy the camera stored inside a damaged CR2 file, saved as a new photo.")}
{pv_fig("pvr-08-repaired-copies-saved", "<b>Saved as new files.</b> The originals are never changed.")}
</div>

<h2>What you get — and what you don't</h2>
<p>The rescued photo is the camera's own JPEG copy of the picture, so it's the whole picture, with the camera's settings already applied. It is <b>not</b> the full RAW image:</p>
<ul>
<li>Its size depends on the camera. Some cameras store a large copy, others a small one — the program tells you the size before you save.</li>
<li>It's a JPEG, so you can't adjust it as freely as a RAW file (exposure and white balance have far less room).</li>
<li>For prints, sharing and keeping the memory, it's often enough. For a large print of a shot that matters, the size is the thing to check.</li>
</ul>

<h2 id="deleted">If the RAW files were deleted, or the card was formatted</h2>
<p>Photo &amp; Video Repair works on files you already have — it doesn't find deleted ones. Recover them first, then rescue any that open broken:</p>
<ul>
<li><b>SD or microSD card:</b> the free <a href="/memory-card-recovery-software/">Recovery for Memory Cards</a>. Its deep scan, for formatted cards, recognises Canon CR2 and CR3, Nikon NEF, Sony ARW and Adobe DNG. <a href="/guides/recover-deleted-photos-sd-card/">Card recovery guide →</a></li>
<li><b>Hard drive, SSD or USB stick:</b> <a href="/hard-drive-recovery-software/">Recovery for Hard Drives</a>. Its deep scan recognises Canon, Nikon, Sony and Adobe DNG raw files, but not Fujifilm, Olympus or Panasonic raw files.</li>
</ul>
<p>RAW files are large, so they're more likely than JPEGs to be stored in pieces on a card. A RAW file recovered by a deep scan can come back incomplete — that's exactly when rescuing the camera's copy helps. <a href="/guides/recovered-photos-wont-open/">Why recovered files come back broken →</a></p>

<h2>Honest limits</h2>
<ul>
<li><b>It doesn't rebuild a damaged RAW image.</b> It rescues the camera's smaller copy stored inside the file.</li>
<li>If that copy is damaged too, the program says it can't be repaired and suggests a professional data recovery lab.</li>
<li>Overwritten data can't come back, with this or any other program.</li>
<li>It runs on Windows 10 and 11, 64-bit. Copy the files off a Mac or a camera to a Windows PC first.</li>
</ul>
<p>JPEGs broken too? The same program repairs JPEG photos that won't open or open half grey — <a href="/guides/jpeg-photo-wont-open/">repair a JPEG that won't open →</a> And for videos cut off when the camera lost power: <a href="/guides/repair-corrupted-mp4-video/">repair a corrupted MP4 or MOV →</a></p>
""",
 faq=[("Why won't my RAW file open?", "Most often because the program doesn't support that camera model yet — update it or try the camera maker's own software. If no program can open it, the RAW picture data is probably damaged, often after a card was removed while the camera was writing, a failing card or an incomplete recovery."),
      ("Can a corrupted CR2, NEF or ARW file be repaired?", "The damaged RAW picture data itself usually can't be rebuilt. But when too little of it is readable, Photo &amp; Video Repair rescues the smaller complete copy the camera stored inside the file and saves it as a new photo. It tells you the size of that copy before you save."),
      ("How big is the rescued photo?", "It depends on the camera: some store a large copy inside the RAW file, others a small one. The program shows the size before you save."),
      ("Will it change my original RAW files?", "No. Rescued copies are saved as new files with “(repaired)” in the name, and the originals are never changed."),
      ("Can I recover deleted RAW photos from an SD card?", "Often, if you haven't taken new photos since. The free Recovery for Memory Cards recognises Canon CR2 and CR3, Nikon NEF, Sony ARW and Adobe DNG in a deep scan."),
      ("Is it free?", "Checking your files and previewing are free. Saving the rescued copies needs a Data Clinic licence key — the same key as Recovery for Hard Drives, so one key works for both.")]),
dict(slug="recovered-photos-wont-open", product="repair", published="2026-12-24",
 title="Recovered Photos Won't Open? Why, and What Can Be Fixed",
 h1="Recovered photos or videos won't open? Why it happens, and what can still be fixed",
 desc="Got your photos or videos back, but they won't open, show half grey or won't play? Why recovered files come back broken, what not to do, and how to repair them on Windows.",
 answer="Recovered photos and videos that won't open are usually <b>incomplete</b>: part of the file had already been overwritten, or the file was stored in pieces that the recovery couldn't put back together. That's why a recovered photo can open <b>half grey</b> and a recovered video can <b>refuse to play</b>. Many of these files can still be repaired: a cut-short photo can be closed properly so it opens everywhere, a photo with a damaged start can be given a new one, a damaged RAW file often holds a smaller complete copy, and a video can have its index rebuilt. What was overwritten can't come back. Keep the recovered files and the original card or drive as they are, and work on copies.",
 body=f"""
<h2>What you see, and what it means</h2>
<div style="overflow-x:auto"><table class="tbl">
<thead><tr><th>What you see</th><th>Likely cause</th><th>What to do</th></tr></thead>
<tbody>
<tr><td>The photo opens, but the bottom part is grey</td><td>The end of the photo was missing when it was recovered</td><td><a href="#repair">Repair it</a>: the intact part is kept and the file opens everywhere. The grey part is gone.</td></tr>
<tr><td>No program can open the photo at all</td><td>The start of the file is damaged</td><td><a href="#repair">Repair it</a> with a good photo from the same camera</td></tr>
<tr><td>A recovered RAW file (CR2, NEF, ARW, DNG) won't open</td><td>Too little of its RAW picture data is readable</td><td>Rescue the smaller copy the camera stored inside it — <a href="/guides/raw-photo-wont-open/">RAW guide</a></td></tr>
<tr><td>A recovered video won't play, or stops part-way</td><td>Videos are big and often stored in pieces; some may be missing or out of order</td><td>Check it in Photo &amp; Video Repair — <a href="/guides/repair-corrupted-mp4-video/">video guide</a></td></tr>
<tr><td>Files are called Rescued_<wbr>0001.jpg, or the dates are all the same</td><td>Normal: files found by their content (a deep scan) come back without their original names. Recovery for Hard Drives dates recovered files the day you recover them.</td><td>Nothing is broken. Open them and rename the ones you keep.</td></tr>
<tr><td>Most of the photos from one card are broken</td><td>The card may be failing, or the photos were overwritten</td><td>Stop using the card — see the warning below</td></tr>
</tbody></table></div>

<h2>Why recovered files come back broken</h2>
<ul>
<li><b>Part of the file was overwritten.</b> When a photo is deleted or a card is formatted, its space is marked as free. Every new photo, video or download can reuse some of it. The recovery finds what's left, so the file comes back with part of it missing.</li>
<li><b>The file was stored in pieces.</b> Large files — videos and RAW photos most of all — are often stored in several places. A deep scan recognises where a file starts, but can't always put scattered pieces back together, so the result can be incomplete.</li>
<li><b>The files were recovered onto the same card or drive.</b> Saving recovered files back onto the card or drive you're recovering from overwrites the very files you're trying to get back.</li>
<li><b>The card or drive is failing.</b> A device that can't read parts of itself returns damaged data, and it can get worse every time it's used.</li>
</ul>

<h2>Do this first</h2>
<ul>
<li><b>Keep the original card or drive as it is.</b> Don't take new photos on it, don't format it and don't save anything to it. If you need to recover again, it's your only source.</li>
<li><b>Keep the recovered files</b> as they came back, and work on copies on your PC.</li>
<li><b>Try a second program.</b> Some recovered files are fine, and the first program simply can't open that format — a RAW file from a new camera, for example.</li>
<li><b>Check where you saved them.</b> If the recovered files went back onto the same card or drive, stop, and recover again from the original — saving to a different drive this time.</li>
</ul>
<div class="callout warn"><b>Stop if the card or drive is physically failing.</b> A memory card, USB stick or drive that isn't recognised, shows 0 MB, clicks, gives constant errors or keeps disconnecting has a hardware fault, and no software can fix it. If most recovered photos from the same card come out broken, stop using it and use a data recovery lab. {LAB}</div>

<h2>What not to do</h2>
<ul>
<li><b>Don't recover onto the card or drive you're recovering from.</b> Always save to a different drive.</li>
<li><b>Don't rename the files</b> to another extension hoping they'll open. The problem is inside the file, not in its name.</li>
<li><b>Don't open and re-save a half-grey photo</b> over the recovered file. Keep it untouched in case you want to try again.</li>
<li><b>Don't run CHKDSK</b> or other disk repair on the card or drive. It writes to it and can throw away damaged entries — including files you still need.</li>
<li><b>Don't delete the broken files</b> even if they won't open yet. Some can be repaired.</li>
</ul>

<h2 id="repair">Repair the recovered files with Photo &amp; Video Repair</h2>
<p><a href="/photo-video-repair/">Data Clinic Photo &amp; Video Repair</a> checks photos and videos that won't open and repairs what can be repaired: JPEG photos, camera RAW files and MP4/MOV videos. Checking the files and previewing the repairs are free.</p>
<ol class="numbered">
<li><b>Download and install</b> Photo &amp; Video Repair on a Windows 10 or 11 PC. It doesn't need administrator rights.</li>
<li><b>Add the recovered folder</b> — or drag the files onto the window. Every file gets a plain verdict: <i>Opens fine</i>, <i>Can be repaired</i>, <i>Needs a reference file</i> or <i>Can't be repaired</i>, and it tells you in plain words what's wrong.</li>
<li><b>Add a reference file</b> if it asks for one: a good photo or video taken with the <i>same camera or phone</i>, at the same settings. Photos with a damaged start and videos recorded when the power was lost need one; cut-short photos don't.</li>
<li><b>Preview the repair.</b> You see the result before you save. For a cut-short photo it tells you roughly how much survives; if a video's sound couldn't be rebuilt, it says so.</li>
<li><b>Save the repaired copies</b> — one or all of them. They're new files with “(repaired)” in the name; your originals are never changed. Saving needs a Data Clinic licence key — the same key as Recovery for Hard Drives. <a href="/pricing/">See the licences</a>.</li>
</ol>
<div class="hcshots">
{pv_fig("pvr-01-add-files-and-see-what-can-be-saved", "<b>Add the recovered files.</b> Every photo and video gets a plain verdict.")}
{pv_fig("pvr-04-photo-repaired-with-a-good-photo", "<b>Before and after.</b> Windows couldn&rsquo;t show this photo at all. With a reference photo from the same camera, the picture is back.")}
{pv_fig("pvr-05-raw-camera-copy-rescued", "<b>RAW rescue.</b> The smaller copy the camera stored inside a damaged CR2 file, saved as a new photo.")}
{pv_fig("pvr-08-repaired-copies-saved", "<b>Saved as new files.</b> The photo that opened fine was left alone; the originals are never changed.")}
</div>

<h2>About recovered videos</h2>
<p>Photo &amp; Video Repair rebuilds MP4 and MOV videos (H.264, HEVC) whose index is missing — most often because the camera or phone lost power, or the card was removed, while recording — using a reference video from the same camera. A recovered video that is simply cut short plays up to where it stops. But if a deep scan brought back a video with pieces missing from the middle, those pieces aren't in the file, and no repair can put them back. Add the video anyway: the program tells you what it can do before you save anything. <a href="/guides/repair-corrupted-mp4-video/">Step-by-step video repair guide →</a></p>

<h2>Check before you save, next time</h2>
<p>Recovery programs differ in how honestly they show what you'll get. Data Clinic's recovery programs show you before you save:</p>
<ul>
<li><b>Memory cards:</b> the free <a href="/memory-card-recovery-software/">Recovery for Memory Cards</a> checks every photo its deep scan finds all the way through, marks damaged photos as damaged and shows them as they'll actually be saved. <a href="/guides/recover-deleted-photos-sd-card/">SD card recovery guide →</a></li>
<li><b>Hard drives, SSDs and USB sticks:</b> <a href="/hard-drive-recovery-software/">Recovery for Hard Drives</a> shows for every file whether it can really be recovered, with free previews, and hides files that can't be recovered by default.</li>
</ul>
<p>If the files you recovered with another program won't open, scanning the original card or drive again — saving to a different drive — shows you what's really there before you pay anything.</p>

<h2>Honest limits</h2>
<ul>
<li><b>Overwritten data can't come back</b>, with this or any other program. The grey part of a cut-short photo is gone.</li>
<li>A photo with a damaged start, or a video recorded when the power was lost, needs a good reference file from the same camera or phone.</li>
<li>A rescued RAW copy is the whole picture, but smaller than the full RAW image.</li>
<li>Photo &amp; Video Repair repairs JPEG, camera RAW, MP4 and MOV files. It doesn't repair documents or other file types.</li>
<li>If a file can't be repaired, the program says so and suggests a professional data recovery lab.</li>
<li>It runs on Windows 10 and 11, 64-bit.</li>
</ul>
<p>More detail by file type: <a href="/guides/jpeg-photo-wont-open/">JPEG won't open or opens half grey →</a> · <a href="/guides/raw-photo-wont-open/">RAW photo won't open →</a> · <a href="/guides/repair-corrupted-mp4-video/">MP4 or MOV won't play →</a></p>
""",
 faq=[("Why won't my recovered photos open?", "Usually because they came back incomplete: part of each photo had already been overwritten, or it was stored in pieces the recovery couldn't put back together. Saving recovered files back onto the same card, or a failing card, can cause it too. Many such photos can still be repaired — the part that was overwritten can't."),
      ("Why are my recovered photos half grey?", "The end of each photo was missing when it was recovered, and viewers draw the missing part as grey. Photo &amp; Video Repair keeps every intact part and closes the file properly so it opens everywhere, and tells you roughly how much survives. The grey part can't be brought back."),
      ("Why won't my recovered videos play?", "Videos are big, so cards and drives often store them in pieces, and a deep scan can't always reassemble them. A video whose index is missing — common when the camera lost power while recording — can often be rebuilt with a reference video from the same camera. Pieces missing from the middle of a video can't be put back."),
      ("Why are my recovered files called Rescued_0001.jpg?", "Files found by their content, in a deep scan, come back without their original names and folders. That's normal and doesn't mean they're damaged."),
      ("Will repairing change my recovered files?", "No. Repaired copies are saved as new files with “(repaired)” in the name, and the originals are never changed."),
      ("Is it free?", "Checking your files and previewing the repairs are free. Saving repaired copies needs a Data Clinic licence key — the same key as Recovery for Hard Drives, so one key works for both.")]),
# ------------------------------------------------------------------ 16
dict(slug="recover-deleted-files-hard-drive", product="hdd", published="2026-12-31",
 title="How to Recover Deleted Files from a Hard Drive (PC or Laptop)",
 h1="Recover deleted files from your computer's hard drive",
 desc="Deleted files from your PC or laptop's own hard drive? Why the drive Windows runs from needs care, how to tell HDD from SSD, and how to recover files safely.",
 answer="On a hard drive (HDD), a deleted file usually stays where it was until something new is written over it. The catch is the drive Windows runs from: Windows writes to it all the time, so every minute the computer stays on is a risk. Check the Recycle Bin and your backups, then shut the computer down, take the drive out and scan it from another Windows PC. A second internal drive, such as D:, can be scanned straight away. If the drive is an SSD, deleted files are usually erased within minutes.",
 body=f"""
<h2>Find your situation first</h2>
<div style="overflow-x:auto"><table class="tbl">
<thead><tr><th>Where the files were</th><th>What to do</th></tr></thead>
<tbody>
<tr><td>The drive Windows runs from (usually C:), and it's a hard drive</td><td>Check the Recycle Bin and backups, then shut down. Take the drive out and connect it to another PC to scan it.</td></tr>
<tr><td>A second internal drive (D:, E: …)</td><td>Stop saving anything to it. Install the software on another drive and scan it directly.</td></tr>
<tr><td>Any SSD (most laptops now use one)</td><td>Deleted files are usually erased by the drive within minutes. A free scan shows what's left. <a href="/guides/ssd-deleted-files-trim/">Why SSDs are different →</a></td></tr>
<tr><td>The drive clicks, isn't detected, or the PC keeps freezing</td><td>Stop. That's a hardware fault and a lab job, not software.</td></tr>
</tbody></table></div>
<p><b>Hard drive or SSD?</b> Press Start, type <i>defrag</i> and open <i>Defragment and Optimise Drives</i> (spelt “Optimize” in US English Windows). The <i>Media type</i> column says <b>Hard disk drive</b> or <b>Solid state drive</b> for each drive.</p>

<h2>First: check the copies Windows and your apps keep</h2>
<ul>
<li><b>The Recycle Bin</b>, if it hasn't been emptied: right-click the file and choose Restore.</li>
<li><b>Previous Versions or File History</b>: right-click the folder the file was in and choose <i>Properties → Previous Versions</i>.</li>
<li><b>OneDrive, Google Drive or Dropbox</b>: if the folder was synced, the service's website has its own deleted-files folder.</li>
</ul>
<p>Emptied the Recycle Bin or used Shift+Delete? <a href="/guides/recover-deleted-files-recycle-bin/">What that changes →</a></p>

<h2>Then stop the computer writing to the drive</h2>
<p>Deleted files stay on a hard drive only until their space is reused, and the drive Windows runs from is the busiest drive in the computer: updates, browser caches, temporary files and the page file are written to it all day. That's why this guide asks you to shut down rather than keep working.</p>
<ul>
<li><b>Don't download or install recovery software onto the same drive</b> — not even a “portable” version.</li>
<li><b>Don't save recovered files back onto it.</b></li>
<li><b>Don't run CHKDSK, defragment or “clean up”</b> the drive first. All of them write to it.</li>
</ul>
{STOP}

<h2>Take the drive out and connect it to another PC</h2>
<p>Recovery for Hard Drives never scans the drive Windows is running from — it doesn't appear in the drive list at all, to keep it safe. Connected to another Windows PC, the same drive shows up like any other drive.</p>
<ul>
<li><b>Desktop PCs:</b> unplug the drive's data and power cables, or fit it as a second drive in the other PC.</li>
<li><b>Laptops:</b> many have a removable 2.5-inch drive or an M.2 SSD under a panel underneath. Use a USB adapter or enclosure that matches the drive: SATA for 2.5-inch drives, NVMe or SATA M.2 for M.2 drives.</li>
<li><b>Storage soldered to the board:</b> some thin laptops can't have the drive removed. These are almost always SSDs; if the files matter, ask a professional.</li>
</ul>
<p>Not comfortable opening the computer? A local repair shop can remove the drive or fit it to an adapter. Ask them not to switch the old system on.</p>
<p><b>Encrypted drives:</b> newer laptops often have BitLocker or Windows device encryption turned on, sometimes without the owner knowing. The software can't read BitLocker-encrypted drives.</p>

<h2>Recover the files with Recovery for Hard Drives</h2>
<div class="hcshots">
<figure><img src="/img/hdd-01-drive-picker.jpg" alt="The drive picker lists only drives that can safely be read" width="925" height="511" loading="lazy"><figcaption>Choose drive: the drive Windows runs from never appears, and the health report is read before anything is scanned.</figcaption></figure>
<figure><img src="/img/hdd-02-results-screen.jpg" alt="Scan results with previews, folders and filters" width="1400" height="724" loading="lazy"><figcaption>Pick files: previews, folders and filters, and every file shows whether it can really be recovered.</figcaption></figure>
</div>
{SW_STEPS.format(scan="Run a <b>quick scan</b>. It reads the file tables of NTFS, exFAT and FAT32 drives and lists deleted files with their original names and folders — usually the fastest way back to recently deleted documents. If what you need isn't there, a <b>deep scan</b> (under “Other ways”) reads the file tables first, then the whole drive, recognising photos, video, music, PDF and Office documents, Outlook files and archives by their content. If the drive shows warning signs, the software recommends <b>imaging it first</b>, so it's read only once.")}
<p>Not sure where to look? Turn on <b>Ask Rex AI</b> and type what you lost — <i>"the Excel files I deleted from Documents last week"</i>. Rex proposes a plan, and nothing starts until you press Yes. Saving needs a licence — <a href="/pricing/">see prices</a>.</p>

<h2>Honest limits</h2>
<ul>
<li><b>Overwritten files are gone</b>, with any software and at any lab. The longer the computer ran after the deletion, the more likely that is. The software marks files that can't really be recovered rather than pretending.</li>
<li><b>SSDs usually erase deleted files themselves.</b> Files the drive has already erased are marked “erased by the drive”.</li>
<li><b>Files found only by content</b> come back with numbered names, not their originals. Recovered files are dated the day you recover them.</li>
<li><b>BitLocker-encrypted drives can't be read.</b> It runs on Windows 10 and 11, 64-bit.</li>
<li>If the drive clicks, isn't detected or is physically damaged, stop — use a data recovery lab. {LAB}</li>
</ul>
<p>Worried the drive itself is on its way out? Our free <a href="/drive-health-check/">Drive Health Check</a> reads every drive's health report, including the system drive, and never writes to any drive.</p>
<p>Related: <a href="/guides/recover-deleted-files-external-hard-drive/">deleted files on an external drive →</a> · <a href="/guides/recover-formatted-hard-drive/">formatted the drive →</a> · <a href="/guides/is-my-hard-drive-failing/">signs of a failing drive →</a></p>
""",
 faq=[("Can deleted files be recovered from a hard drive?", "Usually, if nothing has been written over them yet. On a hard drive (HDD), deleting a file only marks its space as free. On an SSD it's different: the drive normally erases deleted files within minutes."),
      ("Why can't I scan the drive Windows is running from?", "Because Windows writes to it constantly, and scanning it in place would keep using the very drive you're trying to recover from. Recovery for Hard Drives never lists that drive. Take it out and connect it to another Windows PC, where it can be read safely."),
      ("Can I recover deleted files without taking the drive out?", "Only from a copy — the Recycle Bin, Previous Versions, File History or a cloud service's deleted-files folder. If the files were on a second internal drive, such as D:, you can scan that directly from the same PC."),
      ("How do I know whether my drive is a hard drive or an SSD?", "Open Defragment and Optimise Drives from the Start menu. The Media type column says Hard disk drive or Solid state drive."),
      ("I deleted the files a while ago. Is it too late?", "Not necessarily on a hard drive: it depends how much has been written since. Shut the computer down now and scan the drive from another PC; the scan and preview are free, so you can see what's left before paying."),
      ("Will the software change anything on my drive?", "No. It reads the drive read-only and saves recovered files only to a different drive.")]),
]
