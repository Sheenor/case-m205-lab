### 1. Which risks are the customer’s responsibility?

The customer is responsible for managing user access, protecting data and setting up secure network rules. In my lab, ID-01 showed that administrators had no MFA, while DATA-01 allowed public access to restricted records. These are settings the customer needs to correct. The cloud provider handles physical security and underlying infrastructure, although the exact responsibilities depend on the service used.

### 2. Why doesn’t a weak score prove a real cloud service was hacked?

A weak score shows that a system has security gaps that someone could exploit. My scanner only checked a simulated JSON file, so it never accessed a real cloud account. Even the critical guest-access event was part of the simulation. To confirm a real breach, I would need to examine access logs, unusual activity and evidence of unauthorised data access.

### 3. Which controls should be fixed before launching the AI system?

I would first secure administrator access, close public endpoints and restrict access to student records. The lab also showed that the AI could retrieve restricted data and perform privileged actions without proper checks. I would limit its permissions, approve allowed models and enforce access rules through application code. Before launch, I would also make sure logging, alerts and a tested rollback plan are in place.

1. My top 5 priorities
1. DATA-01 – Public storage access: I would make the student records private first because the simulated log showed a guest reading them. Only authorised users should have access.
2. NET-01 – Open admin access: I would restrict admin access to trusted networks because anyone on the internet could attempt to log in.
3. ID-01 – No MFA: I would enable MFA for administrators so that a stolen password alone would not give someone full access.
4. AI-05 – Unrestricted data retrieval: I would limit the AI to records each user is authorised to access, since it could otherwise expose restricted student information.
5. AI-03 – Unrestricted tools: I would limit the AI’s tool permissions because a harmful prompt could make it perform actions the user never intended.

2. Proposed threat register edits
- Public storage (DATA-01): I would change the threat description from “Unauthorised access to data” to “A guest could read student-records.csv from the public bucket” to make the risk more specific.
- Public AI endpoint (NET-02): I would consider changing likelihood from High to Medium if the lab is only accessible privately. The rating should reflect who can actually reach the endpoint.
- AI tool permissions (AI-03): I would change the proposed control from “Restrict AI tools” to “Allow only necessary tools and check user permissions before each action” so the fix is clearer.

Threat Register Edit:

+asset; threat; trust_boundary; likelihood; impact; control_owner; proposed_control; verification_method