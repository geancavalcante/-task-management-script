class consulation:
    def create(self, index : int, *args):
        pass

    def read(self, element: int):
        pass

    def update(self, element: int, field, data):
        pass

    def delite(self, element: int):
        pass


class DataBase(consulation):

    def __init__(self):
        
        self.database = {

            "produtos": {
                "Nome": [],
                "Quantidade": [],
                "Valor": []
            },

            "movimentacoes":{
                "Produto": [],
                "Tipo": [],
                "Quantidade": [],
                "Data": []

            }            
        }
  
    def create(self, index: int, *args):
        pass

    def read(self, index : int, *args):
        pass

    def update(self,index: int, *args):
        pass

    def delite(self, index: int, *args):
        pass


       

        

