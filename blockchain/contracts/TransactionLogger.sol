// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract TransactionLogger {

    event TransactionLogged(
        address indexed sender,
        address indexed receiver,
        uint256 amount,
        uint256 timestamp
    );

    function logTransaction(address receiver, uint256 amount) external {
        emit TransactionLogged(
            msg.sender,
            receiver,
            amount,
            block.timestamp
        );
    }
}

