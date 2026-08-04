export default function StatCard({
  title,
  value,
  icon,
  color
}) {
  return (
    <div className="bg-slate-900 rounded-xl p-5 border border-slate-700 hover:border-cyan-500 transition">

      <div className="flex justify-between items-center">

        <div>

          <p className="text-gray-400 text-sm">
            {title}
          </p>

          <h1 className={`text-4xl font-bold mt-2 ${color}`}>
            {value}
          </h1>

        </div>

        <div className="text-4xl">
          {icon}
        </div>

      </div>

    </div>
  );
}