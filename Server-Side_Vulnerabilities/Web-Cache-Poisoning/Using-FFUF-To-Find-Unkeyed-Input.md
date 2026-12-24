<h1>Using FFUF to Identify Unkeyed Inputs</h1>

**You don't necessarily need Param Miner to find unkeyed inputs. You can use FFUF with multiple variables.**

-Test whether any of the headers cause your input to be reflected in the HTTP Response. Obviously, input reflection is not the only way to identify an unkeyed input, so don't stop testing if this doesn't work.

-You can also test for differential responses. If you usually get a response size of 1070, this likely means the input is not unkeyed. Filter on sizes, words, response times, and lines until you get a different response with
one of your headers.

## 1. You need a variable for the list of headers you want to test

```
└─$ head -n 10 /home/redacted/Bug_Bounty/SecLists/Fuzzing/capitalized-list-of-headers-to-test-for-unkeyed-inputs.txt 
Accept
Accept-Charset
Accept-Encoding
Accept-Language
Accept-Ranges
X-Middleware-Subrequest
Access-Control-Allow-Credentials
Access-Control-Allow-Headers
Access-Control-Allow-Methods
Access-Control-Allow-Origin
```

## 2. You also need a variable for the list of cache busters in order to give each request a unique cache buster

```
└─$ python3 cache-buster-generator.py -n 1219
Generated 1219 unique cache busters.
Saved to: cache-busters.txt
```                                                                                                                                     

```
└─$ head -n 10 cache-busters.txt
tFDQGAvc8Q1cbc1Y
tw9Lrcz5gVcTFUF0
sbodko6rx0NnCEzK
qeX89vzhKRv0i9qK
j0wdcyLetwQQ2i6B
ucvW3STu5JiS9wdT
OifrZMgs3nUmPOaP
IYWVtfx4n11ELLSe
DqE9PHMRCc5lBbma
OewvJQinFn6J8YwJ
```

## 3. Use FFUF to Identify Headers That Reflect Your Input Into The Response

└─$ ffuf -request ffuf-request.txt -w /home/redacted/Bug_Bounty/SecLists/Fuzzing/capitalized-list-of-headers-to-test-for-unkeyed-inputs.txt:UNKEYEDZ -w cache-busters.txt:BUSTERZ -mr 'example69420.com' -t 10 -p .1 -mode pitchfork                           

```
        /'___\  /'___\           /'___\       
       /\ \__/ /\ \__/  __  __  /\ \__/       
       \ \ ,__\\ \ ,__\/\ \/\ \ \ \ ,__\      
        \ \ \_/ \ \ \_/\ \ \_\ \ \ \ \_/      
         \ \_\   \ \_\  \ \____/  \ \_\       
          \/_/    \/_/   \/___/    \/_/       

       v2.1.0-dev
________________________________________________

 :: Method           : GET
 :: URL              : https://0a2500630367b4f78158de03006f004c.h1-web-security-academy.net/?BUSTERZ
 :: Wordlist         : UNKEYEDZ: /home/redacted/Bug_Bounty/SecLists/Fuzzing/capitalized-list-of-headers-to-test-for-unkeyed-inputs.txt
 :: Wordlist         : BUSTERZ: /home/redacted/Bug_Bounty/PortSwigger/cache-busters.txt
 :: Header           : Host: 0a2500630367b4f78158de03006f004c.h1-web-security-academy.net
 :: Header           : User-Agent: redacted
 :: Header           : UNKEYEDZ: example69420.com
 :: Follow redirects : false
 :: Calibration      : false
 :: Timeout          : 10
 :: Threads          : 10
 :: Delay            : 0.10 seconds
 :: Matcher          : Regexp: example69420.com
________________________________________________

[Status: 200, Size: 5978, Words: 2153, Lines: 94, Duration: 178ms]
    * BUSTERZ: LbMwZ5MpqCPqotr9
    * UNKEYEDZ: X-Host

:: Progress: [1219/1219] :: Job [1/1] :: 9 req/sec :: Duration: [0:02:24] :: Errors: 3 ::
```
