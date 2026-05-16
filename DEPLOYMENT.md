# Deploy Ultimate GCSE Planner to Vercel

## Prerequisites

- GitHub account with the code pushed
- Vercel account
- Firebase project with credentials

## Step-by-Step Deployment

### 1. Push Code to GitHub

```bash
git init
git add .
git commit -m "Initial commit: Ultimate GCSE 2027 Revision Planner"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ultimate-gcse-planner.git
git push -u origin main
```

### 2. Create Vercel Project

1. Go to [vercel.com](https://vercel.com)
2. Sign in with GitHub
3. Click "Add New..." → "Project"
4. Select your repository
5. Click "Import"

### 3. Configure Environment Variables

In Vercel project settings:

1. Go to Settings → Environment Variables
2. Add the following variables:

```
NEXT_PUBLIC_FIREBASE_API_KEY=your_value
NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN=your_value
NEXT_PUBLIC_FIREBASE_PROJECT_ID=your_value
NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET=your_value
NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID=your_value
NEXT_PUBLIC_FIREBASE_APP_ID=your_value
```

### 4. Deploy

Click "Deploy" and wait for the build to complete.

Your app will be live at: `https://ultimate-gcse-planner.vercel.app`

## Firebase Security Rules

Update your Firestore rules:

```
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /users/{uid} {
      allow read, write: if request.auth.uid == uid;
    }
    
    match /timetables/{document=**} {
      allow read, write: if request.auth != null;
    }
    
    match /progress/{document=**} {
      allow read, write: if request.auth != null;
    }
  }
}
```

## Custom Domain (Optional)

1. In Vercel: Settings → Domains
2. Add your custom domain
3. Follow DNS configuration instructions

## Continuous Deployment

Every push to `main` branch automatically deploys to Vercel!

```bash
git push origin main  # Automatically deploys
```

## Monitor Performance

- Vercel Analytics: Shows page load times
- Sentry Integration: (Optional) Real-time error tracking

## Rollback a Deployment

In Vercel Deployments tab, click the previous deployment → "Promote to Production"

---

**Your app is now live! Share the link with other GCSE students! 🎓**
