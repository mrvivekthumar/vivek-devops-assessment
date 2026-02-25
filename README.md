# Vivek_DevOps_Assessment

## **Topics Covered**: Git, Linux, Nginx, Python

## *Challenges Faced*

1. **Planning Management:** I feel there was some mismanagement in the initial planning phase.
2. **Time Management:** Lacking slightly in managing time effectively across tasks.
3. **Concept Revision:** Identified a need to revise certain important concepts to improve execution.

## Improvements for Next Assessment

1. **End-to-End Planning:** I will create a full end-to-end plan rather than just section-wise planning. This will help me remain consistent throughout the entire assessment.
2. **Task-Based Scheduling:** I will allocate time based on task size. Larger tasks require more dedicated time, and I will plan my schedule accordingly.
3. **Pre-Assessment Review:** I will first go through the entire assessment thoroughly and review all required concepts before starting. This will ensure a much smoother workflow during the task.

---
---

## What i built

1. **Automated log management**
2. **web server deployment workflow**
3. **Developed a Python-based utility using the `subprocess` module**
4. **Managed the entire codebase using Git**
5. **Following a strict branching strategy to ensure clean version history and organized feature tracking.**

---
---

### Learning from section - 1 Linux: Server Setup & File Management
- Learned about how to make .log file with modfied time 
    ``` bash
    sudo touch -m -d "yyyy-mm-dd HH:MM:SS" /<Path>
    ```
- Also learned about how we can get information with a specific formate in the `find command`. 
    ``` bash
    -printf "%s %p\n" 
    ```

### Learning from section - 2 Python: Automation Script

- Learned about sys.argv & how to pass and take argument from cli.
- got to know with the formatting in the write() function
    ``` bash
    write(f"{'Total Lines':<17}\n\n")
    ```

- Also Learned about python `functions` and `input and output streams in files`.

### Learning from Section 3 – Nginx: Web Server Configuration

- Also got to know that we can create symlink and active configuration from any file.
- It is not restricted to only `/etc/nginx/sites-available` & `/etc/nginx/sites-enabled`


### Learning from Section 4 – (Mini-Project)

- Learned about subprocess module and how to run a process as subprocess in python.
- Also got to know this fields `check=False` , `capture_output=True` & `text=True` 

### Learning from Section 5 – Git: Version Control

- Implemented the branching strategy with fixed naming convetion
    ``` bash
        <branch-type>:<zoho-id> meaningfull comment
    ```
---
---

## File Handling & Git Ignore Logic

### .log files:
- Logs are **dynamic** and generated at *runtime*. 
- It is **unique** for different different users.
- Also contain **important messages** ( DB messages, instance ips , url reuest)
- Can grow to more in **size**

### report.txt: 
- This is *generated* through a **script** and is unique for every users.

### OS-specific and editor files also can be ignored
- Different machine can make their own **Environment configuration**( like Prettier , indentation rules (e.g. 2 spaces vs. 4 spaces) ,Specific Editor (e.g. nano & vim etc..))
- *.DS_Store*
- *.vscode/*
- *.idea/*

---
---
