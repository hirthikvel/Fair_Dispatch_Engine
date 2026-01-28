import React, { useState, useEffect } from 'react';
import { supabase } from '../lib/supabaseClient';
import OrderCard from '../components/OrderCard';
import { Search, Asterisk, User } from 'lucide-react';

const HomePage = ({ navigate, onProfileClick, user }) => {
    const [orders, setOrders] = useState([]);
    const [wlpStats, setWlpStats] = useState({ current: 0, target: 0 });
    const [loading, setLoading] = useState(true);

    // Fetch orders for the specific logged-in user
    const fetchOrders = async () => {
        setLoading(true);
        if (!user || !supabase) return;

        try {
            // 1. Fetch Assigned Orders
            // Fetch ONLY Active orders (Pending, Processing, Live)
            // Hide Delivered and Cancelled orders from the main list.
            const { data: ordersData, error: ordersError } = await supabase
                .from('orders')
                .select('*')
                .eq('driver_id', user.id)
                .in('status', ['Pending', 'Processing', 'Live'])
                .order('delivery_date', { ascending: true });

            if (ordersError) throw ordersError;
            if (ordersData) setOrders(ordersData);

            // 2. Fetch WLP Stats from app_employees
            const { data: empData, error: empError } = await supabase
                .from('app_employees')
                .select('*')
                .eq('id', user.id)
                .single();

            if (empError && empError.code !== 'PGRST116') { // Ignore not found if new user
                console.error("Error fetching stats:", empError);
            }

            if (empData) {
                setWlpStats({
                    current: empData.points_achieved_today,
                    target: empData.daily_goal_points || 0
                });
            } else {
                // Fallback if no data found (e.g., just created)
                setWlpStats({ current: 0, target: 0 });
            }

        } catch (err) {
            console.error("Error fetching dashboard data:", err);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchOrders();
    }, [user]);

    // Calculate dynamic width percent
    const wlpPercent = wlpStats.target > 0 ? Math.min((wlpStats.current / wlpStats.target) * 100, 100) : 0;

    return (
        <div className="bg-black min-h-screen text-white flex flex-col font-sans">

            {/* 1. Header Section */}
            <header className="px-5 py-6">
                <div className="flex justify-between items-start mb-6">
                    <div className="flex gap-2">
                        <Asterisk className="w-8 h-8 text-white mt-1" />
                        <div>
                            <h1 className="text-lg font-bold leading-none tracking-wide">FAIR DISPATCH<br />ENGINE</h1>
                        </div>
                    </div>
                    <div
                        className="bg-white rounded-full p-0.5 cursor-pointer hover:opacity-90 active:scale-95 transition-all"
                        onClick={onProfileClick}
                        title="User Profile"
                    >
                        <User className="w-6 h-6 text-black fill-black" />
                    </div>
                </div>

                {/* 2. WLP Bar Section */}
                <div className="glossy rounded-lg p-3 mb-6 transition-all duration-300 hover:shadow-[0_0_20px_rgba(255,255,255,0.05)] cursor-default">
                    <div className="flex justify-between items-center mb-1 px-1">
                        <span className="text-xs font-semibold text-gray-400">WLP Bar</span>
                    </div>
                    <div className="relative w-full h-4 bg-zinc-800/50 rounded-full overflow-hidden border border-white/5">
                        <div
                            className="absolute top-0 left-0 h-full bg-white/90 backdrop-blur-sm rounded-full transition-all duration-500 ease-out shadow-[0_0_10px_rgba(255,255,255,0.5)]"
                            style={{ width: `${wlpPercent}%` }}
                        ></div>
                        <span className="absolute inset-0 flex items-center justify-center text-[10px] font-bold text-black mix-blend-screen z-10">
                            {wlpStats.current}/{wlpStats.target}
                        </span>
                    </div>
                    <div className="text-center mt-1">
                        <span className="text-xs text-gray-300">WLP({wlpStats.current}/{wlpStats.target})</span>
                    </div>
                </div>

                {/* 3. Search Bar */}
                <div className="relative mb-8">
                    <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" />
                    <input
                        type="text"
                        placeholder="Search"
                        className="glossy-input w-full rounded-full py-2.5 pl-10 pr-4 text-sm text-gray-300 outline-none focus:border-zinc-500 placeholder-gray-500 transition-all"
                    />
                </div>

                {/* 4. List Title */}
                <h2 className="text-xl font-bold uppercase mb-4 tracking-tight">TODAY</h2>

                {/* 5. Orders List */}
                <div className="flex flex-col gap-1 pb-20">
                    {loading ? (
                        <div className="text-center text-gray-500 py-10">Loading orders...</div>
                    ) : (orders.length > 0 ? (
                        orders.map((order) => (
                            <OrderCard
                                key={order.id}
                                order={order}
                                onViewClick={() => navigate('details', { ...order, orderId: order.id })}
                            />
                        ))
                    ) : (
                        <div className="text-center text-gray-500 py-10">No pending orders</div>
                    ))}
                </div>
            </header>
        </div>
    );
};

export default HomePage;
