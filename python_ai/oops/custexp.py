# class AgeError(Exception):
#     pass

# age=int(input("Enter the age :"))

# try:
#     if age <18:
#         raise AgeError("Age must be grt then 18")
    

# except AgeError as e:
#     print(e)
# class SalaryError(Exception):

#     def __init__(self, salary):
#         self.salary = salary

#     def __str__(self):
#         return f"Invalid Salary: {self.salary}"
    

# try:
#     salary = 5000

#     if salary < 10000:
#         raise SalaryError(salary)

# except SalaryError as e:
#     print(e)    

# if salary < 10000:
#     raise SalaryError(salary)    


class PromptTooLong(Exception):
    pass


class ModelNotLoaded(Exception):
    pass


try:

    prompt = "Explain Transformers"

    model_loaded = True

    if len(prompt) > 100:
        raise PromptTooLong(
            "Prompt exceeds allowed length."
        )

    if not model_loaded:
        raise ModelNotLoaded(
            "LLM model is unavailable."
        )

    print("Generating Response...")

except PromptTooLong as e:
    print(e)

except ModelNotLoaded as e:
    print(e)

else:
    print("Response Generated Successfully")

finally:
    print("Logging completed.")

