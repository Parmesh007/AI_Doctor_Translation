import { Link } from 'react-router-dom';
import { Button } from '@/components/ui/button';

export default function NotFound() {
    return (
        <div
            className="mx-auto max-w-xl px-4 py-24 text-center"
            data-testid="page-notfound"
        >
            <p className="font-display text-6xl font-semibold">404</p>
            <p className="mt-2 text-muted-foreground">
                We couldn't find that page.
            </p>
            <Link to="/" className="inline-block mt-6">
                <Button data-testid="notfound-home">Back to home</Button>
            </Link>
        </div>
    );
}
