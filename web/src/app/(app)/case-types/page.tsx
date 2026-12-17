"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import type { CaseType } from "@/lib/types";

export default function CaseTypesPage() {
  const [items, setItems] = useState<CaseType[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    api<CaseType[]>("/case-types")
      .then(setItems)
      .catch((err) => setError(err instanceof Error ? err.message : "Could not load"))
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold text-slate-900">Case Information</h1>
        <p className="text-sm text-slate-600">Choose a case type to read about it.</p>
      </div>

      {error && <p className="text-sm text-red-600">{error}</p>}
      {loading && <p className="text-sm text-slate-500">Loading...</p>}
      {!loading && !error && items.length === 0 && (
        <p className="text-sm text-slate-500">No case types yet.</p>
      )}

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {items.map((c) => (
          <Link
            key={c.id}
            href={`/case-types/${c.id}`}
            className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm transition hover:shadow-md"
          >
            <h2 className="font-semibold text-slate-900">{c.name}</h2>
            {c.description && <p className="mt-1 line-clamp-3 text-sm text-slate-600">{c.description}</p>}
          </Link>
        ))}
      </div>
    </div>
  );
}