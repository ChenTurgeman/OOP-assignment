''' סעיף א '''
class Dog:
    def speak(self):
        return "Woof"
    
class Cat:
    def speak(self):
        return "Meow"
    
animals = [Dog(), Cat()]
for animal in animals:
    print(animal.speak())

''' סעיף ב 
משמעות המשפט היא שפייתון לא בודקת איזה סוג האובייקט, היא רק בודקת האם הוא יודע לבצע את הפעולה שביקשת ממנו. 
בדוגמה שלי: פייתון לא בדקה האם המשתנה הוא מסוג Dog או Cat
פייתון בדקה האם לאובייקט הזה יש פונקציה (מתודה) בשם speak
'''

''' סעיף ג '''
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "Woof"
    
class Cat(Animal):
    def speak(self):
        return "Meow"
    
animals = [Dog(), Cat()]
for animal in animals:
    if isinstance(animal, Animal):
        print(animal.speak())

''' סעיף ד 
רב-צורתיות היא כתיבת קוד שאפשר להשתמש בו הרבה פעמים.
המטרה: ליצור קוד יותר כללי וגמיש - קוד שאינו תלוי בסוג הספציפי של האובייקט ובכך להימנע מקוד שמכוון למקרה אחד בלבד.
התוצאה: להעלות את רמת הקוד: תכונות של קוד טוב - 1. יכולת הרחבה.
2. יכולת תחזוקה.
3. יכולת לעבור בדיקות.
4. יכולת להעביר חלקים למקום אחר (מודלריות).
'''