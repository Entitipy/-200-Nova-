def splitFilename(file):
    buf = file.split('.')
    if len(buf) > 1:
        ext = buf[-1]
        fname = '.'.join(buf[:-1])
    else:
        fname = buf[0]
        ext = None

    return (fname, ext)
