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

## Middleware setup and hosting
The Middleware used is FastAPI and it is hosted through cloudflare tunnel. To host the middleware you need to:
 1. Purchase a domain name
 2. Setup your domain through cloudflare
 3. Setup a tunnel which links domain to locally hosted API
 4. Run your local middleware API

### 1. Purchasing a domain name
Purchase your domain from any vendor. I purchased my domain from [Cloudflare domains](https://www.cloudflare.com/domains/). Search for any domain and purchase.
The domain name that I purchased was ` cloudtestderver.win `

![Domain purchase webpage](Screenshots/Domain_A.png)

### 2. Setup your domain through Cloudflare
If you bought your domain name from cloudflare then skip this stage but if you used a different vendor you need to transfer your domain name to cloudflare. Open [Cloudflare Dashboard](https://dash.cloudflare.com/) under the domain segment to configure.

![Domain setup](Screenshots/Domain_B.png)

### 3. Setup a tunnel which links domain to locally hosted API
On the menu select ` Networking -> Tunnels ` where you'll create a tunnel and link it to your localhost using the port used to run your middleware API

![Domain Tunnel Setup](Screenshots/Tunnel_A.png)

### 4. Run your local middleware API
After setting up your tunnel you need to run the middleware(The code provided).<br>
**Note:** Before running your middleware open the ` T24Api.py ` file and confirm that the ` baseURL ` is configured right for your T24 environment and also run T24.

To run the middleware you need to:
 1. Install [Python](https://www.python.org/downloads/)
 2. Install Fast API using the command: ` pip install "fastapi[standard]" `
 3. Download the files in this repository
 4. Run the middleware using the command: ` fastapi dev main.py `

If your middleware runs successfully it will show an output similar to the screenshot below

![Middleware](Screenshots/Middleware_A.png)

## USSD API setup
The USSD API provider used in this project is [Africa's Talking](https://africastalking.com/).<br> For the USSD to work you need to select ` USSD -> Create channel ` after setting up your account.<br>
Creating a channel lets you select the the USSD code and callback URL.<br>

**Note:** The callback url should be the domain you bought and setup when hosting the middleware.

<img at="USSD channel" src="Screenshots/USSD_A.png" height="400">

The USSD provided is for testing purposes only and only works on simulator. Launch the simulator to test the USSD and whether the request reach you hosted middleware. The USSD dialed in the emulator is the exact same we selected when creating the channel above.

<img at="USSD Simulator" src="Screenshots/Ill_A.png" height="400">

To understand how the middleware code interacts with the USSD API view the [USSD API Documentation](https://developers.africastalking.com/docs/ussd/handle_sessions)

## T24 API Setup
This project uses a simple Enquiry API which had already been setup in a previous [Webservice API project](https://github.com/Mr-G254/T24-Webservice-API). Click on the link and Navigate to the **` T24 Enquiry  and version setup `** only view the **` Customer Accounts Enquiry API `** and also checkout the **` Workbench API Setup `**

## Virtual Machine setup and Firewall configuration
I ran T24 on a windows virtual machine in order to seperate the environments. For T24(running on virtual machine) to be accesible by the middleware(running on the host machine) the following configurations had to br done: 

### 1. Netwotk adapter configuration
The network adapter configuration I chose was Host-only which sets up a private network between the virtual machine and the host machine.

**Advantage of Host-only configuration:** The virtual machine retains one IP adresses which doesnot change even when the virtual machine is restarted. This is because it does not get its IP address from the router DNS.

**Disadvantage of Host-only configuration:** Under this configuration the virtaul machine cannot access the internet.

![Network Adapter configuration](Screenshots/Network.png)

### 2. Firewall configuration (Inbound connection setup)
For T24 to be accessible by other devices within the same network, one needs to setup the firewall and create an inbound connection rule. Below is an illustration: 

| Step A | Step B | Step C |
| :---: | :---: | :---: |
| ![Step A](Screenshots/Firewall_A.png) | ![Step B](Screenshots/Firewall_B.png) | ![Step C](Screenshots/Firewall_C.png) |

| Step D | Step E | Step F |
| :---: | :---: | :---: |
| ![Step D](Screenshots/Firewall_D.png) | ![Step E](Screenshots/Firewall_E.png) | ![Step F](Screenshots/Firewall_F.png) |

**NOTE:** <br>
-> The port selected in step B should be similar to the port on which T24 is running <br>
-> Bind your localhost to your device IP when running T24 ny using the command: <br> 
``` standalone.bat -c standalone-full.xml -b 0.0.0.0 ``` <br>
This makes it possible to access the T24 from a different external device by using the T24 running device IP and port in the format: ` <Device IP>:<Port> `