from bs4 import BeautifulSoup
import urllib.request as req


class up1:

    def __init__(self, guild):
        self.guild_id = guild.g_id()
        self.guild_wid = guild.g_wid()
        self.soup = None

    def get_guild_one(self, num):
        page = num
        url = "https://maplestory.nexon.com/Common/Guild?gid=%d&wid=%d&orderby=1&page=%d"
        res = req.urlopen(url % (self.guild_id, self.guild_wid, page)).read()
        self.soup = BeautifulSoup(res, 'html.parser')
        a=[]
        p = self.soup.findChildren("td")
        if p!=None:
            for i in range(len(p)):
                if (i % 5) == 1:
                    a.append(p[i].text.strip("\n").split("\n")[0])
                if (i % 5) == 2:
                    a.append(p[i].text.strip("\n"))
        return a
