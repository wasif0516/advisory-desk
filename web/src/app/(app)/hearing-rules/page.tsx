
"use client";

import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import type { HearingRule } from "@/lib/types";

export default function HearingRulesPage() {
  const [rules, setRules] = useState<HearingRule[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    api<HearingRule[]>("/hearing-rules")
      .then(setRules)
      .catch((err) => setError(err instanceof Error ? err.message : "Could not load"))
      .finally(() => setLoading(false));
  }, []);

  const grouped = rules.reduce<Record<string, HearingRule[]>>((acc, r) => {
    (acc[r.category] ||= []).push(r);
    return acc;
  }, {});

  return (
    <div className="mx-auto max-w-3xl space-y-6">
      <div>
        <h1 className="text-2xl font-semibold text-slate-900">Hearing Rules</h1>
        <p className="text-sm text-slate-600">Rules and regulations to know before a hearing.</p>
      </div>

      {error && <p className="text-sm text-red-600">{error}</p>}
      {loading && <p className="text-sm text-slate-500">Loading...</p>}
      {!loading && !error && rules.length === 0 && <p className="text-sm text-slate-500">No rules added yet.</p>}

      {Object.entries(grouped).map(([category, items]) => (
        <section key={category} className="space-y-3">
          <h2 className="text-lg font-semibold text-blue-900">{category}</h2>
          {items.map((r) => (
            <details key={r.id} className="rounded-xl border border-slate-200 bg-white p-4">
              <summary className="cursor-pointer font-medium text-slate-900">{r.title}</summary>
              <p className="mt-2 whitespace-pre-line text-sm text-slate-700">{r.content}</p>
            </details>
          ))}
        </section>
      ))}
    </div>
  );
}