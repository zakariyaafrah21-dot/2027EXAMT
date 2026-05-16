# Ultimate GCSE 2027 Revision Planner - Setup Guide

## 🚀 Installation & Setup

### 1. Clone and Install Dependencies

```bash
npm install
# or
yarn install
```

### 2. Firebase Setup

Create a `.env.local` file in the root directory:

```env
NEXT_PUBLIC_FIREBASE_API_KEY=your_api_key
NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN=your_auth_domain
NEXT_PUBLIC_FIREBASE_PROJECT_ID=your_project_id
NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET=your_storage_bucket
NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID=your_messaging_sender_id
NEXT_PUBLIC_FIREBASE_APP_ID=your_app_id
```

### 3. Firebase Project Setup

1. Go to [Firebase Console](https://console.firebase.google.com)
2. Create a new project for "GCSE 2027 Revision Planner"
3. Enable Authentication (Email/Password)
4. Create a Firestore Database
5. Copy your credentials to `.env.local`

### 4. Database Schema

The app uses Firestore with these collections:

```
users/
├── {userId}
│   ├── email: string
│   ├── displayName: string
│   ├── subjects: array
│   ├── streakDays: number
│   ├── totalHoursStudied: number
│   ├── darkMode: boolean
│   └── createdAt: timestamp

timetables/
├── {timetableId}
│   ├── userId: string
│   ├── name: string
│   ├── schedule: array
│   └── createdAt: timestamp

progress/
├── {progressId}
│   ├── userId: string
│   ├── subject: string
│   ├── topic: string
│   ├── mastery: number (0-100)
│   └── lastReviewed: timestamp
```

### 5. Run Development Server

```bash
npm run dev
```

Visit `http://localhost:3000` to see the app.

### 6. Deploy to Vercel

```bash
vercel deploy
```

## 📱 Features

### Authentication
- ✅ Sign up / Login
- ✅ Firebase Auth
- ✅ Session persistence
- ✅ Profile management

### Dashboard
- ✅ GCSE countdown timer
- ✅ Revision streak tracker
- ✅ Study hours logged
- ✅ Focus score
- ✅ Motivation quotes
- ✅ Subject cards

### AI Timetable Generator
- ✅ Personalized schedule creation
- ✅ Subject rotation
- ✅ Spaced repetition
- ✅ Break scheduling

### Subject Pages
- ✅ AQA Triple Science (Biology, Chemistry, Physics)
- ✅ Edexcel Maths
- ✅ AQA English Literature
- ✅ (More coming soon)

## 🎨 Tech Stack

- **Frontend**: Next.js 14, React 18, TypeScript
- **Styling**: Tailwind CSS
- **Animations**: Framer Motion
- **Backend**: Firebase (Auth + Firestore)
- **Deployment**: Vercel

## 📋 Project Structure

```
src/
├── app/
│   ├── auth/ (Login, Signup pages)
│   ├── dashboard/ (Main dashboard)
│   ├── subjects/ (Subject-specific pages)
│   ├── timetable/ (Timetable views)
│   ├── api/ (Backend routes)
│   ├── layout.tsx
│   └── page.tsx
├── components/
│   ├── auth/ (Auth components)
│   ├── dashboard/ (Dashboard widgets)
│   ├── subjects/ (Subject components)
│   └── calendar/ (Calendar components)
├── lib/
│   ├── firebase/ (Firebase config)
│   ├── hooks/ (React hooks)
│   ├── utils/ (Utilities)
│   └── ai/ (AI logic)
└── data/
    └── content.js (Subject content)
```

## 🚀 Deployment Checklist

- [ ] Firebase project created
- [ ] `.env.local` configured
- [ ] Database rules set up
- [ ] Authentication enabled
- [ ] Vercel account connected
- [ ] Deploy to Vercel
- [ ] Test on live URL

## 📞 Support

For issues or questions, refer to:
- Firebase Docs: https://firebase.google.com/docs
- Next.js Docs: https://nextjs.org/docs
- Tailwind CSS: https://tailwindcss.com/docs

---

**Made with 💜 for GCSE 2027 students**
