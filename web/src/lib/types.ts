export type CaseType = {
  id: number;
  name: string;
  description: string | null;
};

export type AdvocateListItem = {
  id: number;
  full_name: string;
  city: string;
  experience_years: number;
  photo_url: string | null;
  case_types: CaseType[];
};

export type AdvocateDetail = AdvocateListItem & {
  languages: string | null;
  bio: string | null;
  phone: string | null;
  email: string | null;
};
export type CaseInfo = {
  id: number;
  title: string;
  content: string;
  position: number;
};

export type CaseTypeDetail = CaseType & { infos: CaseInfo[] };

export type HearingRule = {
  id: number;
  category: string;
  title: string;
  content: string;
  position: number;
};

export type ChatResponse = {
  answer: string;
  sources: string[];
};