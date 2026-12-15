export interface EvidenceChunk {
  id: string;
  source: string;
  quote: string;
  page?: number;
  timestamp?: number;
}

export interface Entity {
  id: string;
  name: string;
  type: string;
  aliases: string[];
}
