import datetime

def log_user_info(surname, lastname, middlename, phone, status_label):
    # No encryption
    if not surname or not lastname or not middlename or not phone:
        status_label.config(text="Please fill all fields.", fg="red")
        return
    today = datetime.datetime.now().strftime("%Y-%m-%d")
    full_name = f"{surname} {lastname} {middlename}"
    already_logged = False
    already_logged_id = False
    already_logged_phone = False

    # --- Unique name number logic ---
    name_file = "user_names.txt"
    name_id = None
    name_dict = {}
    try:
        with open(name_file, "r") as nf:
            for line in nf:
                parts = line.strip().split("|", 1)
                if len(parts) == 2:
                    num, name = parts
                    name_dict[name] = num
    except FileNotFoundError:
        pass
    # Assign or get unique number for this name
    if full_name in name_dict:
        name_id = name_dict[full_name]
    else:
        # Assign new number
        if name_dict:
            last_num = max(int(n) for n in name_dict.values())
        else:
            last_num = 0
        name_id = f"{last_num+1:04d}"
        with open(name_file, "a") as nf:
            nf.write(f"{name_id}|{full_name}\n")

    # --- Prevent duplicate log for today (by name, ID, and phone) ---
    try:
        with open("user_log.txt", "r") as f:
            for line in f:
                if f"{today}" in line:
                    if f"Name: {full_name}" in line:
                        already_logged = True
                    if f"ID: {name_id}" in line:
                        already_logged_id = True
                    if f"Phone: {phone}" in line:
                        already_logged_phone = True
                if already_logged or already_logged_id or already_logged_phone:
                    break
    except FileNotFoundError:
        pass  # File doesn't exist yet, so no logs
    if already_logged_phone:
        status_label.config(text=f"Phone number '{phone}' already logged today!", fg="red")
        return
    if already_logged_id:
        status_label.config(text=f"ID {name_id} already logged today!", fg="red")
        return
    if already_logged:
        status_label.config(text=f"Name '{full_name}' already logged today!", fg="red")
        return

    # --- Log number logic ---
    log_file = "user_log.txt"
    log_num = 1
    try:
        with open(log_file, "r") as lf:
            for line in lf:
                if line.strip():
                    parts = line.split("- No: ")
                    if len(parts) > 1:
                        num_part = parts[1].split()[0]
                        try:
                            log_num = max(log_num, int(num_part) + 1)
                        except ValueError:
                            pass
    except FileNotFoundError:
        pass

    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open(log_file, "a") as f:
            f.write(f"{now} - No: {log_num:04d} - Name: {full_name} - ID: {name_id}, Phone: {phone}\n")
        status_label.config(text=f"Information logged successfully! Log No: {log_num:04d}, ID: {name_id}", fg="green")
    except Exception as e:
        status_label.config(text=f"Error: {e}", fg="red")