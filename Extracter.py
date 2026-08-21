import spacy #spacy is an external python library made for nlp
from spacy.matcher import PhraseMatcher
#matcher: module in spacy library which contains tools for finding pattern in text
#PhraseMatcher : It is a SpaCy tool that looks for specific words or phrases in text.
from Preprocessing import preprocess_text
from Knowledge_base import LANGUAGES, TECHNOLOGIES, SKILLS


class RecruitmentExtractor:

    def __init__(self):

        self.nlp = spacy.blank("en")

        #self:current to the object
        #nlp:variable of the object
        #spacy.blank creates a new empty NLP pipeline
        #NLP pipeline: is a series of steps that text goes through so a computer can work with 
        #it
        
        # Create one combined dictionary
        self.knowledge_base = {
            "LANGUAGE": LANGUAGES,
            "TECHNOLOGY": TECHNOLOGIES,
            "SKILL": SKILLS
        }

        # Create PhraseMatcher
        self.matcher = PhraseMatcher(
            self.nlp.vocab,
            attr="LOWER"
        )
        #matcher is an attribute of the object of the class
        # PhraseMatcher is the class provided by Spacy.
        #self.matcher is the reference that stores the object
        #vocab is an attribute of the SpaCy NLP object which contain information about 
        # words/tokens that refers to a vocabulary object
        #self.nlp.vocab is an object that is being passed to the PhraseMatcher constructor
        # Add keywords from our dictionaries
        for category, dictionary in self.knowledge_base.items():
        #This is a for loop that goes through the items in our knowledge_base dictionary.
        # .items() is a dictionary method which helps in accessing both key and value together
            patterns = [ 
                self.nlp.make_doc(keyword)
                for keyword in dictionary.keys()
                        ]
            #make_doc() is a method provided by SpaCy which take some text and turn it into a 
            # SpaCy Doc object.PhraseMatcher expects its patterns in SpaCy's Doc format.
            self.matcher.add(category, patterns)
            # .add(...) is a method of PhraseMatcher class.Its work is to add a group of patterns 
            # to the matcher and give that group a name.
    def extract(self, text):

        # Step 1: Clean the input
        cleaned_text = preprocess_text(text)

        # Step 2: Convert text into SpaCy Doc
        doc = self.nlp(cleaned_text)
        #Processes the cleaned text using my SpaCy NLP pipeline.
        #doc is reference to the Spacy Doc object
        # Step 3: Find matching keywords
        matches = self.matcher(doc)
        #doc containes the processed resume while self.matcher contains all the patterns from the dictionary
        languages = []
        technologies = []
        skills = []

        # Step 4: Process matches
        for match_id, start, end in matches:

            category = self.nlp.vocab.strings[match_id]
         #vocab.strings lets us convert the ID back into the original string.
            matched_text = doc[start:end].text.lower()

            # Find original display name from knowledge base
            value = self.knowledge_base[category][matched_text]

            if category == "LANGUAGE":
                languages.append(value)

            elif category == "TECHNOLOGY":
                technologies.append(value)

            elif category == "SKILL":
                skills.append(value)

        # Step 5: Remove duplicates
        languages = list(dict.fromkeys(languages))
        technologies = list(dict.fromkeys(technologies))
        skills = list(dict.fromkeys(skills))

        # Step 6: Return result
        return {
            "Skills": skills,
            "Technologies": technologies,
            "Languages": languages
        }