<h1>How To Generate Cache Busters Using cache-buster-generator.py</h1>

```
└─$ python3 cache-buster-generator.py -h     
usage: cache-buster-generator.py [-h] -n NUMBER

Generate unique alphanumeric cache busters.

options:
  -h, --help            show this help message and exit
  -n NUMBER, --number NUMBER
                        Number of unique cache busters to generate
 ```                                                                                                                                      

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
