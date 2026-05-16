import type { NextRequest } from 'next/server';
import { NextResponse } from 'next/server';

export function middleware(request: NextRequest) {
  // Get the pathname of the request
  const { pathname } = request.nextUrl;

  // Protected routes that require authentication
  const protectedRoutes = [
    '/dashboard',
    '/timetable',
    '/timetable-generator',
    '/calendar',
    '/subjects',
    '/profile',
  ];

  // Check if the current route is protected
  const isProtected = protectedRoutes.some(route => pathname.startsWith(route));

  // Get the auth token (this would be set by Firebase)
  const hasAuth = request.cookies.has('auth-token');

  // If accessing a protected route without auth, redirect to login
  if (isProtected && !hasAuth) {
    return NextResponse.redirect(new URL('/auth/login', request.url));
  }

  // If accessing auth pages while logged in, redirect to dashboard
  if (pathname.startsWith('/auth') && hasAuth) {
    return NextResponse.redirect(new URL('/dashboard', request.url));
  }

  return NextResponse.next();
}

export const config = {
  matcher: [
    /*
     * Match all request paths except for the ones starting with:
     * - api (API routes)
     * - _next/static (static files)
     * - _next/image (image optimization files)
     * - favicon.ico (favicon file)
     */
    '/((?!api|_next/static|_next/image|favicon.ico).*)',
  ],
};
