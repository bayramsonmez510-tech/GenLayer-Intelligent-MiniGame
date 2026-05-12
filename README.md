# GenLayer Intelligent Contract: News Sentiment & Verifiability

This repository provides a technical implementation of an Intelligent Contract for the GenLayer Testnet. It demonstrates how to integrate decentralized AI with blockchain state management.

### Technical Implementation Details:
* Contract Inheritance: Inherits from gl.Contract to ensure full compatibility with the GenLayer protocol.
* AI Logic: Uses the gl.llm.ask method to perform on-chain sentiment analysis on provided news text.
* State Management: Implements gl.StorageDict to store analysis results permanently on the blockchain.
* Access Control: Uses @gl.public decorators for secure and valid method exposure.

### How to Test:
1. Copy the contract.py code.
2. Deploy it using the GenLayer Studio.
3. Call the verify_and_analyze method with any news string.
