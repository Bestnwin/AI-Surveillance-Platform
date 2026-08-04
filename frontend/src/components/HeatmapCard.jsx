import { Flame } from "lucide-react";

export default function HeatmapCard() {

return(

<div className="bg-slate-900 rounded-xl border border-slate-700 overflow-hidden">

<div className="p-4 border-b border-slate-700 flex items-center gap-2">

<Flame className="text-red-500"/>

<h2 className="font-semibold">
Crowd Heatmap
</h2>

</div>

<div className="h-[420px] bg-black flex items-center justify-center">

<p className="text-gray-500">
Heatmap will load here
</p>

</div>

</div>

)

}