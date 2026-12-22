import re

class TextNormalization:
    def __init__(self,data):
        import re
        if type(data) == str:
            self.data = data
        else:
            print('Invalid data type')
            exit()

    def remove_html_tags(self)->str:
        self.data = re.sub(r'</?[a-zA-Z0-9]+>','',self.data)

    def remove_URLs(self)->str:
        self.data = re.sub(r'https?://www\.[a-zA-Z0-9]+\.[a-zA-Z0-9]{2,}',"",self.data)

    def lower_case(self)->str:
        self.data = self.data.lower().strip()

    def expand_contractions(self) ->str:
        import contractions
        self.data = contractions.fix(self.data)

    def handling_emoji(self)->str:
        import emoji
        try:
            options = int(input(
                ''' Select option
                    Replace - option 1
                    Text emoji - option 2
                    '''))
            if options == 1:
                self.data = emoji.replace_emoji(self.data,'')
            elif options == 2:
                self.data = emoji.demojize(self.data)
            else:
                raise ValueError('Invalid option')
        except Exception as e:
            print(f'Error : {e}')

    def correct_spelling(self)->str:
        from textblob import TextBlob
        self.data = str(TextBlob(self.data).correct())

    def remove_duplicate_content(self) ->str:
        contents = self.data.split('.')
        data = []
        for i in contents:
            if i not in data:
                data.append(i)
        self.data =' '.join(data)

    def remove_punctuations(self) ->str:
        import string
        punc = string.punctuation
        self.data = re.sub(f'[{punc}]','',self.data)

    def remove_whitespaces(self) ->str:
        self.data = re.sub(r'\s+',' ',self.data)

    def tokenize(self) -> str:
        import nltk
        from nltk.tokenize import word_tokenize,sent_tokenize
        option = input('''
                    select option 
                    1.word 
                    2.sent''')
        if option == 'word':
            self.data = word_tokenize(self.data)
        elif option == 'sent':
            self.data = sent_tokenize(self.data)
        else:
            print('Invalid option')
        
    



