from langchain_core.messages import HumanMessage 
from langchain_groq import ChatGroq
from langchain.tools import tool 
from langchain.agents import create_agent
from dotenv import load_dotenv


load_dotenv()

@tool

def sum(a:float , b:float )-> str :
    """Cet outil permet de calculer la somme de 2 nombres """
    return f"The sum is {a + b }"

def multiplication(a:float , b:float )-> str :
    """Cet outil permet de calculer la multiplication de 2 nombres """
    return f"The result of {a} * {b}is {a * b }"


def division(a:float , b:float )-> str :
    """Cet outil permet de calculer la division de 2 nombres """
    if b==0:
        return "division impossible "
    return f"The result of {a} / {b}is {a / b }"

def soustraction (a:float , b:float )-> str :
    """Cet outil permet de calculer la multiplication de 2 nombres """
    return f"The result of {a} - {b}is {a - b }"

def main():
    model = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
    
    tools = [sum, multiplication,division,soustraction]
    
    agent_executor = create_agent(model , tools)
    
    print(" welcome Ms/Mr ! ")
    print(" ask whatever you want , I'm here for help ")
    print(" to exit type 'quit' ")
    
    while True:
        user_input = input(" \n You  : ").strip()
        
        if user_input.lower() == "quit":
            break 
        
        print(" \n Assistent : ", end ="")
        
        
        for chunk in agent_executor.stream(
            {"messages" : [HumanMessage(content=user_input)]},
            stream_mode="values"
        ):
            messages = chunk.get("messages" , [])
            
        if messages:
            print(messages[-1].content , end="")
            
        print()

if __name__ == "__main__":
    main()       