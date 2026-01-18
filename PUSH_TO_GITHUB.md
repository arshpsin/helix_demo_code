# Push to GitHub Instructions

Simple steps to push the demo code to your repository.

## Quick Command Sequence

```bash
cd /Users/arshpreetsingh/Desktop/AI-Workspace/helix_demo_code

# Initialize and commit
git init
git add .
git commit -m "Simple Flask demo with 2 APIs for HELIX testing"

# Connect and push
git remote add origin https://github.com/arshpsin/helix_demo_code.git
git branch -M main
git push -u origin main
```

## Step 2: Connect to GitHub Repository

```bash
# Add remote repository
git remote add origin https://github.com/arshpsin/helix_demo_code.git

# Verify remote
git remote -v
```

## Step 3: Push to GitHub

```bash
# Push to main branch
git push -u origin main

# Or if the default branch is master
git push -u origin master
```

## Alternative: Create and Push to Main Branch

If you get an error, try:

```bash
# Rename branch to main if needed
git branch -M main

# Push
git push -u origin main
```

## Step 4: Verify on GitHub

Visit: https://github.com/arshpsin/helix_demo_code

You should see all your files!

---

## Quick Command Sequence

```bash
cd /Users/arshpreetsingh/Desktop/AI-Workspace/helix_demo_code
git init
git add .
git commit -m "Initial commit: Flask demo app for HELIX testing"
git remote add origin https://github.com/arshpsin/helix_demo_code.git
git branch -M main
git push -u origin main
```

Done! 🎉
