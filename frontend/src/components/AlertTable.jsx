export default function AlertTable() {
  return (
    <div className="bg-slate-900 rounded-2xl p-5 border border-slate-800">
      <h2 className="text-lg font-semibold mb-4">
        Recent Alerts
      </h2>

      <table className="w-full text-left">
        <thead>
          <tr className="text-slate-400 border-b border-slate-700">
            <th className="py-2">Time</th>
            <th>Camera</th>
            <th>Risk</th>
            <th>Status</th>
          </tr>
        </thead>

        <tbody>
          <tr>
            <td className="py-3">12:10</td>
            <td>Camera 1</td>
            <td className="text-red-400">HIGH</td>
            <td>⚠️ Active</td>
          </tr>

          <tr>
            <td className="py-3">12:15</td>
            <td>Camera 2</td>
            <td className="text-yellow-400">MEDIUM</td>
            <td>Monitoring</td>
          </tr>

          <tr>
            <td className="py-3">12:20</td>
            <td>Camera 3</td>
            <td className="text-green-400">LOW</td>
            <td>Normal</td>
          </tr>
        </tbody>
      </table>
    </div>
  );
}