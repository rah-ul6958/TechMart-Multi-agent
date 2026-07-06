"use client";

import { useChatStore, useUIStore } from "@/store";
import { chatAPI } from "@/services/api";
import { useRouter } from "next/navigation";
import { Plus, MessageSquare, Pin, Trash2, Search } from "lucide-react";
import { useState } from "react";

export default function Sidebar() {
  const router = useRouter();
  const { sessions, setSessions, currentSessionId, setCurrentSession, setMessages } = useChatStore();
  const { sidebarOpen } = useUIStore();
  const [search, setSearch] = useState("");

  const handleNewChat = () => {
    setCurrentSession(null);
    setMessages([]);
    router.push("/chat");
  };

  const handleSelectSession = async (sessionId: string) => {
    setCurrentSession(sessionId);
    try {
      const res = await chatAPI.history(sessionId);
      setMessages(res.data.messages || []);
      router.push("/chat");
    } catch (err) {
      console.error("Failed to load session");
    }
  };

  const handleDeleteSession = async (e: React.MouseEvent, sessionId: string) => {
    e.stopPropagation();
    try {
      await chatAPI.deleteSession(sessionId);
      const res = await chatAPI.sessions();
      setSessions(res.data.sessions || []);
      if (currentSessionId === sessionId) {
        setCurrentSession(null);
        setMessages([]);
      }
    } catch (err) {
      console.error("Failed to delete session");
    }
  };

  const handlePinSession = async (e: React.MouseEvent, sessionId: string) => {
    e.stopPropagation();
    try {
      await chatAPI.pinSession(sessionId);
      const res = await chatAPI.sessions();
      setSessions(res.data.sessions || []);
    } catch (err) {
      console.error("Failed to pin session");
    }
  };

  const filteredSessions = sessions.filter(
    (s) => s.title?.toLowerCase().includes(search.toLowerCase())
  );

  const pinnedSessions = filteredSessions.filter((s) => s.is_pinned);
  const regularSessions = filteredSessions.filter((s) => !s.is_pinned);

  if (!sidebarOpen) return null;

  return (
    <aside className="w-72 h-full bg-white dark:bg-gray-800 border-r border-gray-200 dark:border-gray-700 flex flex-col">
      <div className="p-4">
        <button
          onClick={handleNewChat}
          className="w-full flex items-center justify-center gap-2 px-4 py-2.5 bg-primary text-white rounded-lg hover:bg-primary/90 transition font-medium text-sm"
        >
          <Plus className="w-4 h-4" />
          New Chat
        </button>
      </div>

      <div className="px-4 pb-3">
        <div className="relative">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" />
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Search chats..."
            className="w-full pl-9 pr-3 py-2 text-sm border border-gray-200 dark:border-gray-600 rounded-lg bg-gray-50 dark:bg-gray-700 text-gray-900 dark:text-white placeholder-gray-400 focus:ring-2 focus:ring-primary/50 outline-none"
          />
        </div>
      </div>

      <div className="flex-1 overflow-y-auto scrollbar-thin px-2">
        {pinnedSessions.length > 0 && (
          <div className="mb-2">
            <p className="px-3 py-1.5 text-xs font-medium text-gray-400 uppercase">Pinned</p>
            {pinnedSessions.map((session) => (
              <SessionItem
                key={session.session_id}
                session={session}
                isActive={currentSessionId === session.session_id}
                onClick={() => handleSelectSession(session.session_id)}
                onDelete={(e) => handleDeleteSession(e, session.session_id)}
                onPin={(e) => handlePinSession(e, session.session_id)}
              />
            ))}
          </div>
        )}

        <div>
          {pinnedSessions.length > 0 && regularSessions.length > 0 && (
            <p className="px-3 py-1.5 text-xs font-medium text-gray-400 uppercase">Recent</p>
          )}
          {regularSessions.map((session) => (
            <SessionItem
              key={session.session_id}
              session={session}
              isActive={currentSessionId === session.session_id}
              onClick={() => handleSelectSession(session.session_id)}
              onDelete={(e) => handleDeleteSession(e, session.session_id)}
              onPin={(e) => handlePinSession(e, session.session_id)}
            />
          ))}
        </div>

        {filteredSessions.length === 0 && (
          <div className="text-center py-8 text-gray-400 text-sm">
            No conversations yet
          </div>
        )}
      </div>
    </aside>
  );
}

function SessionItem({ session, isActive, onClick, onDelete, onPin }: any) {
  return (
    <div
      onClick={onClick}
      className={`group flex items-center gap-2 px-3 py-2.5 rounded-lg cursor-pointer transition mb-0.5 ${
        isActive
          ? "bg-primary/10 text-primary"
          : "hover:bg-gray-100 dark:hover:bg-gray-700 text-gray-700 dark:text-gray-300"
      }`}
    >
      <MessageSquare className="w-4 h-4 shrink-0" />
      <span className="flex-1 text-sm truncate">{session.title || "New Conversation"}</span>
      <div className="hidden group-hover:flex items-center gap-1">
        <button onClick={onPin} className="p-1 hover:bg-gray-200 dark:hover:bg-gray-600 rounded">
          <Pin className="w-3 h-3" />
        </button>
        <button onClick={onDelete} className="p-1 hover:bg-red-100 dark:hover:bg-red-900/30 rounded text-red-500">
          <Trash2 className="w-3 h-3" />
        </button>
      </div>
    </div>
  );
}
