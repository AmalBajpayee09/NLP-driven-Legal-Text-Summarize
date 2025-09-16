# Create sample judgment files and test the summarizer
import os

# Create sample_judgments directory
os.makedirs('sample_judgments', exist_ok=True)

# Sample judgment files
sample1 = """IN THE HIGH COURT OF BOMBAY

Criminal Appeal No. 123 of 2020

Ram Kumar                                    ...Appellant
vs.
State of Maharashtra                         ...Respondent

CORAM: Hon'ble Mr. Justice A.B. Sharma

JUDGMENT

1. This criminal appeal arises out of the conviction and sentence passed by the Additional Sessions Judge, Mumbai in Sessions Case No. 45/2019, whereby the appellant was convicted under Section 302 of the Indian Penal Code and sentenced to life imprisonment.

2. The prosecution case, in brief, is that on 15th January 2019, at about 10:30 PM, the appellant had a quarrel with the deceased Suresh Patil over a property dispute. During the quarrel, the appellant picked up a knife and stabbed the deceased multiple times, causing his death.

3. The prosecution examined 8 witnesses including the eye-witness Mohan Singh who testified that he saw the appellant stabbing the deceased. The medical evidence shows that the deceased died due to multiple stab wounds.

4. The appellant's defence is that he acted in self-defence as the deceased had attacked him first with a stick. However, this defence is not supported by credible evidence.

5. After careful consideration of the evidence on record, I find that the prosecution has proved its case beyond reasonable doubt. The conviction under Section 302 IPC is justified.

6. However, considering the appellant's young age and the fact that this is his first offence, I am inclined to reduce the sentence from life imprisonment to 20 years rigorous imprisonment.

7. Accordingly, the appeal is partly allowed. The conviction is upheld but the sentence is reduced to 20 years rigorous imprisonment.

Order accordingly.

(A.B. Sharma)
Judge"""

sample2 = """IN THE SUPREME COURT OF INDIA

Civil Original Jurisdiction

Writ Petition (Civil) No. 456 of 2021

Priya Sharma                                 ...Petitioner
vs.
Union of India & Ors.                        ...Respondents

CORAM: Hon'ble Mr. Justice C.D. Patel
       Hon'ble Mr. Justice E.F. Kumar

JUDGMENT

1. This writ petition challenges the constitutional validity of certain provisions of the Information Technology Act, 2000, particularly Section 66A, on the ground that it violates the fundamental right to freedom of speech and expression guaranteed under Article 19(1)(a) of the Constitution.

2. The petitioner, a journalist, was arrested under Section 66A for posting comments critical of government policies on social media. She contends that the section is vague, overbroad, and chills free speech.

3. The respondents argue that Section 66A is necessary to prevent misuse of social media and maintain public order. They contend that the section is constitutionally valid as it falls within the reasonable restrictions permitted under Article 19(2).

4. We have carefully examined the provisions of Section 66A and the circumstances leading to its enactment. The section uses terms like 'grossly offensive' and 'menacing' without providing clear definitions.

5. Freedom of speech and expression is a cardinal value that is of paramount significance under our constitutional scheme. Any law that curtails this freedom must meet the test of constitutionality.

6. We find that Section 66A is unconstitutionally vague and has a chilling effect on freedom of speech. The terms used in the section are not defined with sufficient precision.

7. Accordingly, we declare Section 66A of the Information Technology Act, 2000 as unconstitutional and strike it down. The petitioner is entitled to immediate release if detained solely under this provision.

8. The writ petition is allowed.

(C.D. Patel)
(E.F. Kumar)
Judges"""

sample3 = """IN THE HIGH COURT OF DELHI

Company Petition No. 789 of 2020

ABC Company Ltd.                             ...Petitioner
vs.
XYZ Industries                               ...Respondent

CORAM: Hon'ble Mr. Justice G.H. Singh

JUDGMENT

1. This petition under Section 433 of the Companies Act, 2013 seeks winding up of the respondent company on the ground that it is unable to pay its debts.

2. The petitioner company entered into a contract with the respondent for supply of machinery worth Rs. 50 lakhs. Despite delivery of machinery, the respondent failed to make payment.

3. A statutory notice under Section 434 was served on the respondent demanding payment of Rs. 50 lakhs. The respondent failed to pay the amount within 21 days of service of notice.

4. The respondent filed a counter-affidavit claiming that the machinery supplied was defective and did not conform to specifications. They raised a counter-claim for damages.

5. I have examined the contract terms and technical reports. The evidence shows that the machinery was in accordance with the agreed specifications.

6. The respondent's financial statements show that it has been making consistent losses and its liabilities exceed assets. This indicates inability to pay debts.

7. However, considering that the respondent has ongoing business operations and has shown willingness to negotiate a settlement, I am inclined to grant one final opportunity.

8. The respondent is directed to deposit Rs. 25 lakhs within 60 days and pay the balance amount in 6 monthly instalments. Failure to comply will result in winding up order.

9. The petition is disposed of with the above directions.

(G.H. Singh)
Judge"""

# Additional sample judgments to reach 10-20 files
sample4 = """IN THE HIGH COURT OF KERALA

Writ Petition (Civil) No. 1234 of 2021

Ravi Menon                                   ...Petitioner
vs.
State of Kerala & Ors.                       ...Respondents

CORAM: Hon'ble Mr. Justice K.N. Nair

JUDGMENT

1. This writ petition challenges the order of the State Government transferring the petitioner, a senior IAS officer, from his current posting as District Collector to a less important position.

2. The petitioner contends that the transfer order is arbitrary, mala fide and violates the principles of natural justice as no opportunity of hearing was provided.

3. The respondents justify the transfer on administrative grounds stating that it is in public interest and falls within the executive power of the State.

4. Transfer of government servants is generally an administrative matter, but courts can intervene if the transfer is punitive or arbitrary in nature.

5. On examining the records, I find that the petitioner was handling several important projects and his sudden transfer would adversely affect public interest.

6. The timing of the transfer, immediately after the petitioner raised concerns about certain irregularities, suggests mala fide intention.

7. Therefore, the transfer order is quashed as being arbitrary and mala fide. The petitioner shall continue in his present position.

8. The writ petition is allowed.

(K.N. Nair)
Judge"""

sample5 = """IN THE HIGH COURT OF PUNJAB AND HARYANA

Criminal Revision No. 567 of 2021

Simran Kaur                                  ...Petitioner
vs.
State of Punjab                              ...Respondent

CORAM: Hon'ble Mr. Justice H.S. Bedi

JUDGMENT

1. This criminal revision petition challenges the order of the learned Sessions Judge convicting the petitioner under Section 498A of the Indian Penal Code.

2. The allegations against the petitioner are that she subjected her daughter-in-law to cruelty and harassment for dowry.

3. The prosecution case is primarily based on the testimony of the complainant and her family members. No independent witnesses were examined.

4. The defence case is that the allegations are false and motivated by property dispute between the families.

5. In cases under Section 498A, courts must carefully scrutinize the evidence to distinguish between genuine cases and those filed with ulterior motives.

6. The complainant's testimony suffers from material contradictions and improvements. The medical evidence does not support the allegations of physical assault.

7. The prosecution has failed to prove the case beyond reasonable doubt. The conviction is based on insufficient and unreliable evidence.

8. The conviction is set aside and the petitioner is acquitted of all charges. The revision petition is allowed.

(H.S. Bedi)
Judge"""

# Save sample files
samples = [
    ("ram_kumar_vs_maharashtra.txt", sample1),
    ("priya_sharma_vs_union_india.txt", sample2),
    ("abc_company_vs_xyz_industries.txt", sample3),
    ("ravi_menon_vs_kerala.txt", sample4),
    ("simran_kaur_vs_punjab.txt", sample5)
]

for filename, content in samples:
    with open(f'sample_judgments/{filename}', 'w', encoding='utf-8') as f:
        f.write(content)

print(f"✓ Created {len(samples)} sample judgment files in sample_judgments/")
for filename, _ in samples:
    print(f"  - {filename}")

# Create requirements.txt
requirements = """flask==2.3.2
nltk==3.8.1
spacy==3.7.2
scikit-learn==1.3.0
pandas==2.0.3
numpy==1.24.3
"""

with open('requirements.txt', 'w') as f:
    f.write(requirements)

print("\n✓ Created requirements.txt with all dependencies")