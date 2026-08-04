import { useEffect, useState } from "react";

import api from "../services/api";

import Sidebar from "../components/Sidebar";
import Navbar from "../components/Navbar";
import StatCard from "../components/StatCard";
import VideoCard from "../components/VideoCard";
import HeatmapCard from "../components/HeatmapCard";
import CrowdChart from "../components/CrowdChart";
import RiskChart from "../components/RiskChart";
import AlertTable from "../components/AlertTable";

import {
FaUsers,
FaExclamationTriangle,
FaCamera,
FaShieldAlt
} from "react-icons/fa";



export default function Dashboard() {

  const [stats, setStats] = useState({
    people: 0,
    risk: "LOW",
    alerts: 0,
    cameras: 1,
  });

  useEffect(() => {
    fetchDashboard();
  }, []);

  async function fetchDashboard() {
    try {
      const res = await api.get("/dashboard");

      setStats({
        people: res.data.people,
        risk: res.data.risk,
        alerts: res.data.alerts,
        cameras: res.data.cameras,
      });

    } catch (err) {

      console.log(err);

      // Temporary values until backend is ready
      setStats({
        people: 42,
        risk: "LOW",
        alerts: 3,
        cameras: 5,
      });
    }
  }

  return (
    <div className="flex h-screen bg-slate-950 text-white">

      <Sidebar />

      <div className="flex-1 flex flex-col">

        <Navbar />

        <main className="p-6 overflow-y-auto">

          {/* Stats */}
          <div className="grid grid-cols-5 gap-5 mb-6">

            <StatCard
            title="People"
            value={stats.people}
            icon={<FaUsers />}
            color="text-cyan-400"
            />

            <StatCard
            title="Risk"
            value={stats.risk}
            icon={<FaShieldAlt />}
            color="text-green-400"
            />

            <StatCard
            title="Alerts"
            value={stats.alerts}
            icon={<FaExclamationTriangle />}
            color="text-red-400"
            />

            <StatCard
            title="Cameras"
            value={stats.cameras}
            icon={<FaCamera />}
            color="text-yellow-400"
            />

            <StatCard
            title="FPS"
            value="29"
            icon="⚡"
            color="text-purple-400"
            />

            

          </div>

          {/* Video + Heatmap */}
          <div className="grid grid-cols-2 gap-6 mb-6">

            <VideoCard />

            <HeatmapCard />

          </div>

          {/* Charts */}
          <div className="grid grid-cols-2 gap-6 mb-6">

            <CrowdChart />

            <RiskChart />

          </div>

          {/* Alerts */}
          <AlertTable />

        </main>

      </div>

    </div>
  );
}