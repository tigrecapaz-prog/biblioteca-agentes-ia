<!-- Convertido desde: OWASP_SG_6_Sep_2023_The_new_OWASP_Top_10_API_Security_2023.pdf (52 páginas) -->



**Session 1: The new OWASP Top 10 API Security 2023** 

**James Lee   | Security Solutions Architect  | F5** 

**API Security is in the Grey area…** API Owners and SecOps 

##### **SecOps** 



- Responsible for the organization’s security policy and compliance 

- Operating security policies in NG F/W, WAF, and Anti-Virus 

- Managing all alerts, including FPs and FNs 

- Normally, SecOps provides the guideline of API security to API owners but they don't have control and visibility of API G/W or API management. 

##### **API Owners (Dev Team)** 



- Responsible for designing the business logic with APIs 

- Operating API G/W, API management and required IAM(Identity and Access Management) for APIs 

- API Owners are not considered security experts. 

- Normally, API Owners manage the API G/W policies and code-level security but do not manage the organization-wide security policy or compliance. 



**2** ©2022 F5 

**N E W O W A S P A P I T O P 1 0 - 2 0 2 3** 

## **OWASP API Top 10 - 2019** 



<!-- Start of picture text -->
Broken Object Level Authorization<br>Access Control<br>Broken User Authentication<br>Excessive Data Exposure<br>Lack of Resource & Rate Limiting<br>Broken Function Level Authorization<br>Network Security<br>Mass Assignment<br>Security Misconfiguration<br>Injection<br>Improper Assets Management<br>App Security<br>Insufficient Logging & Monitoring<br>OWASP API Top 10<br><!-- End of picture text -->



**3** ©2022 F5 

**N E W O W A S P A P I T O P 1 0 - 2 0 2 3** 

## **OWASP API Top 10 - 2023** 

Broken Object Level Authorization Broken User Authentication Excessive Data Exposure Lack of Resource & Rate Limiting Broken Function Level Authorization Mass Assignment Security Misconfiguration Injection Improper Assets Management Insufficient Logging & Monitoring 

Broken Object Level Authorization Broken Authentication Broken Object Property Level Authorization Unrestricted Resource Consumption Broken Function Level Authorization Unrestricted Access to Sensitive Business Flows Server Side Request Forgery Security Misconfiguration Improper Inventory Management Unsafe Consumption of APIs 



**4** ©2022 F5 

**N E W O W A S P A P I T O P 1 0 - 2 0 2 3** 

## **OWASP API Top 10 - 2023** 

API1. Broken Object Level Authorization API2. Broken Authentication API3. Broken Object Property Level Authorization API4. Unrestricted Resource Consumption API5. Broken Function Level Authorization API6. Unrestricted Access to Sensitive Business Flows API7. Server Side Request Forgery API8. Security Misconfiguration API9. Improper Inventory Management API10. Unsafe Consumption of APIs 



**Access Control** 

**Network Security App Security** 



**5** ©2023 F5 

**N E W O W A S P A P I T O P 1 0 - 2 0 2 3** 

## **How Can You Comply with the new OWASP 2023?** 





**6** ©2023 F5 

**N E W O W A S P A P I T O P 1 0 - 2 0 2 3** 

## **Guidelines of the new OWASP API Top 10 - 2023** 



<!-- Start of picture text -->
• Blocking ToR IPs, CORS  • API key, Human/Non-<br>configuration, redirection  human detection and<br>handlings and etc OpenAPI validation<br>Do not<br>Follow<br>underestimate<br>Principles<br>weak configs<br>Use proactive<br>security when  Always verify<br>it's available<br>• Rate limiting, Bot  • Verify the data and<br>detection, SSRF  privilege. Even the one<br>detection and etc.  from the trusted partners<br><!-- End of picture text -->



**7** ©2023 F5 

# **API Security Maturity Model** 

**8** ©2022 F5 

###### **A P I S E C U R I T Y M A T U R I T Y M O D E L** 

## **API Security Maturity Model** 





**9** ©2023 F5 

###### **A P I S E C U R I T Y M A T U R I T Y M O D E L** 

## **API Security Maturity Model** 

**10** ©2023 F5 



###### **A P I S E C U R I T Y M A T U R I T Y M O D E L** 

## **API Security Maturity Model** 



<!-- Start of picture text -->
Behavioral detection<br>Predictive Security - Using A.I./ML<br>detection<br>- API Discovery<br>- Bot Protection<br>Proactive Security<br>- WAF Protection<br>OAuth Access Control<br>API G/W<br>Traffic management<br>Reactive Security<br>Basic Authentication(API Key)<br>Understanding the importance<br>of the ‘API Security’<br>Level 1 Level 2 Level 3 Level 4 Level 5<br><!-- End of picture text -->



**11** ©2023 F5 

**A P I S E C U R I T Y M A T U R I T Y M O D E L** 

## **Reactive vs Proactive vs Predictive** 

||**Reactive**|**Proactive**|**Predictive**|
|---|---|---|---|
|**Premise**|•<br>Reactive cyber security introduces<br>defending against attacks that<br>have already happened.|•<br>Proactive cyber security involves<br>identifying and addressing security risks<br>before an attack occurs.|•<br>Using contextual analysis to<br>identify threats before they<br>become incidents|
|**Examples**|•<br>Adding IPs to Deny-list after 10<br>failed logon attempts|•<br>Payload inspection by a WAF/WAAP|•<br>Behavioral – Malicious or<br>Suspicious user and API<br>client detection|
|**Benefits**|•<br>Stop-gap when all controls fail|•<br>Real runtime protection|•<br>Advance warning and<br>protection|
|**Powered By**|•<br>Logs and telemetry data indicating<br>attacks|•<br>Real time analysis of traffic|•<br>Machine learning on<br>telemetry data|
|**Gartner**<br>**Maturity Model**<br>**Levels**|•<br>Level 1 ~ Level 3|•<br>Level 4|•<br>Level 5|





**12** ©2023 F5 

**A P I S E C U R I T Y M A T U R I T Y M O D E L** 

## **API Security Maturity Model at Runtime** 



<!-- Start of picture text -->
Predictive<br>Security Continuous Improvement<br>Using AI/ML to reduce<br>False Positive and<br>Proactive  improve accuracy<br>Security<br>Reactive<br>Security<br><!-- End of picture text -->



**13** ©2023 F5 



**Session 1: The new OWASP Top 10 API Security 2023 API8:2023 – Security Misconfiguration** 

### **API8: Security Misconfiguration** 

**Security misconfiguration vulnerabilities occur when an API component is susceptible to attack due to a misconfiguration or nonsecure configuration** 

   - An F&B outlet had an API not meant for external users exposed putting PII information for 100 Million users at risk 

   - Attacker used brute force to detect the vulnerable API endpoint 

- API Inventory/ documentation incomplete or missing 

- APIs don’t conform to OpenAPI specifications 

- Authentication token includes insecure configuration 

- • PII data exists in the JWT or API request body 

- CORS misconfiguration 



_<u>Source: samcurry.net</u>_ 



**15** ©2023 F5 

**API8: Security Misconfiguration** Examples 

**Case#01.** 

• An attacker finds the .bash_history file under the root directory of the server, which contains commands used by the DevOps team to access the API. 

**Case#02.** 

- An attacker finds some API endpoints that are accessible from the internet but don’t have the authentication mechanism. 

**Case#03.** 

- Some API endpoints include potentially critical data in their token or header or body, and an attacker can exploit those data potentially. 



**16** ©2023 F5 

## **API8: Security Misconfiguration** How to Stop the Security Misconfiguration 





**17** ©2023 F5 

## **API8: Security Misconfiguration** 

How to Stop the Security Misconfiguration 

#### **OpenAPI Spec Validation** 

#### **Strong AuthN/AuthZ** 

- It is always recommended to enable OpenAPI validation to perform a basic schema validation for your APIs. 

- Need to consider strong authN/authZ methods for your APIs with standard-based protocols such as OAuth/OIDC or SAML. 

#### **Continuous Monitoring** 

**HTTP Methods Control** 

- Continuous assessment of the security effectiveness of API endpoints. 

- Enable only relevant HTTP methods for the specific API endpoints. 

#### **TLS Policy Setting** 

- Need to have the capability to set up the different TLS policies based on the backend apps’ requirements. 

#### **CORS Policy** 

- Need to configure the correct CORS settings in your apps. 



**18** ©2023 F5 

**API8: Security Misconfiguration** Protection#01 – CORS Configuration 

- _The webserver has a vulnerable CORS setting with the wildcard(*)._ 



**20** ©2023 F5 

**API8: Security Misconfiguration** Protection#01 – CORS Configuration 

- _In XC WAAP, a user can configure the CORS policy. In this case, ‘https://*.f5.com’ and ‘https://*.nginx.com’ are only allowed._ 



**21** ©2023 F5 

## **API8: Security Misconfiguration** 

Protection#01 – CORS Configuration 



<!-- Start of picture text -->
• By default, XC WAAP does not replace the server’s original<br>header.<br>• A user needs to remove the server’s original response using this<br>menu. Then, XC will respond with its CORS configuration.<br><!-- End of picture text -->



**22** ©2023 F5 

## **API8: Security Misconfiguration** 

Protection#01 – CORS Configuration 

- _Since the request includes the correct origin server in the header, XC responds accordingly._ 



**23** ©2023 F5 

**API8: Security Misconfiguration** Protection#01 – CORS Configuration 

- _Since the request has the ‘un-allowed’ origin server, XC WAAP does not respond accordingly. Thus, the request would be rejected in the user’s browser._ 



**24** ©2023 F5 

**API8: Security Misconfiguration** Protection#02 – TLS Configuration 

- _Users can configure TLS security level in XC WAAP. In this example, we set it to ‘Low’ which means the TLS1.0 is allowed._ 



**25** ©2023 F5 

## **API8: Security Misconfiguration** 

Protection#02 – TLS Configuration 

• _TLS v1.0 works correctly._ 



**26** ©2023 F5 

**API8: Security Misconfiguration** Protection#02 – TLS Configuration 

- _Setting the TLS level to ‘High’ means TLSv1.2+ and PFS will be only allowed._ 



**27** ©2023 F5 

## **API8: Security Misconfiguration** 

Protection#02 – TLS Configuration 



- _TLS v1.0 is NOT allowed in XC WAAP._ 



**28** ©2023 F5 

**API8: Security Misconfiguration** Protection#02 – TLS Configuration 



<!-- Start of picture text -->
• A user also can custom TLS settings in XC WAAP.<br>29 ©2023 F5<br><!-- End of picture text -->

**29** ©2023 F5 

**API8: Security Misconfiguration** Protection#03 – Continuous Monitoring 



<!-- Start of picture text -->
• With ‘Security Posture’ feature, XC can discover the potential misconfiguration of API endpoints.<br>• XC WAAP can discover any sensitive data in the API request or response.<br><!-- End of picture text -->

**30** ©2023 F5 

**API8: Security Misconfiguration** Protection#03 – Continuous Monitoring 

- _XC WAAP can discover the Shadow APIs, API authentication types, and their authentication state._ 

- _In this example, some APIs don’t have a proper auth mechanism(UnAuthenticated) and they’re Shadow APIs which means API is unknown to API owners._ 

- _Those APIs can be categorized as high-risky APIs potentially, and likely it happened because of ‘Security Misconfiguration’._ 



**31** ©2023 F5 

**API8: Security Misconfiguration** Protection#04 – Monitoring API Metrics 

- _XC WAAP is not just a security product, but it also provides detailed network and app performance data._ 

- _With monitoring for error rate or drop rate for the API endpoints, a user can find any potential service issues earlier._ 

**32** ©2023 F5 

## **API8: Security Misconfiguration** Protection#04 – Monitoring API Metrics 





**33** ©2023 F5 

## **API8: Security Misconfiguration** Protection#04 – Monitoring API Metrics 



**34** ©2023 F5 

## **API8: Security Misconfiguration** 

Protection#05 – OpenAPI Validation 



<!-- Start of picture text -->
• A user can configure the OpenAPI validation action with ‘Report’ and using<br>the feature as a ‘validator’ to find potential errors in API endpoint<br>implementation.<br><!-- End of picture text -->



**35** ©2023 F5 

## **API8: Security Misconfiguration** 

Protection#06 – HTTP Verbs Control 

- _A user can limit the HTTP methods, query and headers for specific API endpoints manually._ 



**36** ©2023 F5 

## **API8: Security Misconfiguration** 

Protection#06 – HTTP Verbs Control 



<!-- Start of picture text -->
• GET is allowed, but POST is blocked.<br><!-- End of picture text -->



**37** ©2023 F5 

## **API8: Security Misconfiguration** Protection#06 – HTTP Verbs Control 





**38** ©2023 F5 



**Session 1: The new OWASP Top 10 API Security 2023 API10:2023 – Unsafe Consumption of APIs** 

## **API10: Unsafe Consumption of APIs** 

**Developers tend to trust data received from 3rd party APIs, especially for APIs from wellknown companies. Thus, it sometimes has a lack of input validation and sanitization for those APIs.** 

- Does not properly validate and sanitize the data from 3rd party companies. 



- Blindly follows redirections. 

- No timeout mechanism with 3<sup>rd</sup> party APIs. 

- No limit the number of resources. 





**40** ©2023 F5 

**API10: Unsafe Consumption of APIs** How does it work? And why does it risky? 



<!-- Start of picture text -->
Map data gathered from 3 rd<br>party<br>Payment data gathered from 3 rd<br>party<br>Map service<br>Payment service<br>©2023 F5 Ride sharing Company - A<br><!-- End of picture text -->

**41** ©2023 F5 

**API10: Unsafe Consumption of APIs** How does it work? And why does it risky? 



**_C o m p r o m i s e d_** _Malicious data is being sent in response from 3Map data gathered from 3_<sup>_rd_</sup> _party API_<sup>_rd_</sup> _party Payment data gathered from 3_<sup>_rd_</sup> _partyMalicious data is being sent in response from 3_<sup>_rd_</sup> _party API Map service Payment service Ride sharing Company - A_ 

**42** ©2023 F5 

## **OWASP Recommendation** 





**43** ©2023 F5 

## **API10: Unsafe Consumption of APIs** How to Stop the ‘Unsafe Consumption of APIs’ 









<!-- Start of picture text -->
R e q u e s t s<br>N G F / W<br>R e q u e s t s<br>R e q u e s t s<br><!-- End of picture text -->







**44** ©2023 F5 

## **API10: Unsafe Consumption of APIs** How to Stop the ‘Unsafe Consumption of APIs’ 









**_M a l i c i o u s R e s p o n s e_** 

N G F / W 





**_R e q u e s t s_** 







**45** ©2023 F5 

## **API10: Unsafe Consumption of APIs** How to Stop the ‘Unsafe Consumption of APIs’ 



**_R e q u e s t s_** 



N G F / W 





**_R e q u e s t s_** 



**_R e q u e s t s_** 











**46** ©2023 F5 

**API10: Unsafe Consumption of APIs** How to Stop the ‘Unsafe Consumption of APIs’ 

#### **Secure Proxy for External API calls** 

- With proxy configuration with the custom script, reverse proxy can validate and sanitize the response data from external APIs. 

#### **OpenAPI Spec Validation** 

- With OpenAPI validation process, you can validate the response from 3<sup>rd</sup> party API vendors. 



**47** ©2023 F5 

## **API10: Unsafe Consumption of APIs** 

Protection#01 – Secure Proxy for External API calls 



- _The internal app can fetch the user’s data from the external company via API._ 



- _If the external company’s app is compromised, it could send malicious content._ 

- _In this example, the attacker put the SQLi payload in the ‘email’ field. If the internal app trusts the 3rd party company’s data without additional validation, this could cause the SQLi attack._ 

- _This example is the same example that OWASP described as ‘Scenario #1’._ 



**48** ©2023 F5 

## **API10: Unsafe Consumption of APIs** 

Protection#01 – Secure Proxy for External API calls 





<!-- Start of picture text -->
3 rd  Party Company<br>[api.external.com]<br>FQDN Node<br>{ Register the external<br>"email": "james@test.com", Proxy initiates the ‘Server-Side’  domain in the local DNS<br>"age": "32", access to the external company’s<br>"company": "F5" and resolve it to the VS IP.<br>} API endpoint.  Or adding it to the host file<br>of the app.<br>{<br>"email": "admin' OR 1=1--",<br>"age": "32",<br>"company": "F5" The internal app initiates access to<br>} VS: 10.1.1.55 the VS of the Proxy.<br>Proxy policy can validate the input data<br>from the external company.<br>A user accesses the<br>’Company A’ app.<br><!-- End of picture text -->



<!-- Start of picture text -->
Company - A<br><!-- End of picture text -->



**49** ©2023 F5 

## **API10: Unsafe Consumption of APIs** 

Protection#01 – Secure Proxy for External API calls 

- _If the received data is aligned with the defined format in the Proxy policy, the data is consumed as normal._ 

- _However, if the data format violates the defined format in the Proxy policy, Proxy reset the session._ 



**50** ©2023 F5 

## **API10: Unsafe Consumption of APIs** 

Protection#02 – OpenAPI Validation 



<!-- Start of picture text -->
3 rd  Party Company<br>[api.external.com]<br>Public DNS<br>Pool<br>Register the external<br>{{ domain in the local DNS<br>"email": "admin' OR 1=1--","email": "james@test.com",<br>"age": "32","age": "32", and resolve it to the API<br>"company": "F5""company": "F5"<br>}} G/W  VS IP. Or adding it to<br>the host file of the app.<br>If the response complies with the<br>OpenAPI response rule, API G/W  The request is forwarded to the 3 rd<br>The internal app initiates access to<br>accepts the response.  party company’s API endpoint  Proxy VS:<br>the API G/W  VS.<br>through the internet.   api.external.com<br>If the response violates the OpenAPI<br>response rule, API G/W reports or blocks<br>the response.<br>A user accesses the<br>’Company A’ app.<br>Proxy<br>Company - A<br><!-- End of picture text -->



**51** ©2023 F5 

## Web App and API Attack Pattern 



<!-- Start of picture text -->
DDoS<br>Bot Protection<br>Mobile App Protection Behavioral App Protection<br>WAF Access Control<br><!-- End of picture text -->

**52** ©2023 F5 



