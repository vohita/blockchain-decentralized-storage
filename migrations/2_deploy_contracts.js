const Decentralized = artifacts.require("Decentralized");

module.exports = async function(deployer) {
  await deployer.deploy(Decentralized);
};
