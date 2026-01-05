# Import necessary libraries: openai for OpenAI API and ast for parsing strings
import os
import openai 
import ast
from dotenv import load_dotenv

load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")





# Function to generate a chatbot response using the GPT-3.5-turbo model
def chatgpt_response(prompt, model="gpt-3.5-turbo"):
    try:
        # Use OpenAI API to get a model response
        response = openai.ChatCompletion.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
        )
        # Extract and return the content of the response
        return response.choices[0].message["content"]
    except Exception as e:
        print(f"An error occurred while generating the response: {e}")
        return None

# Function to analyze a dream description
def analyze_dream(dream, user_responses):
    # Construct prompt for dream analysis
    prompt = f"""
        Conduct a comprehensive analysis of the following dream and the dreamer's responses to probing questions. 
        Dream Description: {dream}
        Dreamer's Responses: {user_responses}
        Please deliver the analysis in a well-structured JSON format, with the following keys:
        {{
            "Symbols and Themes": "Identification of symbols, objects, or themes in the dream and what they might represent.",
            "Interpretation":"Interpretations of what the dream might means, based on the elements and symbols identified.",
            "Summary": "Text summarizing the dream Interpretation",
            "Contextual Insights": "Information on how symbols of the dream may relate to events or experiences in the dreamer's waking life or general happenings.",
            "Emotional Analysis": "A look at the emotions experienced during the dream, upon waking and explained in the questions, and what they might indicate about the dreamer's emotional state.",
            "Subconscious Messages": "Ideas on what the dreamer's subconscious might be trying to communicate.",
            "Actionable Advice": "Practical steps or advice based on the dream",
        }}
    """

    response_str = chatgpt_response(prompt)
    print(response_str)
    try:
        # Attempt to convert the response string to a Python dictionary
        return ast.literal_eval(response_str)
    except Exception as e:
        print(f"Error parsing response into JSON: {e}")
        return response_str


# Function to generate relevant questions based on a dream description
def generate_questions(dream):
    # Construct prompt for generating questions
    prompt = f"""
    Dream: {dream}
    
        1. Return a valid Python List with a few Questions between 10 to 25 Explained in the 2nd Point.
        2. Based on the context of the dream, you should ask questions first to catch following things from the dream. Only if any of these are mentioned in the dream, you should ask some questions inquiring about these and the dream symbols(names, people, nouns etc).  The questions should be relevant and focused for better dream analysis. the categories are listed below, please give 2 to 5 questions around each category if it is mentioned in the dream. For example, skip questions of point 4 if there is no mention of a location/place in the dream.
        Here are the categories in each point given below. First three points are important and they should be included in all dreams regardless of their presence in the dream.
        
        1. Emotions: Do you have any specific feeling about this dream, if yes than describe your feeling? 
        2. Day Residue: ask if any of the dream event or symbol represent something from recent daily activities? if yes then what and how? 
        3. Word Association: what do they associate each symbol with or if there is any word that comes into their mind on the mention of that symbol?  one question for each symbol.
        4. location: in this dream, were you in a specific place?
        5. people: ask about the if they know the people in the dream if a relation is not mentioned already. ask about the kind of relationship the dreamer has with the people in the dream. if the dream mentions a stranger ask if they have seen them anywhere before.
        in case of strangers dont ask such questions. Note: dont ask this question if the dream has no mention of people in it.
        6. Abnormality: Was there anything unusual about any of these symbols? Maybe abnormally sized, odd color, out of place, orsomething else?         
        7. Actions: if someone acts in dream or reacts to something ask questions about it.
        8. Animals: if the dream has any animals ask some relevant questions about the animal.
        9. Texture/color: do you think about the color/ texture of the symbols? Note: ask only if any symbol has any color or texture.
        10. setting (time/lighting/day/night): ask what was the time in the dream if necessary for analysis. 
        11. setting (outdoor/indoor): Ask about indoor or outdoor settings, weather, terrains, etc. note: only if necessary for analysis.
        12. state/condition: Ask about the state or condition of dream symbols. 

        Do not ask more than 4 questions of one category, Dont repeat similar questions.
        Dont ask questions like: "did the dream mention any ..." 
        Ask questions about symbols to be explained if their is any ambiguity.
        Ask only relevant questions that are actually helpful for the AI to analyze the dream meaning.
        
        Note: These questions will be used in my python application, so they should be in a Python list, and there 
        should be no extra information in the response.
    """

    print(prompt)
    response_str = chatgpt_response(prompt)
    print(response_str)

    try:
        # Attempt to convert the response string to a Python list
        return ast.literal_eval(response_str)
    except (ValueError, SyntaxError) as e:
        # In case of failure, attempt to rectify
        prompt = f"""
            Questions:{response_str}
            please make a valid python list from above questions.
            which can be used in ast.literal_eval(response_str)
        """
        response_str = chatgpt_response(prompt)
        try:
            return ast.literal_eval(response_str)
        except (ValueError, SyntaxError) as e:
            print(f"The response from the GPT-4 model was not a valid Python list: {e}")
            return []

# Main execution code in case of console based testing
# if __name__ == '__main__':
#     # Get user input for the dream description
#     dream_description = input("Enter Your Dream: ")
#     # Generate questions based on the dream description
#     questions_list = generate_questions(dream_description)
#
#     # Collect user responses to the generated questions
#     user_answers = {}
#     if questions_list:
#         for idx, question in enumerate(questions_list):
#             user_input = input(f"{idx + 1}: {question}\n")
#             user_answers[f"question_{idx + 1}"] = question
#             user_answers[f"answer_{idx + 1}"] = user_input
#
#     # Analyze the dream based on the description and user responses
#     dream_analysis_result = analyze_dream(dream_description, user_answers)
#     print(dream_analysis_result)
