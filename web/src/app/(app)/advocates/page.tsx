"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import type { AdvocateListItem, CaseType } from "@/lib/types";

export function initials(name: string) {
  return name
    .split(" ")
    .filter(Boolean)
    .slice(0, 2)
    .map((w) => w[0].toUpperCase())
    .join("");
}

export default function AdvocatesPage() {
  const [advocates, setAdvocates] = useState<AdvocateListItem[]>([]);
  const [caseTypes, setCaseTypes] = useState<CaseType[]>([]);
  const [q, setQ] = useState("");
  const [city, setCity] = useState("");
  const [caseTypeId, setCaseTypeId] = useState("");
  const [minExp, setMinExp] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    api<CaseType[]>("/case-types").then(setCaseTypes).catch(() => {});
  }, []);

  useEffect(() => {
    const timer = setTimeout(async () => {
      setLoading(true);
      setError("");
      const params = new URLSearchParams();
      if (q) params.set("q", q);
      if (city) params.set("city", city);
      if (caseTypeId) params.set("case_type_id", caseTypeId);
      if (minExp) params.set("min_experience", minExp);
      try {
        setAdvocates(await api<AdvocateListItem[]>(`/advocates?${params}`));
      } catch (err) {
        setError(err instanceof Error ? err.message : "Could not load advocates");
      } finally {
        setLoading(false);
      }
    }, 300);
    return () => clearTimeout(timer);
  }, [q, city, caseTypeId, minExp]);

  const field =
    "w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 outline-none focus:border-blue-700";

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold text-slate-900">Advocates</h1>
        <p className="text-sm text-slate-600">Search and contact an advocate for your case.</p>
      </div>

      <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
        <input placeholder="Search by name" value={q} onChange={(e) => setQ(e.target.value)} className={field} />
        <input placeholder="City" value={city} onChange={(e) => setCity(e.target.value)} className={field} />
        <select value={caseTypeId} onChange={(e) => setCaseTypeId(e.target.value)} className={field}>
          <option value="">All case types</option>
          {caseTypes.map((c) => (
            <option key={c.id} value={c.id}>{c.name}</option>
          ))}
        </select>
        <select value={minExp} onChange={(e) => setMinExp(e.target.value)} className={field}>
          <option value="">Any experience</option>
          <option value="3">3+ years</option>
          <option value="5">5+ years</option>
          <option value="10">10+ years</option>
        </select>
      </div>

      {error && <p className="text-sm text-red-600">{error}</p>}
      {loading && <p className="text-sm text-slate-500">Loading...</p>}
      {!loading && !error && advocates.length === 0 && (
        <p className="text-sm text-slate-500">No advocates found. Try changing the filters.</p>
      )}

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {advocates.map((a) => (
          <Link
            key={a.id}
            href={`/advocates/${a.id}`}
            className="rounded-2xl border border-slate-200 bg-white p-4 shadow-sm transition hover:shadow-md"
          >
            <div className="flex items-center gap-3">
              <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-full bg-blue-100 font-semibold text-blue-900">
                {initials(a.full_name)}
              </div>
              <div className="min-w-0">
                <h2 className="truncate font-semibold text-slate-900">{a.full_name}</h2>
                <p className="text-sm text-slate-600">
                  {a.city} · {a.experience_years} yrs
                </p>
              </div>
            </div>
            <div className="mt-3 flex flex-wrap gap-2">
              {a.case_types.map((c) => (
                <span key={c.id} className="rounded-full bg-slate-100 px-2 py-0.5 text-xs text-slate-700">
                  {c.name}
                </span>
              ))}
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
}