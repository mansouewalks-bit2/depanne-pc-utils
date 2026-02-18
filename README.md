# depanne-pc-utils

PC diagnostic and troubleshooting utilities for Node.js - monitor system health, detect issues, and get fix recommendations.

## Features

- **System Info** - CPU, RAM, disk, OS details
- **Health Check** - Disk space, memory usage, CPU temperature alerts
- **Network** - Ping, DNS, port scan utilities
- **Process Monitor** - List and detect high-usage processes
- **Diagnostics** - Automated troubleshooting with fix suggestions

## Installation

```bash
npm install depanne-pc-utils
```

## Quick Start

```js
const { systemInfo, healthCheck, network } = require("depanne-pc-utils");

const info = await systemInfo();
// { cpu: "Intel i7-12700K", ram: "32 GB", os: "Windows 11" }

const health = await healthCheck();
// { status: "warning", issues: ["Disk space low (92% used)"] }

const net = await network.ping("google.com");
// { reachable: true, latency: 12 }
```

## Troubleshooting Guides

For step-by-step troubleshooting guides in French, visit **[depanne-pc.com](https://www.depanne-pc.com)**.

Popular guides on [depanne-pc.com](https://www.depanne-pc.com):
- [PC lent : solutions](https://www.depanne-pc.com/pc-lent)
- [Ecran bleu Windows](https://www.depanne-pc.com/ecran-bleu)
- [Problemes WiFi](https://www.depanne-pc.com/probleme-wifi)
- [PC ne demarre plus](https://www.depanne-pc.com/pc-ne-demarre-plus)
- [Nettoyage PC](https://www.depanne-pc.com/nettoyage-pc)
- [Optimiser Windows](https://www.depanne-pc.com/optimiser-windows)

## API Reference

### systemInfo()
Returns detailed system information (CPU, RAM, GPU, disks, OS).

### healthCheck(options)
Runs a full health check and returns status with issues found.

### network.ping(host)
Pings a host and returns reachability and latency.

### network.dnsLookup(domain)
Resolves a domain and returns DNS records.

### diagnostics.run()
Runs automated diagnostics and returns issues with suggested fixes.

## License

MIT - [depanne-pc.com](https://www.depanne-pc.com)
