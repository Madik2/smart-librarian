# get_summary_tool.py

book_summaries_dict = {
    "1984": (
        "George Orwell's '1984' is a chilling dystopian novel set in a totalitarian society ruled by the omnipresent Big Brother. "
        "Citizens are constantly monitored, history is rewritten, and independent thought is forbidden. "
        "The story follows Winston Smith, a low-ranking member of the ruling Party, who dares to question the regime. "
        "It’s a powerful commentary on surveillance, propaganda, and the loss of individuality."
    ),
    "The Hobbit": (
        "J.R.R. Tolkien's 'The Hobbit' follows Bilbo Baggins, a reluctant hobbit who is swept into an epic quest with a group of dwarves. "
        "Their mission is to reclaim a lost kingdom and treasure guarded by the dragon Smaug. "
        "Along the way, Bilbo encounters trolls, goblins, and a mysterious creature named Gollum. "
        "The tale emphasizes courage, personal growth, and unexpected heroism."
    ),
    "Harry Potter and the Sorcerer's Stone": (
        "In J.K. Rowling's magical debut, Harry Potter learns on his 11th birthday that he is a wizard. "
        "He attends Hogwarts School of Witchcraft and Wizardry, where he makes close friends and begins to uncover the truth about his parents’ mysterious deaths. "
        "Facing the dark wizard Voldemort for the first time, Harry's journey begins with themes of friendship, destiny, and bravery."
    ),
    "To Kill a Mockingbird": (
        "Harper Lee's classic tells the story of Scout Finch, a young girl growing up in the racially segregated South during the 1930s. "
        "Her father, Atticus Finch, defends a Black man wrongly accused of assaulting a white woman. "
        "The novel explores themes of justice, moral courage, and empathy through a child’s eyes."
    ),
    "Pride and Prejudice": (
        "Jane Austen’s beloved novel centers on Elizabeth Bennet and her evolving relationship with the proud Mr. Darcy. "
        "As misunderstandings and social expectations arise, Elizabeth learns to see beyond appearances. "
        "The story blends wit, romance, and social critique, exploring the role of women and class in 19th-century England."
    ),
    "Fahrenheit 451": (
        "Ray Bradbury's 'Fahrenheit 451' portrays a future society where books are banned and 'firemen' burn any that are found. "
        "Montag, a fireman, begins to question his role and the oppressive society around him. "
        "Through his transformation, the novel tackles themes of censorship, media control, and the power of knowledge."
    ),
    "The Great Gatsby": (
        "F. Scott Fitzgerald's novel captures the glamour and disillusionment of the 1920s through the mysterious Jay Gatsby. "
        "Obsessed with rekindling a romance with Daisy Buchanan, Gatsby hosts lavish parties hoping she’ll return. "
        "Narrated by Nick Carraway, the story critiques the American Dream and exposes the emptiness beneath wealth."
    ),
    "The Catcher in the Rye": (
        "J.D. Salinger's story follows Holden Caulfield, a cynical teenager wandering New York after being expelled from school. "
        "He struggles with alienation, depression, and the phoniness of the adult world. "
        "The novel explores themes of identity, adolescence, and loss of innocence with raw introspection."
    ),
    "Brave New World": (
        "Aldous Huxley’s 'Brave New World' presents a futuristic society engineered for stability and comfort. "
        "Citizens are genetically bred, conditioned for obedience, and pacified through entertainment and drugs. "
        "As the outsider John the Savage confronts this world, the novel raises questions about individuality, freedom, and what it means to be human."
    ),
    "The Chronicles of Narnia: The Lion, the Witch and the Wardrobe": (
        "C.S. Lewis’s enchanting tale follows four siblings who discover the magical land of Narnia through a wardrobe. "
        "They join forces with the noble lion Aslan to defeat the evil White Witch and restore peace to the kingdom. "
        "A story of courage, sacrifice, and the eternal battle between good and evil."
    ),
        "The Alchemist": (
        "Paulo Coelho’s novel follows Santiago, a young shepherd who dreams of discovering treasure in Egypt. "
        "Along his journey, he meets mentors and signs that guide him toward understanding his true purpose. "
        "It’s a philosophical story about destiny, personal legends, and listening to one’s heart."
    ),
    "The Maze Runner": (
        "Thomas wakes up in a maze with no memory of his past. "
        "He joins a group of boys who must work together to escape a constantly shifting labyrinth filled with deadly obstacles. "
        "The novel explores survival, leadership, and the mystery of their imprisonment."
    ),
    "Life of Pi": (
        "After a shipwreck, Pi Patel finds himself on a lifeboat with a Bengal tiger named Richard Parker. "
        "As they drift across the Pacific Ocean, Pi must rely on faith, reason, and storytelling to survive. "
        "The book examines spirituality, animal instincts, and the boundaries of truth."
    ),
    "The Hunger Games": (
        "In Panem, a dystopian society, teenagers are forced into an annual battle to the death for entertainment. "
        "Katniss Everdeen volunteers in place of her sister and must navigate alliances, politics, and survival. "
        "The story critiques media manipulation, authoritarianism, and the human spirit."
    ),
    "The Giver": (
        "Jonas lives in a seemingly utopian society where emotions, memories, and individuality have been suppressed. "
        "When he becomes the Receiver of Memories, he begins to question everything he’s been taught. "
        "The novel explores freedom, conformity, and the cost of a pain-free society."
    ),
    "Eragon": (
        "Eragon, a farm boy, discovers a dragon egg that hatches into Saphira, beginning his destiny as a Dragon Rider. "
        "He is swept into a war against an evil empire and learns about magic, heritage, and sacrifice. "
        "Themes include fantasy, rebellion, and self-discovery."
    ),
    "Coraline": (
        "Coraline Jones finds a secret door in her home that leads to a seemingly perfect version of her world. "
        "However, the 'Other Mother' hides sinister intentions. "
        "Coraline must use wit and bravery to save herself and others. "
        "It’s a dark tale about identity, independence, and fear."
    ),
    "Percy Jackson & The Olympians: The Lightning Thief": (
        "Percy Jackson discovers he is a demigod—son of Poseidon—and is accused of stealing Zeus’s lightning bolt. "
        "He embarks on a journey across the U.S. to recover the bolt, encountering mythological creatures and gods. "
        "Themes include friendship, loyalty, and Greek mythology in the modern world."
    ),
    "The Book Thief": (
        "Narrated by Death, the novel follows Liesel, a girl growing up in Nazi Germany. "
        "She finds solace in stealing and reading books, forming deep bonds with her foster family and a Jewish man hidden in their home. "
        "A story about resistance, language, and the power of storytelling in dark times."
    ),
    "A Wrinkle in Time": (
        "Meg Murry, her brother Charles Wallace, and their friend Calvin travel through time and space to rescue her missing father. "
        "They face a cosmic darkness that threatens individuality and free will. "
        "The story blends science fantasy, philosophy, and the triumph of love over fear."
    ),

}

def get_summary_by_title(title: str) -> str:
    return book_summaries_dict.get(
        title,
        "⚠️ Sorry, no detailed summary is available for this book."
    )
