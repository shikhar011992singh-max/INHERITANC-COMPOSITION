class BaseChai:  #INHERITANCE STARTS..
      def __init__(self,type_):
            self.type = type_

      def prepare(self):
            print(f"Preparing {self.type} chai....")

class MasalaChai(BaseChai):
      def add_spices(self):
            print("adding cardomom, ginger.")

class ChaiShop: # COMPOSITION STARTS..
      chai_cls = BaseChai  # "cls" = CLASS rename for temporary basis
      
      def __init__(self):
            self.chai = self.chai_cls("regular")

      def serve(self):
            print(f"serving{self.chai.type} chai in shop")
            self.chai.prepare()

class Fancychaishop(ChaiShop):
      chai_cls = MasalaChai

shop = ChaiShop()
fancy = Fancychaishop()
shop.serve()
fancy.serve()
fancy.chai.add_spices()
