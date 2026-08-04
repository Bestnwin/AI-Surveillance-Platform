export default function VideoCard(){

    return (

        <div className="bg-slate-900 rounded-xl p-4">

            <h2 className="text-lg font-semibold mb-3">
                Live Camera Feed
            </h2>


            <img
                src="http://127.0.0.1:8000/video/stream"
                className="rounded-lg w-full"
                alt="Live CCTV"
            />


        </div>

    );

}