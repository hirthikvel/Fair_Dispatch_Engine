import React, { useState, useEffect } from 'react';
import { ArrowLeft } from 'lucide-react';
import { supabase } from '../lib/supabaseClient';

const OrderDeliveredPage = ({ onBack, user }) => {
    const [stats, setStats] = useState({
        dailyCurrent: 0,
        dailyTarget: 0,
        monthlyCurrent: 0,
        monthlyTarget: 0
    });

    useEffect(() => {
        const fetchStats = async () => {
            if (supabase && user) {
                // Fetch Employee Stats
                const { data } = await supabase.from('app_employees').select('*').eq('id', user.id).single();
                if (data) {
                    setStats({
                        dailyCurrent: data.points_achieved_today,
                        dailyTarget: data.daily_goal_points || 0,
                        monthlyCurrent: data.points_achieved_month,
                        monthlyTarget: data.monthly_goal_points || 0
                    });
                }
            }
        };
        fetchStats();
    }, [user]);

    const dailyPercent = stats.dailyTarget > 0 ? Math.min((stats.dailyCurrent / stats.dailyTarget) * 100, 100) : 0;
    const monthlyPercent = Math.min((stats.monthlyCurrent / stats.monthlyTarget) * 100, 100);

    return (
        <div className="bg-black min-h-screen text-white flex flex-col font-sans p-6">

            {/* 1. Header */}
            <div className="flex items-center gap-4 mb-8">
                <button
                    onClick={onBack}
                    className="p-1 hover:bg-zinc-800 rounded-full transition-colors"
                >
                    <ArrowLeft className="w-6 h-6 text-white" />
                </button>
                <h1 className="text-3xl font-semibold -mt-1">Order Delivered</h1>
            </div>

            {/* 2. Feedback Button */}
            <button className="w-full glossy-input hover:bg-white/10 text-gray-200 font-medium py-3.5 rounded-full transition-all mb-8 shadow-lg active:scale-[0.98]">
                Feedback
            </button>

            {/* 3. WLP Stats Card */}
            <div className="glossy rounded-2xl p-6 shadow-2xl">
                <h2 className="text-lg font-medium text-white mb-6 uppercase tracking-wide">WLP POINTS ACHIEVED</h2>

                {/* Progress Bars */}
                <div className="space-y-6">
                    <ProgressBar
                        label={`DAILY GOAL (${Math.round(dailyPercent)}%)`}
                        percentage={dailyPercent}
                        details={`${stats.dailyCurrent} / ${stats.dailyTarget}`}
                    />
                </div>
            </div>

        </div>
    );
};

const ProgressBar = ({ label, percentage, details }) => (
    <div>
        <div className="flex justify-between items-end mb-2">
            <div className="text-sm text-gray-300 uppercase tracking-tight">{label}</div>
            <div className="text-xs text-gray-500 font-mono">{details}</div>
        </div>
        <div className="h-3 w-full bg-[#3f3f46] rounded-full overflow-hidden">
            <div
                className="h-full bg-white rounded-full transition-all duration-1000 ease-out"
                style={{ width: `${percentage}%` }}
            ></div>
        </div>
    </div>
);

export default OrderDeliveredPage;
