class Books:
    def __init__(self,books:dict):
        self.books = books

    def add_book(self,bookname,bookarea,areax,areay):
        try:
            a = self.books[bookarea]
        except:
            self.books[bookarea] = []
        self.books[bookarea].append({"name:":bookname,"x":areax,"y":areay})
    
    def print_dict(self,mdict:dict):
        namex = 0
        areax = 0
        for bks,nm in mdict.items():
            if len(nm) > areax:
                    areax = len(nm)
            for bk in bks:
                if len(bk["name"]) > namex:
                    namex = len(bk["name"])
        