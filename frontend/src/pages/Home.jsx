import Navbar from '../components/Navbar';
import HeroSection from '../components/HeroSection';
import SampleECG from '../components/SampleECG';
import Disclaimer from '../components/Disclaimer';

export default function Home() {
    return (
        <div className="min-h-screen bg-background dark:bg-slate-900 font-sans transition-colors duration-200">
            <Navbar />
            <main className="container mx-auto px-4 pb-20">
                <HeroSection />

                <section className="max-w-5xl mx-auto mt-12 mb-20 px-4">
                    <SampleECG />
                </section>

                <footer className="text-center text-textSecondary text-sm py-8 border-t border-border mt-12">
                    <Disclaimer />
                    <div className="mt-8">
                        &copy; {new Date().getFullYear()} ECG Insight AI Project. Research Edition.
                    </div>
                </footer>
            </main>
        </div>
    );
}
