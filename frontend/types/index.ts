export interface User {
  user_id: string;
  username: string;
  email: string;
  role: "user" | "admin";
}

export interface TokenPair {
  access_token: string;
  refresh_token: string;
  token_type: string;
}

export interface ChatMessage {
  role: "user" | "assistant";
  content: string;
  agent?: string;
  intent?: string;
  sentiment?: string;
  sources?: string[];
  timestamp: string;
  message_id?: string;
}

export interface Session {
  session_id: string;
  title: string;
  is_pinned: boolean;
  created_at: string;
  updated_at: string;
}

export interface ChatResponse {
  response: string;
  session_id: string;
  agent: string;
  intent: string;
  sentiment?: string;
  sources?: string[];
  message_id?: string;
}

export interface Ticket {
  ticket_id: string;
  email: string;
  subject: string;
  description: string;
  priority: "low" | "medium" | "high" | "urgent";
  status: "open" | "in_progress" | "resolved" | "closed";
  category: string;
  created_at: string;
}

export interface Analytics {
  total_conversations: number;
  total_messages: number;
  avg_response_time: number;
  agent_usage: Record<string, number>;
  sentiment_distribution: Record<string, number>;
  satisfaction_score: number;
}
