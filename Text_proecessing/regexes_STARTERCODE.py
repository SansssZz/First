
# COM6115: Text Processing
# Regular Expressions Lab Class

import sys, re

#------------------------------

testRE = re.compile('(logic|sicstus)', re.I) #RE this matches 'logic' or 'sicstus', case insensitive
testHT = re.compile(r'(<.*?>)', re.I)

#------------------------------

with open(r'C:\Users\Sans\Desktop\python\Text_proecessing\RGX_DATA.html') as infs: 
    linenum = 0
    for line in infs:
        linenum += 1
        if line.strip() == '':
            continue
        print('  ', '-' * 100, '[%d]' % linenum, '\n   TEXT:', line, end='')
    
        m = testRE.search(line)
        if m:
            print('** TEST-RE:', m.group(1))
            
        m = testHT.search(line)
        if m:
            print( "TAG:", m.group(1) )

#        mm = testRE.finditer(line)
#        for m in mm:
#            print('** TEST-RE:', m.group(1))

