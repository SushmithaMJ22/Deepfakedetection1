class Example:
    a=5
    @classmethod
    def change(cls,a):
        cls.a=a
print(Example.a)
Example.change(2)
print(Example.a)
        