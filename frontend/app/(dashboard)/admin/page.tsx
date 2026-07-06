"use client";

import { useEffect, useState } from "react";
import { adminAPI, knowledgeAPI } from "@/services/api";
import { useAuthStore } from "@/store";
import { useRouter } from "next/navigation";
import {
  Users, MessageSquare, Clock, ThumbsUp, TrendingUp,
  Upload, FileText, Trash2, RefreshCw, BarChart3,
  AlertTriangle, CheckCircle, Activity
} from "lucide-react";

export default function AdminPage() {
  const { user } = useAuthStore();
  const router = useRouter();
  const [stats, setStats] = useState<any>(null);
  const [documents, setDocuments] = useState<string[]>([]);
  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);
  const [reindexing, setReindexing] = useState(false);

  useEffect(() => {
    if (user && user.role !== "admin") {
      router.push("/chat");
      return;
    }
    loadData();
  }, [user]);

  const loadData = async () => {
    try {
      const [dashRes, docRes] = await Promise.all([
        adminAPI.dashboard(),
        knowledgeAPI.documents(),
      ]);
      setStats(dashRes.data.stats);
      setDocuments(docRes.data.documents || []);
    } catch (err) {
      console.error("Failed to load admin data");
    } finally {
      setLoading(false);
    }
  };

  const handleUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    setUploading(true);
    try {
      await knowledgeAPI.upload(file);
      const docRes = await knowledgeAPI.documents();
      setDocuments(docRes.data.documents || []);
    } catch (err) {
      console.error("Upload failed");
    } finally {
      setUploading(false);
    }
  };

  const handleDelete = async (filename: string) => {
    try {
      await knowledgeAPI.delete(filename);
      setDocuments(documents.filter((d) => d !== filename));
    } catch (err) {
      console.error("Delete failed");
    }
  };

  const handleReindex = async () => {
    setReindexing(true);
    try {
      await adminAPI.reindex();
    } catch (err) {
      console.error("Reindex failed");
    } finally {
      setReindexing(false);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-full">
        <div className="animate-pulse text-gray-400">Loading dashboard...</div>
      </div>
    );
  }

  return (
    <div className="h-full overflow-y-auto scrollbar-thin p-6">
      <div className="max-w-7xl mx-auto">
        <div className="mb-8">
          <h1 className="text-2xl font-bold text-gray-900 dark:text-white">Admin Dashboard</h1>
          <p className="text-gray-500 dark:text-gray-400 mt-1">Monitor and manage your support platform</p>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
          <StatCard icon={<MessageSquare className="w-5 h-5" />} label="Conversations" value={stats?.total_conversations || 0} color="blue" />
          <StatCard icon={<Activity className="w-5 h-5" />} label="Total Messages" value={stats?.total_messages || 0} color="purple" />
          <StatCard icon={<Clock className="w-5 h-5" />} label="Avg Response" value={`${stats?.avg_response_time || 0}s`} color="green" />
          <StatCard icon={<ThumbsUp className="w-5 h-5" />} label="Satisfaction" value={`${stats?.satisfaction_score || 0}%`} color="yellow" />
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
          <div className="bg-white dark:bg-gray-800 rounded-xl border border-gray-200 dark:border-gray-700 p-6">
            <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4 flex items-center gap-2">
              <BarChart3 className="w-5 h-5 text-primary" />
              Agent Usage
            </h3>
            <div className="space-y-3">
              {Object.entries(stats?.agent_usage || {}).map(([agent, count]: [string, any]) => (
                <div key={agent} className="flex items-center justify-between">
                  <span className="text-sm text-gray-600 dark:text-gray-300">{agent}</span>
                  <div className="flex items-center gap-2">
                    <div className="w-32 h-2 bg-gray-100 dark:bg-gray-700 rounded-full overflow-hidden">
                      <div
                        className="h-full bg-primary rounded-full"
                        style={{ width: `${Math.min((count / Math.max(...Object.values(stats?.agent_usage || { a: 1 }).map(Number), 1)) * 100, 100)}%` }}
                      />
                    </div>
                    <span className="text-sm font-medium text-gray-900 dark:text-white w-8 text-right">{count}</span>
                  </div>
                </div>
              ))}
              {Object.keys(stats?.agent_usage || {}).length === 0 && (
                <p className="text-sm text-gray-400">No data yet</p>
              )}
            </div>
          </div>

          <div className="bg-white dark:bg-gray-800 rounded-xl border border-gray-200 dark:border-gray-700 p-6">
            <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4 flex items-center gap-2">
              <TrendingUp className="w-5 h-5 text-primary" />
              Sentiment Distribution
            </h3>
            <div className="space-y-3">
              {Object.entries(stats?.sentiment_distribution || {}).map(([sentiment, count]: [string, any]) => {
                const colors: Record<string, string> = {
                  positive: "bg-green-500",
                  neutral: "bg-gray-400",
                  negative: "bg-yellow-500",
                  frustrated: "bg-orange-500",
                  angry: "bg-red-500",
                };
                return (
                  <div key={sentiment} className="flex items-center justify-between">
                    <span className="text-sm text-gray-600 dark:text-gray-300 capitalize">{sentiment}</span>
                    <div className="flex items-center gap-2">
                      <div className="w-32 h-2 bg-gray-100 dark:bg-gray-700 rounded-full overflow-hidden">
                        <div className={`h-full ${colors[sentiment] || "bg-gray-400"} rounded-full`} style={{ width: `${Math.min((count / Math.max(...Object.values(stats?.sentiment_distribution || { a: 1 }).map(Number), 1)) * 100, 100)}%` }} />
                      </div>
                      <span className="text-sm font-medium text-gray-900 dark:text-white w-8 text-right">{count}</span>
                    </div>
                  </div>
                );
              })}
              {Object.keys(stats?.sentiment_distribution || {}).length === 0 && (
                <p className="text-sm text-gray-400">No data yet</p>
              )}
            </div>
          </div>
        </div>

        <div className="bg-white dark:bg-gray-800 rounded-xl border border-gray-200 dark:border-gray-700 p-6">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-lg font-semibold text-gray-900 dark:text-white flex items-center gap-2">
              <FileText className="w-5 h-5 text-primary" />
              Knowledge Base Documents
            </h3>
            <div className="flex items-center gap-2">
              <button
                onClick={handleReindex}
                disabled={reindexing}
                className="flex items-center gap-2 px-3 py-1.5 text-sm bg-gray-100 dark:bg-gray-700 text-gray-700 dark:text-gray-300 rounded-lg hover:bg-gray-200 dark:hover:bg-gray-600 transition disabled:opacity-50"
              >
                <RefreshCw className={`w-4 h-4 ${reindexing ? "animate-spin" : ""}`} />
                Reindex
              </button>
              <label className="flex items-center gap-2 px-3 py-1.5 text-sm bg-primary text-white rounded-lg hover:bg-primary/90 transition cursor-pointer">
                <Upload className="w-4 h-4" />
                {uploading ? "Uploading..." : "Upload"}
                <input type="file" className="hidden" accept=".pdf,.txt,.md" onChange={handleUpload} />
              </label>
            </div>
          </div>

          <div className="space-y-2">
            {documents.map((doc) => (
              <div key={doc} className="flex items-center justify-between p-3 bg-gray-50 dark:bg-gray-900 rounded-lg">
                <div className="flex items-center gap-3">
                  <FileText className="w-4 h-4 text-gray-400" />
                  <span className="text-sm text-gray-700 dark:text-gray-300">{doc}</span>
                </div>
                <button
                  onClick={() => handleDelete(doc)}
                  className="p-1.5 hover:bg-red-100 dark:hover:bg-red-900/30 rounded-lg text-red-500 transition"
                >
                  <Trash2 className="w-4 h-4" />
                </button>
              </div>
            ))}
            {documents.length === 0 && (
              <p className="text-sm text-gray-400 text-center py-4">No documents uploaded</p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

function StatCard({ icon, label, value, color }: { icon: React.ReactNode; label: string; value: any; color: string }) {
  const colors: Record<string, string> = {
    blue: "bg-blue-50 text-blue-600 dark:bg-blue-900/20 dark:text-blue-400",
    purple: "bg-purple-50 text-purple-600 dark:bg-purple-900/20 dark:text-purple-400",
    green: "bg-green-50 text-green-600 dark:bg-green-900/20 dark:text-green-400",
    yellow: "bg-yellow-50 text-yellow-600 dark:bg-yellow-900/20 dark:text-yellow-400",
  };

  return (
    <div className="bg-white dark:bg-gray-800 rounded-xl border border-gray-200 dark:border-gray-700 p-5">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm text-gray-500 dark:text-gray-400">{label}</p>
          <p className="text-2xl font-bold text-gray-900 dark:text-white mt-1">{value}</p>
        </div>
        <div className={`p-3 rounded-xl ${colors[color]}`}>
          {icon}
        </div>
      </div>
    </div>
  );
}
