from Extracter import RecruitmentExtractor

extractor = RecruitmentExtractor()

resume_text = input("Enter resume: ")
result = extractor.extract(resume_text)
print("Languages:")
print(result["Languages"])

print("\nTechnologies:")
print(result["Technologies"])

print("\nSkills:")
print(result["Skills"])