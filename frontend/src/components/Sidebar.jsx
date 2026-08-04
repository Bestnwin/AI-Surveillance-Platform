import {
  LayoutDashboard,
  Camera,
  Activity,
  Bell,
  Settings,
  Shield,
} from "lucide-react";

const menu = [
  { icon: LayoutDashboard, name: "Dashboard" },
  { icon: Camera, name: "Cameras" },
  { icon: Activity, name: "Analytics" },
  { icon: Bell, name: "Alerts" },
  { icon: Settings, name: "Settings" },
];

export default function Sidebar() {
  return (
    <aside className="w-64 bg-slate-900 border-r border-slate-800 flex flex-col">

      {/* Logo */}
      <div className="h-20 flex items-center gap-3 px-6 border-b border-slate-800">
        <Shield size={34} className="text-cyan-400" />

        <div>
          <h1 className="text-xl font-bold">Surveillance AI</h1>
          <p className="text-xs text-slate-400">
            Crowd Monitoring
          </p>
        </div>
      </div>

      {/* Menu */}
      <nav className="flex-1 mt-6">

        {menu.map((item) => {

          const Icon = item.icon;

          return (
            <button
              key={item.name}
              className="w-full flex items-center gap-4 px-6 py-4 hover:bg-slate-800 transition-all"
            >
              <Icon size={22} />

              <span>{item.name}</span>
            </button>
          );
        })}
      </nav>

      {/* Bottom */}
      <div className="p-5 border-t border-slate-800">

        <div className="rounded-xl bg-slate-800 p-4">

          <p className="text-sm text-slate-400">
            Backend
          </p>

          <h2 className="text-green-400 font-semibold">
            Connected
          </h2>

        </div>

      </div>

    </aside>
  );
}