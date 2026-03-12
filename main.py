from deployer import clone_repo, deploy_site
from finder import find_index
from analyzer import analyze_html
from ai_engine import generate_ai_report

repo_url = input("Enter GitHub repository URL: ")

print("\nCloning repository...")
clone_repo(repo_url)

print("\nSearching for index.html...")
site_path = find_index("repos/repo")

if site_path is None:

    print("Error: No index.html found in repo.")
    exit()

print("Website root:", site_path)

print("\nDeploying site...")
deploy_site(site_path)

print("\nAnalyzing HTML...")
report = analyze_html(site_path)

print("\nRaw analysis:", report)

print("\nGenerating AI suggestions...\n")

ai_output = generate_ai_report(report)

print("===== AI WEBSITE REPORT =====\n")

print(ai_output)
