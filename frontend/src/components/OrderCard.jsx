import React from 'react';

const OrderCard = ({ order, onViewClick }) => {
    return (
        <div
            onClick={() => onViewClick(order)}
            className="bg-[#111111] border border-zinc-800 rounded-xl p-4 mb-3 active:scale-[0.98] transition-all duration-300 cursor-pointer hover:shadow-[0_0_15px_2px_#003153] hover:border-[#004e80]"
        >
            {/* Address Section */}
            <div className="mb-4">
                <label className="text-sm font-semibold text-white block mb-1">Address:</label>

                {/* Underlines for visual style matching the image */}
                <div className="relative">
                    <p className="text-sm text-gray-300 pb-1 border-b border-gray-600 mb-1 truncate">
                        {order.address}
                    </p>
                    <div className="w-full h-px bg-gray-600"></div>
                </div>
            </div>

            {/* WLP Section */}
            <div className="flex items-center">
                <span className="text-sm font-semibold text-white">WLP: </span>
                <span className="text-sm text-gray-300 ml-2">{order.wlp_points} POINTS</span>
            </div>
        </div>
    );
};

export default OrderCard;
