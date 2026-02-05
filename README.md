Smart College Notes Chatbot

Project Overview
Smart College Notes Chatbot is an AI-based semantic search application designed to help students quickly retrieve relevant information from their college notes. Instead of relying on traditional keyword-based search, the system understands the meaning of user queries and returns contextually relevant answers. The project uses Endee as a vector database to store and search notes efficiently using vector similarity.

Problem Statement
Students often face difficulty locating specific information within large collections of notes. Keyword-based search fails when the exact terms are not present. This project addresses the problem by enabling semantic search, allowing natural language queries to retrieve meaningful results from notes.

Use Case
This project demonstrates a practical AI/ML use case using semantic search. It shows how vector databases can be applied to build intelligent information retrieval systems. The primary focus is on semantic search, where user questions are matched with relevant content based on meaning rather than exact words.

System Design and Technical Approach
The system loads college notes from a text file and converts them into vector representations. These vectors are stored and indexed using Endee. When a user enters a query, it is converted into a vector and compared against the stored vectors using similarity search. The most relevant result is returned as the answer.

How Endee is Used
Endee is used as the core vector database in this project. It is responsible for indexing note embeddings and performing fast similarity searches. Endee enables efficient semantic search, making it possible to retrieve accurate results even when the query phrasing differs from the original notes.

Project Structure
The project consists of a chatbot.py file which contains the main application logic, a notes.txt file that holds sample college notes, and a README file that documents the project.

Setup and Execution Instructions
Python version 3.9 or above is required to run this project. Install the Endee library using pip. After installation, run the chatbot using the Python interpreter. Once the program starts, users can enter questions related to the notes. Typing exit will terminate the chatbot.

Execution Note
Endee supports multiple deployment options including native builds and Docker-based execution. For this project, the focus is on demonstrating correct integration of Endee and semantic search functionality. Execution of the Endee backend may depend on system configuration and environment.

Conclusion
Smart College Notes Chatbot demonstrates a real-world AI/ML application using Endee as a vector database. The project highlights how semantic search and vector similarity can significantly improve information retrieval compared to traditional keyword-based systems. The project fulfills the requirements of using Endee in a practical AI application and is hosted with complete documentation.