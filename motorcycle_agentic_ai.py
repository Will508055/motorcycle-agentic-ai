import sys
import ollama
import tools as t
import tool_descriptions as td

if __name__ == '__main__':
    question = input("Ask a question about the 2026 Indian Scout Bobber, Sport Scout RT, or Super Scout motorcycle: ")

    while question.lower() not in ['exit', 'quit', 'end', 'stop', 'no']:

        response = ollama.chat(
            model='llama3.1',
            messages=[
                {'role': 'user', 'content': question}
            ],
            tools=td.tools
        )

        # list of functions called by the LLM (function types)
        functions_called = response['message']['tool_calls']

        #list of function names called by the LLM (string types)
        function_names = [function_called['function']['name'] for function_called in functions_called]

        if len(functions_called) > 0:
            context = ''
            for function_called in functions_called:
                arguments = function_called['function']['arguments']
                index = t.function_names.index(function_called['function']['name'])
                if function_called['function']['name'] == 'motorcycle_prices':
                    # pass the motorcycle search term as an argument
                    context += t.functions[index](**arguments) + '\n'
                else:
                    # 'info' functions do not require arguments
                    context += t.functions[index]() + '\n'
            final_response = ollama.chat(
                model='llama3.1',
                messages=[
                    {'role': 'user', 'content': question},
                    {'role': 'tool', 'name': 'added_context', 'content': context}
                    ]
            )
            print(f'LLM used the tool(s): {function_names} for the following response:')
            print(final_response['message']['content'])
        else:
            print('LLM did not use any tool for the following response:')
            print(response['message']['content'])
            
        question = input("Ask another question about the 2026 Indian Scout Bobber, Sport Scout RT, or Super Scout motorcycle: ")

    sys.exit(0)