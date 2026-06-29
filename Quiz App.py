#Nema
Nema = input('Enter Your Nema: ').strip().capitalize()
print(f"Hello, {Nema}! Let's start the quiz.")
print("#"*50)

#Rules
print("Here are the rules of the quiz:\n"
      "1. You choose one topic out of four (Programming, Mathematics,Animals, Anime).\n"
      "2. You choose a difficulty level: Easy, Medium, Hard .\n"
      "3. Each topic consists of 10 questions.\n"
      "4. Each question consists of 4 choices.\n"
      "5. You get a score for the level at the end of the questions, and the evaluation is out of 10."
)
print("#"*50)
print(f"Hey {Nema},Enjoy, learn, and develop.")

#Topic
while True:
    topic = input("Please choose a topic (1-4): \n"
              "1. Programming\n"    
              "2. Mathematics\n"
              "3. Animals\n"
              "4. Anime\n"
              "5. I'm not ready right now.\n"
              "Enter your choice (1-5): ").strip()
    try:
        topic = int(topic)
        if topic in [1, 2, 3, 4]:
                break
        elif topic == 5:
                print("No worries! You can come back later.")
                exit() 
        else:
                print("Invalid choice!")
    except ValueError:
            print("Please enter valid numbers.")

#Difficulty level
while True:
    difficulty = input("Please choose a difficulty level (1-3): \n"
                       "1. Easy\n"
                       "2. Medium\n"
                       "3. Hard\n"
                       "Enter your choice (1-3): ").strip()
    try:
        difficulty = int(difficulty)
        if difficulty in [1, 2, 3]:
            break
        else:
            print("Invalid choice!")
    except ValueError:
        print("Please enter valid numbers.")

#questions_Programming
questions_Programming = {
          1: { # Programming
                       1: {  # Easy
                            "questions": [
                                 {
                                 "question": "What is meant by an algorithm?",
                                 "choices":{"a": "A) An antivirus program","b": "B) A set of ordered steps to solve a problem","c": "C) A programming language","d": "D) A database"},
                                 "answer": "b"
                                  },
                                  {
                                    "question": "What is meant by a variable?",
                                    "choices": {"a": "A) A type of loop","b": "B) A location to store data whose value can change","c": "C)A mathematical function","d": "D) An operating system"},
                                    "answer": "b"
                                  },
                                  {
                                    "question": "What is the function of a condition in programming?",
                                    "choices": {"a": "A) Storing data","b": "B)Repeating commands","c": "C) Making a decision based on the fulfillment of a specific condition","d": "D)Creating a file"},
                                    "answer": "c"
                                  },
                                  {
                                    "question": "What is meant by a loop?",
                                    "choices": {"a": "A)A tool to repeat a set of commands multiple times","b": "B) A tool to delete data","c": "C) A type of database","d": "D) A standalone program"},
                                    "answer": "a"
                                  },
                                  {
                                    "question": "What is meant by a function?",
                                    "choices": {"a": "A) A large variable","b": "B) A set of commands that perform a specific task and can be reused","c": "C) A programming error (bug)","d": "D) A text file"},
                                    "answer": "b"
                                  },
                                  {
                                    "question": "What is the purpose of debugging?",
                                    "choices": {"a": "A)Increasing internet speed","b": "B)Fixing errors in the program","c": "C) Compressing files","d": "D) Encrypting data"},
                                    "answer": "b"
                                  },
                                  {
                                    "question": "What is meant by a compiler?",
                                    "choices": {"a": "A) A program that converts source code into a language the computer understands","b": "B) A program for browsing the internet","c": "C) A database","d": "D) A design program"},
                                    "answer": "a"
                                  },
                                  {
                                    "question": "What is meant by a database?",
                                    "choices": {"a": "A) A drawing program","b": "B) An organized place to store and manage data","c": "C) A programming language","d": "D) An operating system"},
                                    "answer": "b"
                                  },
                                    {
                                    "question": "Which of the following is considered a programming error (bug)?",
                                    "choices": {"a": "A)A new feature","b": "B) A problem or error in the program that leads to incorrect behavior","c": "C) A type of variable","d": "D)A command for printing"},
                                    "answer": "b"
                                  },
                                  {
                                    "question": "What is meant by source code?",
                                    "choices":{"a"  :"A) Executable files only","b":"B) Instructions written by a programmer in a programming language","c":"C)A database","d":"D)An operating system"},
                                    "answer":"b"
                                  }
                                    ]
                            }
               },
          2: { # Programming
                       2: {  # Medium
                            "questions": [
                                 { 
                                    "question": "What is the primary difference between a compiler and an interpreter?",
                                    "choices": {"a": "A) There is no difference between them.","b": "B)A compiler translates the entire program before execution, while an interpreter translates and executes line by line.","c": "C) An interpreter is always faster than a compiler.","d": "D) A compiler works only with databases."},
                                    "answer": "b"
                                 },
                                 {
                                    "question": "Which of the following is an example of a high-level programming language?",
                                    "choices": {"a": "A) Machine Code","b": "B) Assembly","c": "C) Binary Code","d": "D) C++"},
                                    "answer": "d"
                                 },
                                 {
                                    "question": "Which of the following is considered a type of data structure?",
                                    "choices": {"a": "A) Loop","b": "B) Array","c": "C) Compiler","d": "D) IDE"},
                                    "answer": "b"
                                },
                                    {
                                        "question": "What is the primary purpose of using functions in programming?",
                                        "choices": {"a": "A) Increasing the program size.","b": "B) Reducing execution speed..","c": "C) Reusing and organizing code.","d": "D) Deleting variables."},
                                        "answer": "c"
                                    },
                                    {
                                        "question": "What is meant by the term 'Runtime Error'?",
                                        "choices": {"a": "A) An error that occurs while writing code.","b": "B) An error that occurs during program execution.","c": "C) A syntax error in the programming language.","d": "D) An error in the operating system only."},
                                        "answer": "b"
                                    },
                                    {
                                        "question": "Which of the following is an example of a low-level language?",
                                        "choices": {"a": "A) C#","b": "B) Java","c": "C) Assembly","d": "D) HTML"},
                                        "answer": "c"
                                    },
                                    {
                                        "question": "What is the function of an IDE in programming?",
                                        "choices": {"a": "A) Running games.","b": "B) An integrated environment for writing, running, and debugging code.","c": "C) Storing databases.","d": "D) Creating websites only."},
                                        "answer": "b"
                                    },
                                    {
                                        "question": "What is meant by Object-Oriented Programming (OOP)?",
                                        "choices":{"a":"A)A programming paradigm based on the concept of 'objects'.","b":"B) A new programming language.","c":"C) A type of database.","d":"D) A code editing program."},
                                        "answer":"a"
                                    },
                                    {
                                        "question":"Which of the following is one of the most famous version control systems?",
                                        "choices":{"a":"A) Git","b":"B) SVN","c":"C) Mercurial","d":"D) None of the above"},
                                        "answer":"a"
                                    },
                                    {
                                        "question":"What is the goal of using algorithms?",
                                        "choices":{"a":"A) Increasing file size.","b":"B) Solving problems in an organized and efficient manner. ","c":"C) Storing data only.","d":"D) Creating user interfaces."},
                                        "answer":"b"
                                        }
                            ]
                            }
               },
          3: { # Programming
                       3: {  # Hard
                            "questions": [
                              {
                                   "question": "What is the best definition of Time Complexity?",
                                    "choices": {"a": "A) The actual time a program takes on a specific device","b": "B) The amount of memory used during execution","c": "C) How the execution time of an algorithm grows as the data size increases","d": "D) The number of lines of code in the program"},
                                    "answer": "c"
                              },
                              {
                                   "question": "Which data structure operates on the LIFO principle?",
                                    "choices": {"a": "A) Stack","b": "B) Queue","c": "C) Array","d": "D) Linked List"},
                                    "answer": "a"
                              },
                              {
                                   "question": "Which algorithm is used to search efficiently in a sorted list?",
                                    "choices": {"a": "A) Linear Search","b": "B) Binary Search","c": "C) Bubble Sort","d": "D) Selection Sort"},
                                    "answer": "b"
                              },
                              {
                                   "question": "What is the primary purpose of using Recursion?",
                                    "choices": {"a": "A) Repeating code manually","b": "B) A function calling itself to solve a problem by breaking it down into smaller parts","c": "C) Always increasing program speed","d": "D) Reducing memory size"},
                                    "answer": "b"
                              },
                              {
                                   "question": "Which of the following is an example of a Relational Database?",
                                    "choices": {"a": "A) MySQL","b": "B) MongoDB","c": "C) Redis","d": "D) Cassandra"},
                                    "answer": "a"
                              },
                              {
                                   "question": "What does the term Big O Notation mean?",
                                    "choices": {"a": "A) Measuring the performance of an algorithm in terms of time or memory","b": "B) A new programming language","c": "C) A method for data encryption","d": "D) A tool for debugging"},
                                    "answer": "a"
                              },
                              {
                                   "question": "Which type of data structure relies on Nodes and Pointers?",
                                    "choices": {"a": "A) Array","b": "B) Stack","c": "C) Linked List","d": "D) Heap"},
                                    "answer": "c"
                              },
                              {
                                   "question": "What is the primary difference between a Stack and a Queue?",
                                    "choices": {"a": "A) Stack is LIFO, Queue is FIFO","b": "B) Stack is FIFO, Queue is LIFO","c": "C) Both are LIFO","d": "D) Both are FIFO"},
                                    "answer": "a"
                              },
                              {
                                   "question": "Which of the following algorithms has an average time complexity of O(n log n)?",
                                    "choices": {"a": "A) Bubble Sort","b": "B) Insertion Sort","c": "C) Merge Sort","d": "D) Heap Sort"},
                                    "answer": "d"
                              },
                              {
                                   "question": "What is meant by the concept of Encapsulation in Object-Oriented Programming (OOP)?",
                                    "choices": {"a": "A) Creating multiple instances of an object","b": "B) Hiding internal data and controlling access to it","c": "C) Converting an object into a function","d": "D) Deleting object properties"},
                                    "answer": "b"
                              }
                            ]
                            }
                }
}

#questions_Mathematics
questions_Mathematics = {
     1: {
          1: {  # Easy
               "questions": [
                      {
                           "question": "What is the result of 12 + 8?",
                           "choices": {"a": "A) 20","b": "B) 21","c": "C) 22","d": "D) 23"},
                           "answer": "a"
                      },
                      {
                           "question": "What is the value of √64?",
                           "choices": {"a": "A) 6","b": "B) 8","c": "C) 10","d": "D) 12"},
                           "answer": "b"
                      },
                      {
                           "question": "If x = 9, what is the value of x + 6?",
                           "choices": {"a": "A) 15","b": "B) 16","c": "C) 17","d": "D) 18"},
                           "answer": "a"
                      },
                      {
                           "question": "What is the result of 9 * 7?",
                           "choices": {"a": "A) 63","b": "B) 64","c": "C) 65","d": "D) 66"},
                           "answer": "a"
                      },
                      {
                           "question": "Which of the following numbers is an even number?",
                           "choices": {"a": "A) 63","b": "B) 64","c": "C) 65","d": "D) 66"},
                           "answer": "b"
                      },
                      {
                           "question": "What is the value of 100 ÷ 4?",
                           "choices": {"a": "A) 25","b": "B) 30","c": "C) 35","d": "D) 40"},
                           "answer": "a"
                      },
                      {
                           "question": "How many degrees are in a right angle?",
                           "choices": {"a": "A) 90","b": "B) 180","c": "C) 270","d": "D) 360"},
                           "answer": "a"
                      },
                      {
                           "question": "If one-third of a number equals 7, what is the number?",
                           "choices": {"a": "A) 21","b": "B) 25","c": "C) 30","d": "D) 35"},
                           "answer": "a"
                      },
                      {
                           "question": "What is the result of 50 - 18?",
                           "choices": {"a": "A) 30","b": "B) 32","c": "C) 34","d": "D) 36"},
                           "answer": "b"
                      },
                      {
                           "question": "What is the result of 3 * 4?",
                           "choices": {"a": "A) 10","b": "B) 11","c": "C) 12","d": "D) 13"},
                           "answer": "c"
                      }
               ]
               }
          },
          2: {
                       2: {  # Medium
                            "questions": [
                                 { 
                                    "question": "If 40% of a number is equal to 32, what is the number?",
                                    "choices": {"a": "A) 80","b": "B) 70","c": "C) 64","d": "D) 90"},
                                    "answer": "a"
                                 },
                                 {
                                    "question": "What is the value of 3³ + 2²?",
                                    "choices": {"a": "A) 5","b": "B) 6","c": "C) 7","d": "D) 8"},
                                    "answer": "c"
                                 },
                                 {
                                    "question": "Which of the following is a prime number?",
                                    "choices": {"a": "A) 39","b": "B) 41","c": "C) 49","d": "D)51"},
                                    "answer": "b"
                                },
                                    {
                                        "question": "The average of the numbers (12, 18, 24) equals:",
                                        "choices": {"a": "A) 16","b": "B) 17","c": "C) 18","d": "D) 20"},
                                        "answer": "c"
                                    },
                                    {
                                        "question": "What is the result of (8 * 7) ÷ 4?",
                                        "choices": {"a": "A) 6 cm","b": "B) 8 cm","c": "C) 9 cm","d": "D)12 cm"},
                                        "answer": "b"
                                    },
                                    {
                                        "question": "What is the value of 5!?",
                                        "choices": {"a": "A) 120","b": "B) 125","c": "C) 130","d": "D) 135"},
                                        "answer": "a"
                                    },
                                    {
                                        "question": "If 4x = 52, then x equals:",
                                        "choices": {"a": "A) 13","b": "B) 14","c": "C) 15","d": "D) 16"},
                                        "answer": "a"
                                    },
                                    {
                                        "question": "What is the result of 9² - 4²?",
                                        "choices": {"a": "A) 55","b": "B) 60","c": "C) 65","d": "D) 70"},
                                        "answer": "c"
                                    },
                                    {
                                        "question":"What is the value of (2^3) * (2^2)?",
                                        "choices":{"a":"A) 16","b":"B) 32","c":"C) 64","d":"D) 128"},
                                        "answer":"b"
                                    },
                                    {
                                        "question":"What is the result of (10 - 3)^2?",
                                        "choices":{"a":"A) 36","b":"B) 49","c":"C) 64","d":"D) 81"},
                                        "answer":"b"
                                    }
                            ]
                            }
                     },
           3: {
                       3: {  # Hard
                            "questions": [
                                 {
                                      "question": "If $f(x) = 2x + 3$, what is the value of $f(7)$?",
                                      "choices": {"a": "A) 17", "b": "B) 18", "c": "C) 19", "d": "D) 20"},
                                      "answer": "a"
                                 },
                                 {
                                      "question": r"What is the value of $\log_{10}(1000)$?",
                                      "choices": {"a": "A) 3", "b": "B) 4", "c": "C) 5", "d": "D) 6"},
                                      "answer": "a"
                                 },
                                 {
                                      "question": "If $x^2 = 81$, what are the values of $x$?",
                                      "choices": {"a": "A) 9", "b": "B) -9", "c": "C) 9 and -9", "d": "D) None of the above"},
                                      "answer": "c"
                                 },
                                 {
                                      "question": r"What is the result of $2^5 \times 2^3$?",
                                      "choices": {"a": "A) 64", "b": "B) 128", "c": "C) 256", "d": "D) 512"},
                                      "answer": "b"
                                 },
                                 {
                                      "question": "What is the derivative of $x^2$?",
                                      "choices": {"a": "A) 2x", "b": "B) x^2", "c": "C) 2", "d": "D) 0"},
                                      "answer": "a"
                                 },
                                 {
                                      "question": r"What is the value of $\pi$ (approximately)?",
                                      "choices": {"a": "A) 3.14", "b": "B) 3.14159", "c": "C) 3.14159265359", "d": "D) 3.141592653589793"},
                                      "answer": "a"
                                 },
                                 {
                                      "question": r"If the sum of two angles in a triangle is $110^\circ$, what is the value of the third angle?",
                                      "choices": {"a": r"A) 70^\circ", "b": r"B) 80^\circ", "c": r"C) 90^\circ", "d": r"D) 100^\circ"},
                                      "answer": "a"
                                 },
                                 {
                                      "question": r"What is the value of $\sqrt{225}$?",
                                      "choices": {"a": "A) 15", "b": "B) 25", "c": "C) 35", "d": "D) 45"},
                                      "answer": "a"
                                 },
                                  {
                                        "question": "If the determinant $|A| = 0$, then the matrix is:",
                                        "choices": {"a": "A) Invertible", "b": "B) Non-invertible (Singular)", "c": "C) Always diagonal", "d": "D) Always symmetric"},
                                        "answer": "b"
                                  },
                                  {
                                        "question": "What is the result of $2^0 + 5^2$?",
                                        "choices": {"a": "A) 24", "b": "B) 25 ", "c": "C) 26", "d": "D) 5 27"},
                                        "answer": "b"
                                  }
                            ]
                            }
                }
}

#questions_Animals
questions_Animals = {
     1:{
          1: {  # Easy
               "questions":[
                    {
                         "question":"Which of the following animals is known as the 'King of the Jungle'?",
                         "choices": {"a": "A) Tiger", "b": "B) Lion ", "c": "C) Elephant", "d": "D) Wolf"},
                         "answer": "b"
                    },
                    {
                          "question":"Which of the following animals is considered the largest animal on Earth?",
                          "choices": {"a": "A) African Elephant", "b": "B) Blue Whale ", "c": "C) Giraffe", "d": "D) Hippopotamus"},
                          "answer": "b"
                    },
                    {
                          "question":"Which of the following animals can fly?",
                          "choices": {"a": "A) Penguin", "b": "B) Ostrich ", "c": "C) Falcon", "d": "D) Kangaroo"},
                          "answer": "c"
                    },
                    {
                          "question":"Which of the following animals lives in the water?",
                          "choices": {"a": "A) Dolphin", "b": "B) Horse ", "c": "C) Rabbit", "d": "D) Camel"},
                          "answer": "a"
                    },
                    {
                          "question":"Which of the following animals is a reptile?",
                          "choices": {"a": "A) Frog", "b": "B) Turtle ", "c": "C) Eagle", "d": "D) Rabbit"},
                          "answer": "b"
                    },
                    {
                          "question":"Which of the following animals is the fastest land animal?",
                          "choices": {"a": "A) Lion", "b": "B) Cheetah ", "c": "C) Horse", "d": "D) Wolf"},
                          "answer": "b"
                    },
                    {
                          "question":"Which of the following animals is known for its long neck?",
                          "choices": {"a": "A) Elephant", "b": "B) Giraffe ", "c": "C) Zebra", "d": "D) Deer"},
                          "answer": "b"
                    },
                    {
                          "question":"Which of the following animals lays eggs?",
                          "choices": {"a": "A) Cat", "b": "B) Dog ", "c": "C) Chicken", "d": "D) Horse"},
                          "answer": "c"
                    },
                    {
                          "question":"Which of the following animals is an amphibian?",
                          "choices": {"a": "A) Frog", "b": "B) Crocodile ", "c": "C) Turtle", "d": "D) Snake"},
                          "answer": "a"
                    },
                    {
                          "question":"Which of the following animals has a trunk?",
                          "choices": {"a": "A) Rhinoceros", "b": "B) Elephant ", "c": "C) Hippopotamus", "d": "D) Buffalo"},
                          "answer": "b"
                    }
               ]
          }
     },
          2: {
                2: {  # Medium
                     "questions":[
                          {
                               "question":"Which of the following mammals can fly?",
                               "choices": {"a": "A) Owl", "b": "B) Bat ", "c": "C) Eagle", "d": "D) Penguin"},
                               "answer": "b"
                          },
                          {
                               "question":"Which animal is known as the largest of the wild cat species?",
                               "choices": {"a": "A) Lion", "b": "B) Cheetah ", "c": "C) Leopard", "d": "D) Tiger"},
                               "answer": "d"
                          },
                          {
                               "question":"Which of the following animals is an invertebrate?",
                               "choices": {"a": "A) Octopus", "b": "B) Shark ", "c": "C) Turtle", "d": "D) Dolphin"},
                               "answer": "a"
                          },
                          {
                               "question":"Which animal has three hearts?",
                               "choices": {"a": "A) Whale", "b": "B) Octopus ", "c": "C) Dolphin", "d": "D) Penguin"},
                               "answer": "b"
                          },
                          {
                               "question":"Which of the following animals is a herbivore?",
                               "choices": {"a": "A) Wolf", "b": "B) Lion ", "c": "C) Giraffe", "d": "D) Crocodile"},
                               "answer": "c"
                          },
                          {
                               "question":"Which of the following animals is classified as a nocturnal creature?",
                               "choices": {"a": "A) Bat", "b": "B) Falcon ", "c": "C) Eagle", "d": "D) Horse"},
                               "answer": "a"
                          },
                          {
                               "question":"Which of the following animals is known for its ability to change its skin color?",
                               "choices": {"a": "A) Iguana", "b": "B) Chameleon ", "c": "C) Crocodile", "d": "D) Turtle"},
                               "answer": "b"
                          },
                          {
                               "question":"Which of the following animals is a rodent?",
                               "choices": {"a": "A) Rabbit", "b": "B) Mouse ", "c": "C) Cat", "d": "D) Fox"},
                               "answer": "b"
                          },
                          {
                               "question":"Which of the following animals lives in polar regions?",
                               "choices": {"a": "A) Camel", "b": "B) Polar Bear ", "c": "C) Kangaroo", "d": "D) Giraffe"},
                               "answer": "b"
                          },
                          {
                               "question":"Which of the following animals is a primate?",
                               "choices": {"a": "A) Monkey", "b": "B) Dog ", "c": "C) Horse", "d": "D) Wolf"},
                               "answer": "a"
                          }
                     ]
                    }
                },
          3: {
                3: {  # Hard
                     "questions":[
                          {
                               "question":"Which of the following animals is considered the largest species of bear?",
                               "choices": {"a": "A) Brown Bear", "b": "B) Black Bear ", "c": "C) Polar Bear", "d": "D) Panda Bear"},
                               "answer": "c"
                          },
                          {
                              "question":"Which animal has the highest blood pressure among all animals?",
                              "choices": {"a": "A) Elephant", "b": "B) Giraffe ", "c": "C) Blue Whale", "d": "D) Rhinoceros"},
                              "answer": "b"
                          },
                          {
                              "question":"Which of the following birds cannot fly?",
                              "choices": {"a": "A) Falcon", "b": "B) Eagle ", "c": "C) Kiwi", "d": "D) Swallow"},
                              "answer": "c"
                          },
                          {
                              "question":"Which of the following animals has the strongest bite force?",
                              "choices": {"a": "A) Lion", "b": "B) Saltwater Crocodile ", "c": "C) Great White Shark", "d": "D) Hyena"},
                              "answer": "b"
                          },
                          {
                              "question":"Which of the following animals is a marsupial?",
                              "choices": {"a": "A) Kangaroo", "b": "B) Wolf ", "c": "C) Fox", "d": "D) Deer"},
                              "answer": "a"
                          },
                          {
                              "question":"Which animal is known as the fastest bird in the world during a dive?",
                              "choices": {"a": "A) Ostrich", "b": "B) Peregrine Falcon ", "c": "C) Eagle", "d": "D) Owl"},
                              "answer": "b"
                          },
                          {
                              "question":"Which of the following animals has the longest gestation period?",
                              "choices": {"a": "A) Giraffe", "b": "B) African Elephant ", "c": "C) Horse", "d": "D) Camel"},
                              "answer": "b"
                          },
                          {
                              "question":"Which of the following animals can regenerate its lost limbs?",
                              "choices": {"a": "A) Starfish", "b": "B) Dolphin ", "c": "C) Penguin", "d": "D) Kangaroo"},
                              "answer": "a"
                          },
                          {
                              "question":"Which of the following animals has the largest brain?",
                              "choices": {"a": "A) Elephant", "b": "B) Blue Whale ", "c": "C) Sperm Whale", "d": "D) Giraffe"},
                              "answer": "c"
                          },
                          {
                              "question":"Which of the following animals is known as the largest species of shark?",
                              "choices": {"a": "A) Great White Shark", "b": "B) Hammerhead Shark ", "c": "C) Whale Shark", "d": "D) Tiger Shark"},
                              "answer": "c"
                          }
                     ]
                    }
                }
}

#questions_Anime
questions_Anime = {
     1:{
          1:{ # Easy
               "questions" : [
               {
                     "question":"In which anime does Monkey D. Luffy appear?",
                     "choices": {"a": "A) Naruto", "b": "B) One Piece ", "c": "C) Bleach", "d": "D) Dragon Ball"},
                     "answer": "b"
               },
               {
                     "question":"What is the name of the main protagonist in the anime Naruto?",
                     "choices": {"a": "A) Sasuke", "b": "B) Naruto Uzumaki ", "c": "C) Kakashi", "d": "D) Itachi"},
                     "answer": "b"
               },
               {
                     "question":"Which anime's plot revolves around collecting the Dragon Balls?",
                     "choices": {"a": "A) Bleach", "b": "B) Dragon Ball ", "c": "C) Naruto", "d": "D) One Piece"},
                     "answer": "b"
               },
               {
                     "question":"Who owns the Death Note at the beginning of the anime?",
                     "choices": {"a": "A) L", "b": "B) Light Yagami ", "c": "C) Ryuk", "d": "D) Misa"},
                     "answer": "c"
               },
               {
                     "question":"What is the name of the demon sealed inside Naruto?",
                     "choices": {"a": "A) Shukaku", "b": "B) Kurama ", "c": "C) Gyuki", "d": "D) Matatabi"},
                     "answer": "b"
               },
               {
                     "question":"Which anime takes place in a world of demon slayers?",
                     "choices": {"a": "A) Demon Slayer", "b": "B) One Punch Man ", "c": "C) Spy x Family", "d": "D) Blue Lock"},
                     "answer": "a"
               },
               {
                     "question":"What is the name of the main protagonist in One Punch Man?",
                     "choices": {"a": "A) Genos", "b": "B) Saitama ", "c": "C) Garou", "d": "D) Bang"},
                     "answer": "b"
               },
               {
                     "question":"Which anime features a character named Eren Yeager?",
                     "choices": {"a": "A) Bleach", "b": "B) Attack on Titan ", "c": "C) Jujutsu Kaisen", "d": "D) Black Clover"},
                     "answer": "b"
               },
               {
                     "question":"What is the name of the Shinigami in Death Note?",
                     "choices": {"a": "A) Ryuk", "b": "B) L ", "c": "C) Light", "d": "D) Near"},
                     "answer": "a"
               },
               {
                     "question":"Which anime features a character named Tanjiro Kamado?",
                     "choices": {"a": "A) Bleach", "b": "B) Demon Slayer ", "c": "C) Naruto", "d": "D) One Piece"},
                     "answer": "b"
               }
               ]
          }
     },
     2:{
          2:{ # Medium
               "questions" : [
               {
                     "question":"What is the name of the captain of the Straw Hat Crew?",
                     "choices": {"a": "A) Zoro", "b": "B) Luffy ", "c": "C) Sanji", "d": "D) Nami"},
                     "answer": "b"
               },
               {
                     "question":"Who killed Tanjiro's family in Demon Slayer?",
                     "choices": {"a": "A) Akaza", "b": "B) Muzan Kibutsuji ", "c": "C) Doma", "d": "D) Kokushibo"},
                     "answer": "b"
               },
               {
                     "question":"What is the name of Satoru Gojo's signature technique in Jujutsu Kaisen?",
                     "choices": {"a": "A) Black Flash", "b": "B) Limitless ", "c": "C) Rasengan", "d": "D) Bankai"},
                     "answer": "b"
               },
               {
                     "question":"In Attack on Titan, what lies beyond the walls?",
                     "choices": {"a": "A) Just another city", "b": "B) A whole world outside the island ", "c": "C) Emptiness", "d": "D) A secret laboratory"},
                     "answer": "b"
               },
               {
                     "question":"What is the name of the main type of sword used in Bleach?",
                     "choices": {"a": "A) Chidori", "b": "B) Zanpakuto ", "c": "C) Nichirin", "d": "D) Excalibur"},
                     "answer": "b"
               },
               {
                     "question":"Which character is known as the 'Strongest Sorcerer' in Jujutsu Kaisen?",
                     "choices": {"a": "A) Yuta", "b": "B) Gojo ", "c": "C) Sukuna", "d": "D) Megumi"},
                     "answer": "b"
               },
               {
                     "question":"In One Piece, what are the fruits called that grant special abilities?",
                     "choices": {"a": "A) Chakra Fruits", "b": "B) Devil Fruits ", "c": "C) Spirit Fruits", "d": "D) Ninja Fruits"},
                     "answer": "b"
               },
               {
                     "question":"Who is the detective that first challenged Light Yagami in Death Note?",
                     "choices": {"a": "A) Near", "b": "B) Mello ", "c": "C) L", "d": "D) Ryuk"},
                     "answer": "c"
               },
               {
                     "question":"What is the name of the organization that Itachi joined after leaving Konoha?",
                     "choices": {"a": "A) Anbu", "b": "B) Akatsuki ", "c": "C) Kara", "d": "D) Seven Swordsmen"},
                     "answer": "b"
               },
               {
                     "question":"Which anime centers completely around a high-stakes football project?",
                     "choices": {"a": "A) Haikyuu!!", "b": "B) Blue Lock ", "c": "C) Kuroko no Basket", "d": "D) Ao Ashi"},
                     "answer": "b"
               }
               ]
          }
     },
     3:{
          3:{ # Hard
               "questions" : [
               {
                     "question":"What is the name of the treasure that Luffy seeks to find?",
                     "choices": {"a": "A) Grand Line", "b": "B) One Piece ", "c": "C) Red Line", "d": "D) Laugh Tale"},
                     "answer": "b"
               },
               {
                     "question":"What is the name of the character known as the 'Hero Killer' in My Hero Academia?",
                     "choices": {"a": "A) Shigaraki", "b": "B) Stain ", "c": "C) Dabi", "d": "D) Overhaul"},
                     "answer": "b"
               },
               {
                     "question":"What is the name of the first king inside the walls in Attack on Titan?",
                     "choices": {"a": "A) Fritz", "b": "B) Reiss ", "c": "C) Karl Fritz", "d": "D) Grisha"},
                     "answer": "c"
               },
               {
                     "question":"Who is the first user of the Death Note shown in the anime?",
                     "choices": {"a": "A) Light Yagami", "b": "B) Misa Amane ", "c": "C) Ryuk", "d": "D) Sidoh"},
                     "answer": "c"
               },
               {
                     "question":"What is the name of the highest rank among the demon slayers in Demon Slayer?",
                     "choices": {"a": "A) Hashira", "b": "B) Kano ", "c": "C) Mizunoe", "d": "D) Jonin"},
                     "answer": "a"
               },
               {
                     "question":"In Bleach, what is the final release of a Zanpakuto called?",
                     "choices": {"a": "A) Shikai", "b": "B) Bankai ", "c": "C) Hollow", "d": "D) Quincy"},
                     "answer": "b"
               },
               {
                     "question":"What is the name of the demon known as the 'King of Curses' in Jujutsu Kaisen?",
                     "choices": {"a": "A) Mahito", "b": "B) Sukuna ", "c": "C) Jogo", "d": "D) Toji"},
                     "answer": "b"
               },
               {
                     "question":"In Naruto, who is the Fourth Hokage?",
                     "choices": {"a": "A) Hiruzen", "b": "B) Minato Namikaze ", "c": "C) Kakashi", "d": "D) Tsunade"},
                     "answer": "b"
               },
               {
                     "question":"What is the name of the final island in the world of One Piece?",
                     "choices": {"a": "A) Marineford", "b": "B) Wano ", "c": "C) Laugh Tale", "d": "D) Elbaf"},
                     "answer": "c"
               },
               {
                     "question":"Who is the creator of the One Piece anime and manga?",
                     "choices": {"a": "A) Masashi Kishimoto", "b": "B) Tite Kubo ", "c": "C) Eiichiro Oda", "d": "D) Hajime Isayama"},
                     "answer": "c"
               }
               ]
          }
     }
}

all_questions = {
    1: questions_Programming,
    2: questions_Mathematics,
    3: questions_Animals,
    4: questions_Anime
}

selected = all_questions[topic][topic][difficulty]
questions_list = selected["questions"]


score = 0
for i, q in enumerate(questions_list):
    print(f"\nQ{i+1}: {q['question']}")
    for key, value in q['choices'].items():
        print(f"  {key}) {value}")
    answer = input("Your answer (a/b/c/d): ").strip().lower()
    if answer == q['answer']:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The correct answer is: {q['answer']}")

print(f"\nYour Score: {score}/10")

if score == 10 :
     print(f"Congratulations on winning the game,{Nema} ")
     print("Your rank is Expert 🏆")
elif score >= 7 :
     print(f"Congratulations on winning the game,{Nema} ")
     print("Your rank is Advanced 🏆")
elif score >= 4 :
     print(f"Congratulations on winning the game,{Nema} ")
     print("Your rank is Intermediate 🏆")
elif score >= 1 :
     print(f"Congratulations on winning the game,{Nema} ")
     print("Your rank is Beginner 🏆")
else:
    print(f"Keep practicing! 💪 Don't give up, {Nema}!")