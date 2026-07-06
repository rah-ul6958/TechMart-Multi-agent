"use client";

import ReactMarkdown from "react-markdown";
import { Bot, User, Copy, Check, ThumbsUp, ThumbsDown } from "lucide-react";
import { useState } from "react";
import type { ChatMessage } from "@/types";

const agentColors: Record<string, string> = {
  "Billing Agent": "bg-green-100 text-green-700 dark:bg-green-900/30 dark:text-green-400",
  "Technical Agent": "bg-blue-100 text-blue-700 dark:bg-blue-900/30 dark:text-blue-400",
  "Product Agent": "bg-purple-100 text-purple-700 dark:bg-purple-900/30 dark:text-purple-400",
  "Complaint Agent": "bg-orange-100 text-orange-700 dark:bg-orange-900/30 dark:text-orange-400",
  "FAQ Agent": "bg-cyan-100 text-cyan-700 dark:bg-cyan-900/30 dark:text-cyan-400",
  "Escalation Agent": "bg-red-100 text-red-700 dark:bg-red-900/30 dark:text-red-400",
};

export default function MessageBubble({ message }: { message: ChatMessage }) {
  const isUser = message.role === "user";
  const [copied, setCopied] = useState(false);

  const copyToClipboard = () => {
    navigator.clipboard.writeText(message.content);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className={`flex items-start gap-3 animate-fade-in ${isUser ? "flex-row-reverse" : ""}`}>
      <div
        className={`w-8 h-8 rounded-full flex items-center justify-center shrink-0 ${
          isUser
            ? "bg-gray-200 dark:bg-gray-700"
            : "bg-primary/10"
        }`}
      >
        {isUser ? (
          <User className="w-4 h-4 text-gray-600 dark:text-gray-300" />
        ) : (
          <Bot className="w-4 h-4 text-primary" />
        )}
      </div>

      <div className={`max-w-[80%] ${isUser ? "text-right" : ""}`}>
        {!isUser && message.agent && (
          <div className="flex items-center gap-2 mb-1">
            <span className={`text-xs px-2 py-0.5 rounded-full font-medium ${agentColors[message.agent] || "bg-gray-100 text-gray-700"}`}>
              {message.agent}
            </span>
            {message.intent && (
              <span className="text-xs text-gray-400 capitalize">{message.intent}</span>
            )}
          </div>
        )}

        <div
          className={`rounded-2xl px-4 py-3 text-sm leading-relaxed ${
            isUser
              ? "bg-primary text-white rounded-tr-sm"
              : "bg-white dark:bg-gray-800 border border-gray-200 dark:border-gray-700 text-gray-800 dark:text-gray-200 rounded-tl-sm shadow-sm"
          }`}
        >
          {isUser ? (
            <p>{message.content}</p>
          ) : (
            <div className="prose prose-sm dark:prose-invert max-w-none">
              <ReactMarkdown>{message.content}</ReactMarkdown>
            </div>
          )}
        </div>

        {!isUser && (
          <div className="flex items-center gap-2 mt-1.5">
            <button
              onClick={copyToClipboard}
              className="p-1 hover:bg-gray-100 dark:hover:bg-gray-700 rounded text-gray-400 hover:text-gray-600 dark:hover:text-gray-300 transition"
            >
              {copied ? <Check className="w-3.5 h-3.5" /> : <Copy className="w-3.5 h-3.5" />}
            </button>
            <button className="p-1 hover:bg-gray-100 dark:hover:bg-gray-700 rounded text-gray-400 hover:text-green-500 transition">
              <ThumbsUp className="w-3.5 h-3.5" />
            </button>
            <button className="p-1 hover:bg-gray-100 dark:hover:bg-gray-700 rounded text-gray-400 hover:text-red-500 transition">
              <ThumbsDown className="w-3.5 h-3.5" />
            </button>
            <span className="text-xs text-gray-400 ml-1">
              {new Date(message.timestamp).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}
            </span>
          </div>
        )}

        {!isUser && message.sources && message.sources.length > 0 && (
          <div className="mt-1.5 flex flex-wrap gap-1">
            {message.sources.map((source, i) => (
              <span key={i} className="text-xs px-2 py-0.5 bg-gray-100 dark:bg-gray-700 text-gray-500 dark:text-gray-400 rounded">
                {source}
              </span>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
