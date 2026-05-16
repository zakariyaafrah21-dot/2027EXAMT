# Architecture Overview

## 🏗️ Project Structure

```
ultimate-gcse-planner/
├── app/                          # Next.js App Router
│   ├── auth/
│   │   ├── login/page.tsx        # Login page
│   │   └── signup/page.tsx       # Sign up page
│   ├── dashboard/
│   │   └── page.tsx              # Main dashboard
│   ├── subjects/
│   │   ├── science/page.tsx      # Triple Science hub
│   │   ├── maths/page.tsx        # Maths revision
│   │   ├── english-lit/page.tsx  # Literature
│   │   ├── english-lang/page.tsx # Language
│   │   ├── geography/page.tsx    # Geography
│   │   ├── rs/page.tsx           # Religious Studies
│   │   └── sociology/page.tsx    # Sociology
│   ├── timetable/
│   │   └── page.tsx              # View timetable
│   ├── timetable-generator/
│   │   └── page.tsx              # Generate timetable
│   ├── api/
│   │   ├── timetable/generate/route.ts  # Generate endpoint
│   ├── layout.tsx                # Root layout with AuthProvider
│   └── page.tsx                  # Home (redirects)
│
├── components/                   # React components
│   ├── auth/                     # Auth-related components
│   ├── dashboard/
│   │   ├── Widgets.tsx           # Dashboard widgets
│   │   ├── AdvancedWidgets.tsx   # Pomodoro, XP, Achievements
│   ├── calendar/                 # Calendar components
│   ├── subjects/                 # Subject components
│   └── common/                   # Shared components
│
├── lib/
│   ├── firebase/
│   │   └── config.ts             # Firebase initialization
│   ├── hooks/
│   │   └── useAuth.ts            # Authentication hook
│   ├── utils/
│   │   └── constants.ts          # App constants
│   ├── ai/
│   │   └── timetableGenerator.ts # AI timetable logic
│   └── types/                    # TypeScript types
│
├── data/
│   └── content.js                # Subject content & grades
│
├── public/                       # Static assets
│
├── styles/                       # Global styles
│   └── globals.css              # Tailwind + custom CSS
│
├── middleware.ts                 # Auth middleware
├── .env.local.example            # Environment template
├── next.config.js                # Next.js config
├── tailwind.config.js            # Tailwind config
├── tsconfig.json                 # TypeScript config
├── package.json                  # Dependencies
│
├── README.md                     # Main documentation
├── SETUP_GUIDE.md                # Setup instructions
├── QUICKSTART.md                 # Quick start guide
├── DEPLOYMENT.md                 # Deployment guide
└── FEATURES_CHECKLIST.md         # Features list
```

## 🔄 Data Flow

```
User Sign Up
    ↓
Firebase Authentication
    ↓
Create User Profile (Firestore)
    ↓
Auto-redirect to Dashboard
    ↓
User generates Timetable
    ↓
AI Algorithm (timetableGenerator.ts)
    ↓
Save to Firestore (timetables collection)
    ↓
Display on Timetable Page
    ↓
User tracks Progress
    ↓
Update Progress Collection (Firestore)
    ↓
Dashboard reflects changes
```

## 🛠️ Technology Stack

| Layer | Technology |
|-------|------------|
| **Frontend** | Next.js 14, React 18, TypeScript |
| **Styling** | Tailwind CSS, Framer Motion |
| **Authentication** | Firebase Auth |
| **Database** | Firestore |
| **State Management** | Zustand (optional for future) |
| **Deployment** | Vercel |
| **API** | Next.js API Routes |

## 📱 Component Architecture

### Page Components
- **Public Pages**: `/auth/login`, `/auth/signup`
- **Protected Pages**: `/dashboard`, `/subjects/*`, `/timetable*`
- **API Routes**: `/api/timetable/generate`

### UI Components
- **Widgets**: Reusable dashboard cards (Countdown, Streak, etc.)
- **Forms**: Timetable generator form
- **Cards**: Subject cards, topic cards
- **Layouts**: Header, sidebar (future)

## 🔐 Security

### Authentication Flow
1. User signs up with email/password
2. Firebase creates user account
3. Session token created
4. Middleware protects routes
5. Redirects to login if unauthorized

### Firestore Rules
```javascript
- Users can only read/write their own profile
- Users can read/write their own timetables
- Progress data is user-scoped
```

## ⚡ Performance Optimization

- **Code Splitting**: Each page loads only needed code
- **Image Optimization**: Next.js Image component (future)
- **Caching**: Firebase caching enabled
- **Animations**: GPU-accelerated with Framer Motion
- **Lazy Loading**: Components load on demand

## 🔄 State Management

### Current Approach
- **Firebase**: Persistent data
- **React Context**: Auth state
- **Component State**: Local UI state

### Future: Zustand
- Global state for app-wide data
- Lighter than Redux
- Supports middleware

## 📊 Database Schema

### Users Collection
```json
{
  "uid": "user123",
  "email": "student@example.com",
  "displayName": "John Doe",
  "subjects": ["AQA Triple Science", ...],
  "streakDays": 5,
  "totalHoursStudied": 42,
  "darkMode": true,
  "createdAt": "2024-01-15T10:30:00Z"
}
```

### Timetables Collection
```json
{
  "userId": "user123",
  "schedule": [
    {
      "date": "2024-01-20",
      "subject": "Edexcel Maths",
      "duration": 2,
      "topics": ["Algebra", "Equations"],
      "type": "theory",
      "timeSlot": "09:00-10:30"
    }
  ],
  "createdAt": "2024-01-15T10:30:00Z"
}
```

### Progress Collection
```json
{
  "userId": "user123",
  "subject": "AQA Triple Science",
  "topic": "Cell Structure",
  "mastery": 85,
  "lastReviewed": "2024-01-15T10:30:00Z"
}
```

## 🚀 Deployment Pipeline

```
Local Development (npm run dev)
    ↓
Push to GitHub
    ↓
Vercel detects push
    ↓
Vercel builds project
    ↓
Environment variables loaded
    ↓
Next.js build completes
    ↓
Deploy to Vercel CDN
    ↓
Live at https://ultimate-gcse-planner.vercel.app
```

## 🔌 API Endpoints

### POST `/api/timetable/generate`
```javascript
Request:
{
  "userId": "user123",
  "weeklyHours": 20,
  "startDate": "2024-01-20",
  "endDate": "2024-06-07",
  "studyStyle": "balanced",
  "breakDays": 2
}

Response:
{
  "success": true,
  "timetable": [...]
}
```

## 📈 Future Architecture Additions

- Microservices for AI tutoring
- Caching layer (Redis)
- CDN for media assets
- WebSocket for real-time features
- Message queue for async tasks
- Search engine (Elasticsearch)

---

**Architecture designed for scalability and maintenance** ✅
