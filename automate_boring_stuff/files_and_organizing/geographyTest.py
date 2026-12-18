#! python3
import random,os


capitals ={'Algeria': 'Algiers', 'Angola': 'Luanda', 'Benin': 'Porto-Novo', 'Botswana': 'Gaborone', 'Burkina Faso': 'Ouagadougou',
 'Burundi': 'Gitega', 'Cabo Verde': 'Praia', 'Cameroon': 'Yaounde', 'Central African Republic': 'Bangui', 'Chad': "N'Djamena",
 'Comoros': 'Moroni', 'Congo, Democratic Republic of the': 'Kinshasa', 'Congo, Republic of the': 'Brazzaville',
 "Cote d'Ivoire": 'Yamoussoukro', 'Djibouti': 'Djibouti', 'Egypt': 'Cairo', 'Equatorial Guinea': 'Ciudad de la Paz',
 'Eritrea': 'Asmara', 'Eswatini': 'Mbabane', 'Ethiopia': 'Addis Ababa', 'Gabon': 'Libreville', 'Gambia': 'Banjul',
 'Ghana': 'Accra', 'Guinea': 'Conakry', 'Guinea-Bissau': 'Bissau', 'Kenya': 'Nairobi', 'Lesotho': 'Maseru',
 'Liberia': 'Monrovia', 'Libya': 'Tripoli', 'Madagascar': 'Antananarivo', 'Malawi': 'Lilongwe', 'Mali': 'Bamako',
 'Mauritania': 'Nouakchott', 'Mauritius': 'Port Louis', 'Morocco': 'Rabat', 'Mozambique': 'Maputo', 'Namibia': 'Windhoek',
 'Niger': 'Niamey', 'Nigeria': 'Abuja', 'Rwanda': 'Kigali', 'Sao Tome and Principe': 'São Tomé', 'Senegal': 'Dakar',
 'Seychelles': 'Victoria', 'Sierra Leone': 'Freetown', 'Somalia': 'Mogadishu', 'South Africa': 'Pretoria', 'South Sudan': 'Juba',
 'Sudan': 'Khartoum', 'Tanzania': 'Dodoma', 'Togo': 'Lomé', 'Tunisia': 'Tunis', 'Uganda': 'Kampala', 'Zambia': 'Lusaka', 'Zimbabwe': 'Harare'}


#creating a folder to hold the files that will be made
if not os.path.exists('C:\\Users\\PC\\Desktop\\coded\\Capitals'):
    os.mkdir('C:\\Users\\PC\\Desktop\\coded\\Capitals')
os.chdir('C:\\Users\\PC\\Desktop\\coded\\Capitals')

#creating a quiz file with corresponding answer file(20 variants)
for quizNum in range(20):
    quizFile = open(f'capitalsquiz{quizNum+1}.txt', 'w')
    answerKeyFile = open(f'capitalsquiz_answers{quizNum+1}.txt', 'w')

    #writing the header for each quiz file
    quizFile.write('Name:\n\nDate:\n\nPeriod:\n\n')
    quizFile.write(' '*20+f'African Countries and Capitals Quiz (Var{quizNum+1})')
    quizFile.write('\n\n')

    #making a random list of the countries, unique for each variant 
    countries = list(capitals.keys())
    random.shuffle(countries)

    #identifying the answer and fabricating the options
    for questionNum in range(54):
        correctAnswer = capitals[countries[questionNum]]
        wrongAnswers = list(capitals.values())
        del wrongAnswers[wrongAnswers.index(correctAnswer)]
        wrongAnswers = random.sample(wrongAnswers,3)
        answerOptions = wrongAnswers + [correctAnswer]
        random.shuffle(answerOptions)


        #writing the questions and options to quizfile 
        quizFile.write(f'{questionNum+1}. What is the capital of {countries[questionNum]}?\n')
        for i in range(4):
            quizFile.write(f"    {'ABCD'[i]}. {answerOptions[i]}\n")
        quizFile.write('\n')

        #writing the answer key to answer file
        answerKeyFile.write(f"{questionNum+1}. {'ABCD'[answerOptions.index(correctAnswer)]}\n")
    quizFile.close()
    answerKeyFile.close()
        

        
        
