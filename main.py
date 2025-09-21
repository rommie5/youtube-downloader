import os
from tkinter import *
from tkinter import ttk
from tkinter.filedialog import askdirectory
from tkinter.messagebox import showinfo, showerror
from threading import Thread
from PIL import Image, ImageTk
import yt_dlp


# yt-dlp progress hook
def update_progress(d):
    if d['status'] == 'downloading':
        try:
            percent = d['_percent_str'].replace('%', '').strip()
            progress_var.set(float(percent))
            dBtn.config(text=f"{percent}% Downloaded")
        except Exception as e:
            print("Progress update error:", e)

    elif d['status'] == 'finished':
        dBtn.config(text="Processing... Please wait")


def startDownload():
    try:
        URL = urlField.get().strip()
        if not URL:
            showerror("Error", "Please enter a valid YouTube URL")
            return

        dBtn.config(text="Starting...", state=DISABLED)
        path_save = askdirectory()
        if not path_save:
            dBtn.config(state=NORMAL, text="Start Download")
            return

        ydl_opts = {
            'outtmpl': f'{path_save}/%(title)s.%(ext)s',
            'format': 'bestvideo+bestaudio/best',
            'merge_output_format': 'mp4',
            'progress_hooks': [update_progress],
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(URL, download=True)
            title = info.get('title', 'Unknown')
            views = info.get('view_count', 0)
            author_name = info.get('uploader', 'Unknown')
            length = round(info.get('duration', 0) / 60, 1)

        # update info after download
        label.config(text="Downloaded to: " + path_save)
        label.pack(side=TOP, pady=10)
        desc.config(
            text=title
            + "\n\nAuthor: " + author_name
            + "\n\nLength: " + str(length) + " mins"
            + "\n\nViews: " + str(round(views / 1000000, 2)) + "M"
        )
        desc.pack(side=TOP, pady=10)

        progress_var.set(100)
        dBtn.config(state=NORMAL, text="Start Download")
        showinfo("Download Finished", f"{title} downloaded successfully")
        urlField.delete(0, END)
        label.pack_forget()
        desc.pack_forget()

    except Exception as e:
        print("Error:", e)
        showerror("Error", f"Download failed: {e}")
        dBtn.config(state=NORMAL, text="Start Download")


def startDownloadthread():
    thread = Thread(target=startDownload)
    thread.start()


# ================= GUI =================
main = Tk()
main.title("🔥 Massive YouTube Downloader 🔥")
main.config(bg="#2C3E50")
main.geometry("600x700")

# Icon
try:
    icon_img = Image.open("youtube-ios-app.png")
    icon = ImageTk.PhotoImage(icon_img)
    main.iconphoto(False, icon)
except:
    print("Warning: Could not load icon.")

# Heading
heading = Label(
    main,
    text="YouTube Video Downloader",
    font=("Arial Black", 22),
    fg="white",
    bg="#2C3E50",
)
heading.pack(side=TOP, pady=20)

# URL input
urlField = Entry(main, font=("Times New Roman", 18), justify=CENTER)
urlField.pack(side=TOP, fill=X, padx=20, pady=15)

# Progress bar
progress_var = DoubleVar()
progress = ttk.Progressbar(
    main, variable=progress_var, maximum=100, length=500
)
progress.pack(side=TOP, pady=20)

# Download button
dBtn = Button(
    main,
    text="Start Download",
    font=("Times New Roman", 18),
    relief="ridge",
    activeforeground="red",
    bg="#E74C3C",
    fg="white",
    command=startDownloadthread,
)
dBtn.pack(side=TOP, pady=10)

# Info labels
label = Label(main, text="", bg="#2C3E50", fg="white", font=("Arial", 12))
desc = Label(main, text="", bg="#2C3E50", fg="white", font=("Arial", 12))

# Footer
author = Label(main, text="@G.S.", font=("Courier", 28), bg="#2C3E50", fg="cyan")
author.pack(side=BOTTOM, pady=10)

main.mainloop()
