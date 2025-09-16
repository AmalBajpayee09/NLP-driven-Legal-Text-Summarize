# Let me create sample Indian court judgment texts to demonstrate the NLP legal text summarizer

sample_judgments = [
    {
        "case_title": "Ram Kumar vs. State of Maharashtra",
        "full_text": """IN THE HIGH COURT OF BOMBAY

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
    },
    {
        "case_title": "Priya Sharma vs. Union of India",
        "full_text": """IN THE SUPREME COURT OF INDIA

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
    },
    {
        "case_title": "ABC Company Ltd. vs. XYZ Industries",
        "full_text": """IN THE HIGH COURT OF DELHI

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
    }
]

print("Sample Indian Court Judgments Created:")
for i, judgment in enumerate(sample_judgments, 1):
    print(f"\n{i}. {judgment['case_title']}")
    print(f"   Length: {len(judgment['full_text'])} characters")
    print(f"   Word count: {len(judgment['full_text'].split())} words")