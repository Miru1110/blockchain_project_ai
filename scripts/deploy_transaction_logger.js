const hre = require("hardhat");

async function main() {
  const TransactionLogger = await hre.ethers.getContractFactory("TransactionLogger");
  const contract = await TransactionLogger.deploy();

  await contract.waitForDeployment();

  const address = await contract.getAddress();
  console.log("TransactionLogger deployed to:", address);
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});

