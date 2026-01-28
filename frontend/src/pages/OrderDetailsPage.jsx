import React, { useState, useEffect } from 'react';
import { Asterisk, User, MapPin } from 'lucide-react';
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';
import L from 'leaflet';
import icon from 'leaflet/dist/images/marker-icon.png';
import iconShadow from 'leaflet/dist/images/marker-shadow.png';
import { supabase } from '../lib/supabaseClient';

// Fix Leaflet Default Icon
let DefaultIcon = L.icon({
    iconUrl: icon,
    shadowUrl: iconShadow,
    iconSize: [25, 41],
    iconAnchor: [12, 41]
});
L.Marker.prototype.options.icon = DefaultIcon;

const OrderDetailsPage = ({ order, onBack, onProfileClick, onDelivered, user }) => {
    const [isDispatchClicked, setIsDispatchClicked] = React.useState(false);
    const [wlpStats, setWlpStats] = useState({ current: 0, target: 0 });

    // Fetch WLP Stats for the Logged-in User (app_employees)
    useEffect(() => {
        const fetchStats = async () => {
            if (supabase && user) {
                const { data } = await supabase.from('app_employees').select('*').eq('id', user.id).single();
                if (data) {
                    setWlpStats({
                        current: data.points_achieved_today,
                        target: data.daily_goal_points || 10000
                    });
                }
            }
        };
        fetchStats();
    }, [user]);

    // Dispatch Handler
    const handleDispatch = async () => {
        setIsDispatchClicked(true);
        if (supabase && order?.id) {
            await supabase.from('orders').update({ status: 'Live' }).eq('id', order.id);
        }
    };

    // Delivered Handler
    const handleDelivered = async () => {
        if (supabase && order?.id && user) {
            try {
                // 1. Update Order Status
                const { error: orderError } = await supabase.from('orders').update({ status: 'Delivered' }).eq('id', order.id);
                if (orderError) throw orderError;

                // 2. Fetch fresh Employee Data from app_employees
                const { data: employee, error: empError } = await supabase.from('app_employees').select('*').eq('id', user.id).single();

                if (employee) {
                    const currentPoints = employee.points_achieved_today || 0;
                    const orderPoints = order.wlp_points || 0;
                    const newPoints = currentPoints + orderPoints;

                    // 3. Update Employee Points
                    await supabase.from('app_employees').update({ points_achieved_today: newPoints }).eq('id', user.id);
                    console.log(`Updated Points to: ${newPoints}`);
                }
            } catch (err) {
                console.error("Error in delivery update:", err);
            }
        }
        onDelivered(); // Navigate to Delivered Page
    };

    // Map Configuration

    // Default center or order pickup location
    const center = {
        lat: order?.pickup_lat || 40.7128,
        lng: order?.pickup_lon || -74.0060
    };

    if (!order) {
        return <div className="bg-black min-h-screen text-white flex items-center justify-center">Loading or No Order Selected...</div>;
    }

    const wlpPercent = Math.min((wlpStats.current / (wlpStats.target || 1)) * 100, 100);

    return (
        <div className="bg-black min-h-screen text-white flex flex-col font-sans">
            <div className="px-5 py-6">
                <div className="flex justify-between items-start mb-6">
                    <div className="flex gap-2">
                        <Asterisk className="w-8 h-8 text-white mt-1" />
                        <div>
                            <h1 className="text-lg font-bold leading-none tracking-wide text-white decoration-none">FAIR DISPATCH<br />ENGINE</h1>
                        </div>
                    </div>
                    <div
                        className="bg-white rounded-full p-0.5 cursor-pointer hover:opacity-90 active:scale-95 transition-all"
                        onClick={onProfileClick}
                        title="User Profile"
                    >
                        <User className="w-6 h-6 text-black fill-black cursor-pointer" />
                    </div>
                </div>

                {/* WLP Bar Section */}
                <div className="glossy rounded-lg p-3 mb-2">
                    <div className="flex justify-between items-center mb-1 px-1">
                        <span className="text-xs font-semibold text-gray-400">WLP Bar</span>
                    </div>
                    <div className="relative w-full h-4 bg-zinc-800/50 rounded-full overflow-hidden border border-white/5">
                        <div
                            className="absolute top-0 left-0 h-full bg-white/90 backdrop-blur-sm rounded-full transition-all duration-500 ease-out shadow-[0_0_10px_rgba(255,255,255,0.5)]"
                            style={{ width: `${wlpPercent}% ` }}
                        ></div>
                        <span className="absolute inset-0 flex items-center justify-center text-[10px] font-bold text-black mix-blend-screen z-10">
                            {wlpStats.current}/{wlpStats.target}
                        </span>
                    </div>
                    <div className="text-center mt-1">
                        <span className="text-xs text-gray-300">WLP({wlpStats.current}/{wlpStats.target})</span>
                    </div>
                </div>

                <div className="flex justify-end">
                    <button
                        onClick={onBack}
                        className="text-xs font-semibold bg-zinc-800 hover:bg-zinc-700 text-white px-3 py-1.5 rounded-full border border-zinc-600 transition-colors flex items-center gap-1 active:scale-95"
                    >
                        Back to Home
                    </button>
                </div>
            </div>

            <div className="flex-1 px-4 pb-6">
                <div className="bg-[#1c1c1e] rounded-2xl border border-zinc-700 p-5 shadow-lg relative min-h-[600px] flex flex-col">
                    <div className="space-y-4 mb-4">
                        <DetailField label="NAME" value={order.customer_name} />
                        <DetailField label="ADDRESS" value={order.address} />
                        <DetailField label="PHONE NO" value={order.phone_number || 'N/A'} />
                    </div>

                    <div className="space-y-1 mb-4">
                        <p className="text-sm"><span className="text-gray-300">DELIVERY DATE : </span> <span className="text-white font-medium">{new Date(order.delivery_date).toLocaleDateString()}</span></p>
                        <p className="text-sm"><span className="text-gray-300">WLP POINTS: </span> <span className="text-white font-medium">{order.wlp_points || 0} PTS+</span></p>
                    </div>

                    <div className="mb-4">
                        <p className="text-sm text-gray-300 mb-1">EXPLAINATION</p>
                        <p className="text-xs text-gray-400 italic mb-2">{order.explanation || "No explanation provided."}</p>
                    </div>

                    {/* OpenStreetMap Section */}
                    <div className="w-full h-32 bg-[#2a2a2e] rounded-lg mb-4 relative overflow-hidden flex items-center justify-center border border-zinc-700 z-0">
                        <MapContainer
                            center={[center.lat, center.lng]}
                            zoom={13}
                            style={{ width: '100%', height: '100%' }}
                            scrollWheelZoom={false}
                        >
                            <TileLayer
                                attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
                                url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                            />
                            <Marker position={[center.lat, center.lng]}>
                                <Popup>
                                    Pickup Location<br />
                                    {order.address}
                                </Popup>
                            </Marker>
                        </MapContainer>
                    </div>

                    <div className="text-xs space-y-2 text-white font-semibold tracking-wide">
                        <p>ORDER STATUS: {order.status ? order.status.toUpperCase() : 'PENDING'}</p>
                        <p>PAYMENT DETAILS</p>
                        <p>PAYMENT METHOD :<br />{order.payment_details ? order.payment_details.toUpperCase() : 'COD'}</p>
                    </div>

                    <div className="mt-auto pt-6">
                        {!isDispatchClicked ? (
                            <button
                                onClick={handleDispatch}
                                className="w-full bg-[#3f3f46] hover:bg-[#52525b] text-white font-bold py-3.5 rounded-full border border-zinc-600 shadow-xl transition-all duration-300 uppercase tracking-wider hover:shadow-[0_0_15px_2px_#003153] hover:border-[#004e80]"
                            >
                                DISPATCH
                            </button>
                        ) : (
                            <div className="flex gap-4">
                                <button
                                    className="flex-1 bg-black text-white hover:bg-white hover:text-black font-bold py-3.5 rounded-2xl border-2 border-zinc-700 hover:border-white shadow-lg transition-all uppercase tracking-wider text-xs sm:text-sm"
                                    onClick={handleDelivered}
                                >
                                    ORDER DELIVERED
                                </button>
                                <button
                                    className="flex-1 bg-black text-white hover:bg-white hover:text-black font-bold py-3.5 rounded-2xl border-2 border-zinc-700 hover:border-white shadow-lg transition-all uppercase tracking-wider text-xs sm:text-sm"
                                    onClick={() => setIsDispatchClicked(false)}
                                >
                                    ORDER CANCELLED
                                </button>
                            </div>
                        )}
                    </div>
                </div>
            </div>
            <div className="fixed bottom-0 right-0 p-2 pointer-events-none">
                <Asterisk className="w-8 h-8 text-gray-500 opacity-50" />
            </div>
        </div>
    );
};

const DetailField = ({ label, value }) => (
    <div>
        <div className="flex items-end gap-2">
            <span className="text-sm text-white shrink-0 uppercase w-24">{label} :</span>
            <span className="text-sm text-white flex-1 border-b border-gray-400 pb-0.5 truncate">{value}</span>
        </div>
    </div>
);

export default OrderDetailsPage;
