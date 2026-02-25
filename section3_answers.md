# Section 3 – Nginx: Web Server Configuration
---

### 1 Create a section-3 branch and check out into that branch:
<p align="center">
    <img src="./Images-3/1.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 2 Watch the folder structure of the new branch first.
<p align="center">
    <img src="./Images-3/2.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 3 Create an index.html page inside the `app` directory. 
<p align="center">
    <img src="./Images-3/3.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 4 Watch the content of index.html file.
<p align="center">
    <img src="./Images-3/4.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 5 Create a 404.html page for any unknown routes
<p align="center">
    <img src="./Images-3/5.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 6 Watch the content of 404.html file.
<p align="center">
    <img src="./Images-3/6.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 7 Created an assessment-v.conf file for my configuration ( on port 8008 )
<p align="center">
    <img src="./Images-3/7.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 8 Create a symlink for my assessment-v.conf file.
- To activate the configuration.
<p align="center">
    <img src="./Images-3/8.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 9 Watch the created symlink in the sites-enabled folder.
<p align="center">
    <img src="./Images-3/9.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 10 Invoke the URL using the curl 
<p align="center">
    <img src="./Images-3/10.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 11 Content of the assessment-v.conf file 
- My assessment-v.conf file is listening on 8008 becuase multiple user are running on 8080 
- So i have chnaged the port for no conflict.
<p align="center">
    <img src="./Images-3/11.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 12 Validated the Nginx configuration using ```nginx -t``` to ensure there are no syntax errors in assessment-v.conf file.
- Also reload the nginx 

**```sudo systemctl reload nginx```**

<p align="center">
    <img src="./Images-3/12.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 13 Try invoking url with missing route.
<p align="center">
    <img src="./Images-3/13.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

### 14 access.log with the all requests that we made.
- **Here when we hit `/missing` route it shows us `404` error**
- 404 means page is not found so we are showing the default 404.html page content 
<p align="center">
    <img src="./Images-3/14.png" width="100%" height="100%" alt="Poor net connection"/>
</p>

