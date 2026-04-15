def clean_filename(filename):
    name = filename.replace("_", " ").replace("-", " ")
    name = " ".join(name.split())
    return name


def ensure_extension(raw_name, default_ext=".pdf"):
    if "." not in raw_name:
        return raw_name + default_ext
    return raw_name


def detect_subject(filename):
    name = filename.lower()

    if "iee" in name or "electrical" in name:
        return "IEE"
    if "network" in name:
        return "Networks"
    if "math" in name:
        return "Mathematics"
    if "control" in name:
        return "Control Systems"
    return None


def get_prof_and_subject(url):
    parts = url.split("/")
    prof_name = parts[-2]

    url_part = parts[-1].lower()
    if "academic" in url_part:
        subject = "Academics"
    elif "publication" in url_part:
        subject = "Publications"
    elif "fdp" in url_part:
        subject = "FDPs"
    else:
        subject = "Other"

    return prof_name, subject

