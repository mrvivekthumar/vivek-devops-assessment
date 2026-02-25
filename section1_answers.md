# Section 1 – Linux: Server Setup & File Management
---

## 0. Setup the github repository and complete pre-requirement

### 0.1 Initialized a github repository. 
<p align="center">
    <img src="./Images-1/1.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 0.2 changed the default branch to main from master.
<p align="center">
    <img src="./Images-1/2.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 0.3 Add the remote repository link.
<p align="center">
    <img src="./Images-1/3.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 0.4 Added README.md file to the main branch and then pushed the main branch to remote repository.
<p align="center">
    <img src="./Images-1/4.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 0.5 Create a branch for section - 1.
<p align="center">
    <img src="./Images-1/5.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

---
---

## 1. Create the following directory structure under your home directory:
```bash
   ~/devops-assessment/
   ├── app/
   ├── logs/
   ├── scripts/
   └── configs/
```

### 1.1 Login into remote machine using the .pem files.
<p align="center">
    <img src="./Images-1/6.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 1.2 Switch to my user
<p align="center">
    <img src="./Images-1/7.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 1.3 Create a root directory with specified name in the Assignment.
<p align="center">
    <img src="./Images-1/8.png" width="100%" height="100%" alt="Poor net connection"/>
</p>


### 1.4 Create a subdirectory in the root directory. 
<p align="center">
    <img src="./Images-1/9.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

---
---

## 2. Create a user called webuser and ensure all files inside ~/devops-assessment/app/ are owned by that user:

### 2.1 Created a webuser-v ( vivek webuser ) using adduser command 
- Automatically creates a home directory
- Sets up a default shell (usually `/bin/bash`)
- Prompts us interactively to set a password
- with `default` name and info for webuser-v

<p align="center">
    <img src="./Images-1/10.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 2.2 Checked if user is created successfully.
- All users entry will be inside the `/etc/passwd`
<p align="center">
    <img src="./Images-1/11.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 2.3 Change the ownership of `app` folder using `chown` command
- We can also change the `group` using `chown` command
```bash
sudo chown owner:group /<path>
```
<p align="center">
    <img src="./Images-1/12.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

---
---

## 3. Set permissions on the logs/ directory so that:
**The `owner` can `read and write`**<br>
**The `group` can `read only`**<br>
**`Others` have `no access`**<br>

### 3.1 Changed the permission according to the given question
- **`owner`, `group`, & `others`** this 3 groups exist for different permissions. 
- First 3 digit is for owner and also similar to for the rest fields  permission
- Here 6 in binary is `1 1 0` & this means read and write permission to the owner.
- Here 4 in binary is `1 0 0` & this means read permission to the group. 
- Here 0 in binary is `0 0 0` & this means no permission to the others.
<p align="center">
    <img src="./Images-1/13.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

---
---

## 4. Write a bash one-liner (or short script) that finds all .log files inside ~/devops-assessment/logs/ modified in the last 7 days and prints their names and sizes:

### 4.1 Create a multiple .log files with different timestamps. 
<p align="center">
    <img src="./Images-1/14.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 4.2 Watch all log files that we have created & find only those files which have modified & more than 7 days old. 
- **Print only their Size and Name**
<p align="center">
    <img src="./Images-1/15.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

---
---

## 5. Use systemctl to check whether nginx is running. If it isn't, start it. Show the command(s) you used:
<p align="center">
    <img src="./Images-1/16.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

---
---

## 6. Use any Linux tool (ps, top, netstat, or ss) to verify that a process is listening on port 80. Paste the output and explain what it means:
- Here Nginx is listening on port 80 and we can see 0.0.0.0 which indicates that we can connect from any ip device.
- Master is listening on 80 & that will trasfer request accordingly to the slave.
<p align="center">
    <img src="./Images-1/17.png" width="100%" height="100%" alt="Poor net connection"/>
</p>
