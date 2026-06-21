import datetime as dt

#--------------------------------------#
#TARGET METADATA
#--------------------------------------#
TARGET_URLS = [
                #freeessays.cc (url, webpage name)
                ('http://www.freeessays.cc/db/40/religion/index.shtml', 
                'freeessays.cc'
                ),
    
               ('http://www.123helpme.com/search.asp?text=Religion', 
                '123helpme.com'
                )]

TO_DATE = dt.datetime(2010, 1, 1)


#--------------------------------------#
#FILE PATHS
#--------------------------------------#
SNAPSHOTS_CSV = 'data/snapshot_url.csv'
ESSAY_LINKS_CSV = 'data/raw_essay.csv'


#--------------------------------------#
#FULL XPATHS FOR freeessays.cc
#--------------------------------------#
FREE_ESSAYS_LIST_OF_ESSAYS = "/html/body/center/table/tr[5]/td[3]/center/table/tr[5]/td/table/tr/td[2]"
FREE_ESSAYS_ESSAY_BODY = ""

#--------------------------------------#
#FULL XPATHS FOR 123helpme.com
#--------------------------------------#
HELPMEDOTCOM_ESSAY_BODY = ""