// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

/**
 * Decentralized File Storage Smart Contract
 * Deploy this contract using Truffle and update CONTRACT_ADDRESS in settings.py
 */
contract Decentralized {
    string private clientData;
    string private blockTransaction;

    constructor() {
        clientData = "";
        blockTransaction = "";
    }

    function addClientData(string memory data) public {
        clientData = data;
    }

    function getClientData() public view returns (string memory) {
        return clientData;
    }

    function addBlockTransaction(string memory data) public {
        blockTransaction = data;
    }

    function getBlockTransaction() public view returns (string memory) {
        return blockTransaction;
    }
}
