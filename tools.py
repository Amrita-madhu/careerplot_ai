import re
JOB_SKILLS={
'Software Engineer':['Python','Java','SQL','Git','Data Structures','Algorithms','OOP','Problem Solving'],
'Data Analyst':['Python','SQL','Excel','Pandas','NumPy','Statistics','Power BI','Data Visualization'],
'AI/ML Engineer':['Python','Machine Learning','Deep Learning','Statistics','NumPy','Pandas','Scikit-learn','TensorFlow','PyTorch'],
'Web Developer':['HTML','CSS','JavaScript','React','Node.js','SQL','Git','REST API'],
'Cybersecurity Analyst':['Networking','Linux','Python','Cybersecurity','Wireshark','Cryptography','Ethical Hacking'],
'Data Engineer':['Python','SQL','ETL','Apache Spark','Databases','Data Warehousing','Git','Cloud']}
ALIASES={'OOP':['object oriented programming','object-oriented programming'],'Data Structures':['DSA'],'Algorithms':['DSA'],'REST API':['REST APIs'],'Scikit-learn':['sklearn']}
def extract_resume_text(file):
    from pypdf import PdfReader
    return '\n'.join(p.extract_text() or '' for p in PdfReader(file).pages)
def extract_skills(text):
    return sorted(s for s in set(sum(JOB_SKILLS.values(),[])) if any(re.search(r'(?<!\w)'+re.escape(a)+r'(?!\w)',text,re.I) for a in [s]+ALIASES.get(s,[])))
def analyze(skills,role):
    required=JOB_SKILLS[role]; matched=[s for s in required if s in skills]; missing=[s for s in required if s not in skills]
    return matched,missing,round(100*len(matched)/len(required),1)
def resources(skills):
    from urllib.parse import quote_plus
    return {s:'https://www.freecodecamp.org/news/search/?query='+quote_plus(s) for s in skills}
def schedule(skills,days,hours):
    if not skills:return []
    total=days*hours; q,r=divmod(total,len(skills)); return [{'skill':s,'hours':q+(i<r),'task':f'Study {s}, practise with exercises, and record a small demonstration.'} for i,s in enumerate(skills)]
