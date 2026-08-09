
# MultipleInheritance - When a child call multiple parent and inherit data.

class A:
   print("Welcome to inside variable A.\nCongrate")
class B:
   print("Welcome to inside variable B\nCongrate.")
class C(A,B):                                          #Inherit A,B class in class 'C'.
    print("Welcome to inside variable C\nCongrate.")

C1=C()                            # Object
C1.varC
C1.varB
C1.varA
