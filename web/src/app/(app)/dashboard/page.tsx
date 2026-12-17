import Image from "next/image";
import Link from "next/link";

const sections = [
  { href: "/advocates", title: "Advocates", text: "Browse profiles and contact an advocate.", img: "/images/advocates.jpg" },
  { href: "/case-types", title: "Case Information", text: "Understand different types of cases.", img: "/images/cases.jpg" },
  { href: "/hearing-rules", title: "Hearing Rules", text: "Rules and regulations for hearings.", img: "/images/rules.jpg" },
  { href: "/chat", title: "FAQ Help", text: "Ask your doubts to our assistant.", img: "/images/faq.jpg" },
];

export default function DashboardPage() {
  return (
    <div className="space-y-8">
      <section className="relative h-48 overflow-hidden rounded-2xl sm:h-64">
        <Image src="/images/hero.jpg" alt="Courtroom" fill priority sizes="(max-width: 1152px) 100vw, 1152px" className="object-cover" />
        <div className="absolute inset-0 bg-slate-900/55" />
        <div className="absolute inset-0 flex flex-col justify-center px-6 text-white sm:px-10">
          <h1 className="text-2xl font-semibold sm:text-4xl">Your legal help desk</h1>
          <p className="mt-2 max-w-md text-sm text-slate-200 sm:text-base">
            Find the right advocate, understand your case and know the hearing rules.
          </p>
        </div>
      </section>

      <section className="grid gap-4 sm:grid-cols-2">
        {sections.map((s) => (
          <Link key={s.href} href={s.href} className="group overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-sm transition hover:shadow-md">
            <div className="relative h-36">
              <Image src={s.img} alt={s.title} fill sizes="(max-width: 640px) 100vw, 576px" className="object-cover transition group-hover:scale-105" />
            </div>
            <div className="p-4">
              <h2 className="font-semibold text-slate-900">{s.title}</h2>
              <p className="mt-1 text-sm text-slate-600">{s.text}</p>
            </div>
          </Link>
        ))}
      </section>

      <p className="text-center text-xs text-slate-500">
        General information only, not legal advice.
      </p>
    </div>
  );
}