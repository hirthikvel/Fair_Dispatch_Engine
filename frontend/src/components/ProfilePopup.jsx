import React from 'react';

const ProfilePopup = ({ onClose, onSignOut, user }) => {
    return (
        <div className="fixed inset-0 z-50 flex items-center justify-center">
            {/* Backdrop with blur & dimming */}
            <div
                className="absolute inset-0 bg-black/60 backdrop-blur-sm transition-opacity"
                onClick={onClose}
            ></div>

            {/* Popup Card */}
            <div className="relative bg-[#252529] border border-gray-700 rounded-3xl p-8 w-[320px] text-center shadow-2xl animate-in fade-in zoom-in-95 duration-200">

                {/* Avatar */}
                <div className="w-20 h-20 bg-white rounded-full flex items-center justify-center mx-auto mb-6 shadow-md">
                    <span className="text-5xl font-normal text-gray-800 pb-2">{user?.name ? user.name.charAt(0).toUpperCase() : 'D'}</span>
                </div>

                <h2 className="text-white text-lg font-medium mb-1">Profile info</h2>
                <div className="text-gray-300 text-sm mb-8 space-y-0.5">
                    <p>Name: {user?.name || 'Driver'}</p>
                    <p>Employee id: {user?.employee_id || 'N/A'}</p>
                </div>

                <button
                    onClick={onSignOut}
                    className="w-32 bg-[#4a4a50] hover:bg-[#58585e] text-gray-200 font-medium py-2.5 rounded-full transition-colors text-sm"
                >
                    sign out
                </button>
            </div>
        </div>
    );
};

export default ProfilePopup;
