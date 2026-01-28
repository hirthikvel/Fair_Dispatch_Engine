import React, { useState } from 'react';
import { Asterisk } from 'lucide-react';
import { supabase } from '../lib/supabaseClient';

const LoginPage = ({ onLogin }) => {
    const [empId, setEmpId] = useState('');
    const [password, setPassword] = useState('');
    const [error, setError] = useState('');
    const [loading, setLoading] = useState(false);

    const handleLogin = async (e) => {
        e.preventDefault();
        setError('');
        setLoading(true);

        try {
            // Check against app_employees table
            const { data, error } = await supabase
                .from('app_employees')
                .select('*')
                .eq('employee_id', empId)
                .single();

            if (error || !data) {
                setError('Invalid Employee ID');
            } else if (data.password !== password) {
                setError('Invalid Password');
            } else {
                // Success
                onLogin(data);
            }
        } catch (err) {
            console.error(err);
            setError('Login failed. Please check connection.');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="bg-black min-h-screen text-white flex flex-col font-sans relative overflow-hidden">
            {/* Top Logo */}
            <div className="absolute top-10 left-10">
                {/* Replaced standard icon with logo image if available, or keep Asterisk if not */}
                {/* Assuming user put logo.png in public folder as requested, else verify. For now use text/icon backup */}
                <div className="flex gap-2 items-center">
                    <Asterisk className="w-12 h-12 text-white" />
                </div>
            </div>

            {/* Login Card */}
            <div className="flex-1 flex items-center justify-center p-6">
                <div className="bg-[#1c1c1e] w-full max-w-md p-8 rounded-3xl border border-zinc-800 shadow-2xl relative">

                    {/* Inner Content */}
                    <form onSubmit={handleLogin} className="space-y-6">
                        {/* Inputs */}
                        <div className="space-y-4">
                            <div>
                                <input
                                    type="text"
                                    placeholder="Employee ID"
                                    className="w-full bg-[#2c2c2e] text-white border border-zinc-700/50 rounded-xl px-4 py-4 focus:outline-none focus:border-white transition-colors"
                                    value={empId}
                                    onChange={(e) => setEmpId(e.target.value)}
                                />
                            </div>
                            <div>
                                <input
                                    type="password"
                                    placeholder="Password"
                                    className="w-full bg-[#2c2c2e] text-white border border-zinc-700/50 rounded-xl px-4 py-4 focus:outline-none focus:border-white transition-colors"
                                    value={password}
                                    onChange={(e) => setPassword(e.target.value)}
                                />
                            </div>
                        </div>

                        {/* Error Message */}
                        {error && (
                            <div className="text-red-400 text-sm text-center">{error}</div>
                        )}

                        {/* Forgot Pass link (Visual only) */}
                        <div className="text-right">
                            <a href="#" className="text-gray-400 text-sm hover:text-white transition-colors">Forgot Password?</a>
                        </div>

                        {/* Button */}
                        <button
                            type="submit"
                            disabled={loading}
                            className="w-full bg-[#3f3f46] hover:bg-[#52525b] text-white font-medium text-lg py-4 rounded-xl border border-zinc-600 shadow-lg transition-all active:scale-[0.98] disabled:opacity-50"
                        >
                            {loading ? 'Signing In...' : 'Sign In'}
                        </button>
                    </form>
                </div>
            </div>

            {/* Bottom Decoration */}
            <div className="absolute bottom-5 right-5">
                <Asterisk className="w-8 h-8 text-zinc-800" />
            </div>
        </div>
    );
};

export default LoginPage;
