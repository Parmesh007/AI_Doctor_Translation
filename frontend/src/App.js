import './App.css';
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom';
import { Toaster } from '@/components/ui/sonner';
import Landing from './pages/Landing';
import Analyze from './pages/Analyze';
import Detail from './pages/Detail';
import Saved from './pages/Saved';
import NotFound from './pages/NotFound';
import { Stethoscope } from 'lucide-react';

function Header() {
    return (
        <header
            className="sticky top-0 z-30 border-b bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/80"
            data-testid="app-header"
        >
            <div className="mx-auto flex h-16 max-w-6xl items-center justify-between px-4 sm:px-6 lg:px-8">
                <Link
                    to="/"
                    className="flex items-center gap-2.5"
                    data-testid="logo-link"
                >
                    <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-primary text-primary-foreground shadow-sm">
                        <Stethoscope className="h-5 w-5" />
                    </div>
                    <div className="flex flex-col leading-tight">
                        <span className="font-display text-base font-semibold tracking-tight">
                            AI Doctor Translator
                        </span>
                        <span className="text-[11px] text-muted-foreground">
                            Patient Understanding Engine
                        </span>
                    </div>
                </Link>
                <nav className="flex items-center gap-1.5 sm:gap-3">
                    <Link
                        to="/analyze"
                        className="rounded-lg px-3 py-2 text-sm font-medium hover:bg-secondary"
                        data-testid="nav-analyze"
                    >
                        Analyze
                    </Link>
                    <Link
                        to="/saved"
                        className="rounded-lg px-3 py-2 text-sm font-medium hover:bg-secondary"
                        data-testid="nav-saved"
                    >
                        Saved
                    </Link>
                </nav>
            </div>
        </header>
    );
}

function Footer() {
    return (
        <footer
            className="mt-20 border-t bg-card/30"
            data-testid="app-footer"
        >
            <div className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8 py-8 text-sm text-muted-foreground">
                <p>
                    Built with care for India. Always confirm important
                    medical decisions with your doctor.
                </p>
                <p className="mt-1 text-xs">
                    AI Doctor Translator — Patient Understanding Engine •
                    Hackathon prototype, not a substitute for medical advice.
                </p>
            </div>
        </footer>
    );
}

function Layout({ children }) {
    return (
        <div className="min-h-screen bg-background text-foreground">
            <Header />
            <main className="relative z-[1]">{children}</main>
            <Footer />
        </div>
    );
}

export default function App() {
    return (
        <BrowserRouter>
            <Layout>
                <Routes>
                    <Route path="/" element={<Landing />} />
                    <Route path="/analyze" element={<Analyze />} />
                    <Route
                        path="/prescription/:id"
                        element={<Detail />}
                    />
                    <Route path="/saved" element={<Saved />} />
                    <Route path="*" element={<NotFound />} />
                </Routes>
            </Layout>
            <Toaster richColors closeButton position="top-center" />
        </BrowserRouter>
    );
}
