"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import type { CaseTypeDetail } from "@/lib/types";

export default function CaseTypeDetailPage() {
  const { id } = useParams<{ id: string }>();
  const [data, setData] = useState<CaseTypeDetail | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    api<CaseTypeDetail>(`/case-types/${id}`)
      .then(setData)
      .catch((err) => setError(err instanceof Error ? err.message : "Could not load"));
  }, [id]);

  if (error) return <p className="text-red-600">{error}</p>;
  if (!data) return <p className="text-slate-500">Loading...</p>;

  return (
    <div className="mx-auto max-w-3xl space-y-6">
      <Link href="/case-types" className="text-sm text-blue-800 underline">← Back to case types</Link>

      <div>
        <h1 className="text-2xl font-semibold text-slate-900">{data.name}</h1>
        {data.description && <p className="mt-1 text-slate-600">{data.description}</p>}
      </div>

      {data.infos.length === 0 && <p className="text-sm text-slate-500">No information added yet.</p>}

      <div className="space-y-3">
        {data.infos.map((info) => (
          <details key={info.id} className="rounded-xl border border-slate-200 bg-white p-4" open>
            <summary className="cursor-pointer font-medium text-slate-900">{info.title}</summary>
            <p className="mt-2 whitespace-pre-line text-sm text-slate-700">{info.content}</p>
          </details>
        ))}
      </div>

      <div className="flex flex-wrap gap-3">
        <Link href={`/advocates`} className="rounded-lg bg-blue-800 px-4 py-2 text-sm font-medium text-white hover:bg-blue-900">
          Find an advocate
        </Link>
        <Link href="/chat" className="rounded-lg border border-blue-800 px-4 py-2 text-sm font-medium text-blue-800 hover:bg-blue-50">
          Ask a question
        </Link>
      </div>
    </div>
  );
}