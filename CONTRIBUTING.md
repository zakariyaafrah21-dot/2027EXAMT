# Contributing to Ultimate GCSE Planner

## 🤝 Contributing Guidelines

Welcome to the Ultimate GCSE 2027 Revision Planner! We appreciate contributions from developers, designers, and educators.

## 🎯 How to Get Started

### 1. Fork & Clone
```bash
git clone https://github.com/YOUR_USERNAME/ultimate-gcse-planner.git
cd ultimate-gcse-planner
```

### 2. Install & Setup
```bash
npm install
cp .env.local.example .env.local
# Add your Firebase credentials to .env.local
npm run dev
```

### 3. Create a Branch
```bash
git checkout -b feature/your-feature-name
```

### 4. Make Changes
```bash
# Edit files
npm run dev  # Test locally
```

### 5. Commit & Push
```bash
git add .
git commit -m "Add: Description of changes"
git push origin feature/your-feature-name
```

### 6. Create Pull Request
- Go to GitHub
- Click "Compare & pull request"
- Add description
- Wait for review

## 📋 Code Style

### TypeScript
- Use strict mode
- Add type annotations
- Export components properly

```typescript
// Good ✅
interface WidgetProps {
  title: string;
  value: number;
}

export const Widget: React.FC<WidgetProps> = ({ title, value }) => (
  <div>{title}: {value}</div>
);
```

### React Components
- Use functional components
- Implement error boundaries
- Add loading states

```typescript
// Good ✅
export default function MyComponent() {
  const [loading, setLoading] = useState(false);
  
  return (
    <div>
      {loading && <LoadingSpinner />}
      {/* content */}
    </div>
  );
}
```

### Tailwind CSS
- Use utility classes
- Avoid custom CSS when possible
- Maintain dark mode compatibility

```jsx
// Good ✅
<div className="bg-white dark:bg-slate-900 text-slate-900 dark:text-white">
  Content
</div>
```

## 🔄 Git Workflow

### Branch Naming
- `feature/add-new-feature` - New functionality
- `fix/bug-description` - Bug fixes
- `refactor/component-name` - Code improvements
- `docs/update-readme` - Documentation

### Commit Messages
```
Type: Description

feature: Add Pomodoro timer widget
fix: Resolve Firebase auth timeout issue
refactor: Simplify timetable generation logic
docs: Update deployment guide
```

## 🧪 Testing Requirements

Before submitting PR:

1. **No Console Errors**
   ```bash
   # Open DevTools console (F12)
   # Reload page
   # Should show no errors
   ```

2. **TypeScript Check**
   ```bash
   npm run type-check
   ```

3. **Lint Check**
   ```bash
   npm run lint
   ```

4. **Manual Testing**
   - Test on desktop
   - Test on mobile
   - Test on slow network (DevTools → 3G)

## 📚 Project Structure Reference

```
├── app/                      # Next.js pages
├── components/               # Reusable components
├── lib/                      # Utilities, hooks, config
├── data/                     # Static content
├── public/                   # Static assets
└── styles/                   # Global styles
```

## 🎨 Design System

### Colors
- Primary: Blue (#3B82F6)
- Secondary: Purple (#8B5CF6)
- Accent: Orange (#F59E0B)
- Dark: Slate-900 (#0F172A)

### Typography
- Headings: Bold, 24px-36px
- Body: Regular, 16px
- Small: 12px-14px

### Spacing
- xs: 4px
- sm: 8px
- md: 16px
- lg: 24px
- xl: 32px

### Components
- Buttons: 44px min height (mobile)
- Cards: 16px padding, rounded-xl
- Inputs: 40px height, rounded-lg

## 🚀 Adding Features

### Add New Subject Page

1. Create `/app/subjects/[subject]/page.tsx`
2. Add subject to constants
3. Update navigation
4. Test responsiveness

### Add New API Endpoint

1. Create `/app/api/[resource]/route.ts`
2. Export `POST`, `GET`, etc.
3. Add request validation
4. Test with cURL/Postman

### Add New Database Collection

1. Update Firestore schema in SETUP_GUIDE.md
2. Create utility functions in lib/
3. Add TypeScript types
4. Test data persistence

## 🐛 Bug Report Format

**Title:** Concise bug description

**Steps to Reproduce:**
1. First step
2. Second step
3. Expected vs actual

**Environment:**
- Browser: Chrome 120
- OS: Windows 11
- Device: Desktop

**Screenshots:** Attach if applicable

## ✨ Feature Request Format

**Title:** Clear feature description

**Problem:** What problem does this solve?

**Proposed Solution:** How should it work?

**Why:** Why is this important?

**Examples:** Any reference examples

## 📖 Documentation Standards

- Add JSDoc comments to functions
- Document complex logic
- Update README/docs when adding features
- Add TypeScript interfaces

```typescript
/**
 * Generates personalized GCSE revision timetable
 * @param userId - Student's user ID
 * @param weeklyHours - Study hours per week (5-40)
 * @param studyStyle - Study intensity ('balanced'|'intensive'|'gradual')
 * @returns Promise<ScheduleItem[]> - Generated schedule
 */
export async function generateTimetable(
  userId: string,
  weeklyHours: number,
  studyStyle: 'balanced' | 'intensive' | 'gradual'
): Promise<ScheduleItem[]> {
  // implementation
}
```

## 🔒 Security Guidelines

- Never commit `.env.local` (use `.env.local.example`)
- Never hardcode API keys
- Validate user input
- Use Firebase security rules
- Check authentication on protected routes

## 📱 Accessibility Requirements

- WCAG 2.1 Level AA minimum
- Alt text for images
- Keyboard navigation support
- Color not sole indicator
- Sufficient contrast (4.5:1 for text)
- 44px minimum touch targets

## 🚀 Performance Goals

- Lighthouse Performance: 80+
- Page load time: < 3 seconds
- Time to Interactive: < 4 seconds
- Cumulative Layout Shift: < 0.1

## 💬 Questions?

- 📧 Email: dev@example.com
- 🐦 Twitter: @gcse2027planner
- 📚 Docs: See README.md
- 🆘 Issues: GitHub Issues tab

## 🎓 Helpful Resources

- [Next.js Documentation](https://nextjs.org/docs)
- [React Documentation](https://react.dev)
- [Firebase Documentation](https://firebase.google.com/docs)
- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)

## 📋 Pre-Submit Checklist

- [ ] Code follows style guidelines
- [ ] No TypeScript errors
- [ ] Tests pass locally
- [ ] Documentation updated
- [ ] No console errors
- [ ] Responsive on mobile
- [ ] Commit message is clear
- [ ] No commented-out code
- [ ] Environment variables not committed
- [ ] Feature works as described

---

**Thank you for contributing to make GCSE revision better for students! 🎓✨**
