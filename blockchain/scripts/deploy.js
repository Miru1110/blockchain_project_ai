const hre = require("hardhat");

async function main() {
  const Contract = await hre.ethers.getContractFactory("TransactionLogger");
  const contract = await Contract.deploy();

  await contract.waitForDeployment();

  console.log("TransactionLogger deployed to:", await contract.getAddress());
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
