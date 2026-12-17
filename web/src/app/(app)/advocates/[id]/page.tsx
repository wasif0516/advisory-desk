"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import type { AdvocateDetail } from "@/lib/types";
import { initials } from "@/lib/utils";

export default function AdvocateProfilePage() {
  const { id } = useParams<{ id: string }>();
  const [advocate, setAdvocate] = useState<AdvocateDetail | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    api<AdvocateDetail>(`/advocates/${id}`)
      .then(setAdvocate)
      .catch((err) => setError(err instanceof Error ? err.message : "Could not load profile"));
  }, [id]);

  if (error) return <p className="text-red-600">{error}</p>;
  if (!advocate) return <p className="text-slate-500">Loading...</p>;

  return (
    <div className="mx-auto max-w-2xl space-y-6">
      <Link href="/advocates" className="text-sm text-blue-800 underline">← Back to advocates</Link>

      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center gap-4">
          <div className="flex h-16 w-16 items-center justify-center rounded-full bg-blue-100 text-xl font-semibold text-blue-900">
            {initials(advocate.full_name)}
          </div>
          <div>
            <h1 className="text-xl font-semibold text-slate-900">{advocate.full_name}</h1>
            <p className="text-sm text-slate-600">
              {advocate.city} · {advocate.experience_years} years experience
            </p>
          </div>
        </div>

        <div className="mt-4 flex flex-wrap gap-2">
          {advocate.case_types.map((c) => (
            <span key={c.id} className="rounded-full bg-slate-100 px-3 py-1 text-xs text-slate-700">
              {c.name}
            </span>
          ))}
        </div>

        {advocate.languages && (
          <p className="mt-4 text-sm text-slate-700">
            <span className="font-medium">Languages:</span> {advocate.languages}
          </p>
        )}
        {advocate.bio && <p className="mt-3 text-sm text-slate-700">{advocate.bio}</p>}

        <div className="mt-6 flex flex-col gap-3 sm:flex-row">
          {advocate.email && (
            <a
              href={`mailto:${advocate.email}`}
              className="rounded-lg bg-blue-800 px-4 py-2 text-center text-sm font-medium text-white hover:bg-blue-900"
            >
              Email {advocate.email}
            </a>
          )}
          {advocate.phone && (
            <a
              href={`tel:${advocate.phone}`}
              className="rounded-lg border border-blue-800 px-4 py-2 text-center text-sm font-medium text-blue-800 hover:bg-blue-50"
            >
              Call {advocate.phone}
            </a>
          )}
        </div>
      </div>
    </div>
  );
}