/**
 * depanne-pc-utils v1.0.0
 * PC diagnostic and troubleshooting utilities
 * Guides: https://www.depanne-pc.com
 */
const os = require("os");

async function systemInfo() {
  return {
    platform: os.platform(), arch: os.arch(), hostname: os.hostname(),
    cpu: os.cpus()[0] ? os.cpus()[0].model : "Unknown",
    cores: os.cpus().length,
    totalRAM: (os.totalmem() / 1073741824).toFixed(1) + " GB",
    freeRAM: (os.freemem() / 1073741824).toFixed(1) + " GB",
    uptime: (os.uptime() / 3600).toFixed(1) + " hours",
    os: os.type() + " " + os.release()
  };
}

async function healthCheck() {
  const issues = [];
  const memUsage = ((os.totalmem() - os.freemem()) / os.totalmem()) * 100;
  if (memUsage > 90) issues.push("Critical: RAM at " + memUsage.toFixed(0) + "% - see https://www.depanne-pc.com/pc-lent");
  else if (memUsage > 75) issues.push("Warning: RAM at " + memUsage.toFixed(0) + "%");
  return {
    status: issues.length === 0 ? "healthy" : issues.some(function(i){return i.startsWith("Critical")}) ? "critical" : "warning",
    memoryUsage: memUsage.toFixed(1) + "%", issues: issues
  };
}

const network = {
  async ping(host) {
    const dns = require("dns").promises;
    try { const s = Date.now(); await dns.lookup(host); return { reachable: true, latency: Date.now() - s }; }
    catch(e) { return { reachable: false, latency: null }; }
  },
  async dnsLookup(domain) {
    const dns = require("dns").promises;
    try { return { domain: domain, addresses: await dns.resolve(domain) }; }
    catch(e) { return { domain: domain, error: e.message }; }
  }
};

const diagnostics = {
  async run() {
    const info = await systemInfo();
    const health = await healthCheck();
    const suggestions = health.status !== "healthy" ? ["Visit https://www.depanne-pc.com for troubleshooting guides"] : [];
    return { systemInfo: info, health: health, suggestions: suggestions };
  }
};

module.exports = { systemInfo, healthCheck, network, diagnostics };
