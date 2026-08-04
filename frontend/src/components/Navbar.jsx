import { Bell, Search } from "lucide-react";

export default function Navbar() {
  return (
    <header className="h-20 bg-slate-900 border-b border-slate-800 flex items-center justify-between px-8">

      <div>

        <h1 className="text-2xl font-bold">
          Dashboard
        </h1>

        <p className="text-slate-400">
          Real-Time Surveillance System
        </p>

      </div>

      <div className="flex items-center gap-6">

        <Search className="cursor-pointer" />

        <Bell className="cursor-pointer" />

        <img
          src="https://i.pravatar.cc/45"
          className="rounded-full"
          alt="profile"
        />

      </div>

    </header>
  );
}