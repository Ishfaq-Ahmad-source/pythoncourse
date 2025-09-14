"""Private attributes and methods are means to be used only within the class and are not accessible from outside
of Class """
class Account:
    def __init__(self, acc_name: str = "Qazi_ishfaq", acc_pass: str = "r53df4r") -> None:
        self.acc_name = acc_name
        self.__acc_pass = acc_pass   # private attribute

    def get_password(self) -> str:
        return self.__acc_pass # Safely return the account password (not recommended in real apps)
    def __str__(self) -> str:
        return f"Account(name='{self.acc_name}', password='******')"

if __name__ == "__main__":
    s1 = Account(acc_name="Qazi_ishfaq", acc_pass="r53df4r")
    print(s1.acc_name)
    print(s1.get_password()) # Here we used getter function
