# T24 USSD Integration Project
## Introduction
This project is a simple illustration of how USSD APIs can be integrated with Temenos Transact APIs to run basic enquiry operations. In our case will be running an enquiry that list all cutomer accounts.

The USSD API provider used in this project is [Africa's Talking](https://africastalking.com/)

## Overview
Once a user enters the USSD on their mobile phone a request is sent to our middleware(FastAPI) which provides a response which can either be a menu or the results and the middleware interacts with our T24 API to run the enquiry. 
**` USSD API <-> Middleware(FastAPI) <-> T24 API `**

| Illustration | Illustration | Illustration | Illustration |
| :---: | :---: | :---: | :---: |
| ![Illustration](Screenshots/Ill_A.png) | ![Illustration](Screenshots/Ill_B.png) | ![Illustration](Screenshots/Ill_C.png) | ![Illustration](Screenshots/Ill_D.png) |

To confirm the account Ids listed above, below is a screnshot of T24 enquiry that shows accounts belonging to Customer 100006

![Illustration confirmation](Screenshots/Ill_E.png)

## Setup
This section handles the whole project setup incase you want to replicate:

## Middleware
The Middleware used is FastAPI and it is hosted through cloudflare tunnel. To host the middleware you need to:
 1. Purchase a domain name
 2. Setup your domain through cloudflare
 3. Setup a tunnel which links domain to locally hosted API
 4. Run your local middleware API

### 1. Purchasing a domain name
Purchase your domain from any vendor. I purchased my domain from [Cloudflare domains](https://www.cloudflare.com/domains/). Search for any domain and purchase.
The domain name that I purchased was ` cloudtestderver.win `

![Domain purchase webpage](Screenshots/Domain_A.png)

### 2. Setup your domain through cloudflare
If you bought your domain name from cloudflare then skip this stage but if you used a different vendor you need to transfer your domain name to cloudflare. Open [Cloudflare Dashboard](https://dash.cloudflare.com/) under the domain segment to configure.

![Domain setup](Screenshots/Domain_B.png)

**3. Setup a tunnel which links domain to locally hosted API**<br>
On the menu select ` Networking -> Tunnels ` where you'll create a tunnel and link it to your localhost using the port used to run your middleware API

![Domain Tunnel Setup](Screenshots/Tunnel_A.png)

**4. Run your local middleware API**<br>
After setting up your tunnel you need to run the middleware(The code provided).
To run the middleware you need to:
 1. Install [Python](https://www.python.org/downloads/)
 2. Install Fast API using the command: ` pip install "fastapi[standard]" `
 3. Download the files in this repository
 4. Run the middle using the command: ` fastapi dev main.py `

If your middleware runs successfully it will show an output similar to the screenshot below

![Middleware](Screenshots/Middleware_A.png)