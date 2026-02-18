
import os

d = 'C:/Users/walid/Projects/depanne-pc-utils'

indexjs = '''/**
 * depanne-pc-utils - PC diagnostic and troubleshooting utilities for Node.js
 * Zero external dependencies. Uses only Node.js built-in modules.
 *
 * @see https://www.depanne-pc.com - PC Troubleshooting Guides
 * @license MIT
 */

'use strict';

var os = require('os');
var childProcess = require('child_process');
var net = require('net');
var dns = require('dns');

function formatUptime(sec) {
  var days = Math.floor(sec / 86400);
  var hours = Math.floor((sec % 86400) / 3600);
  var minutes = Math.floor((sec % 3600) / 60);
  var seconds = Math.floor(sec % 60);
  var parts = [];
  if (days > 0) parts.push(days + 'd');
  if (hours > 0) parts.push(hours + 'h');
  if (minutes > 0) parts.push(minutes + 'm');
  parts.push(seconds + 's');
  return parts.join(' ');
}

function getSystemInfo() {
  var cpus = os.cpus();
  var totalMem = os.totalmem();
  var freeMem = os.freemem();
  return {
    os: {
      type: os.type(), platform: os.platform(), release: os.release(),
      version: typeof os.version === 'function' ? os.version() : 'N/A',
      arch: os.arch(), hostname: os.hostname()
    },
    uptime: { seconds: os.uptime(), formatted: formatUptime(os.uptime()) },
    cpu: {
      model: cpus.length > 0 ? cpus[0].model.trim() : 'Unknown',
      cores: cpus.length, speed: cpus.length > 0 ? cpus[0].speed : 0
    },
    memory: {
      totalBytes: totalMem, freeBytes: freeMem, usedBytes: totalMem - freeMem,
      totalGB: +(totalMem / 1073741824).toFixed(2),
      freeGB: +(freeMem / 1073741824).toFixed(2),
      usedGB: +((totalMem - freeMem) / 1073741824).toFixed(2),
      usagePercent: +(((totalMem - freeMem) / totalMem) * 100).toFixed(1)
    },
    nodeVersion: process.version
  };
}

function getCpuUsage(interval) {
  if (interval === undefined) interval = 100;
  return new Promise(function(resolve) {
    var startCpus = os.cpus();
    setTimeout(function() {
      var endCpus = os.cpus();
      var cores = [];
      var totalIdle = 0;
      var totalTick = 0;
      for (var i = 0; i < startCpus.length; i++) {
        var st = startCpus[i].times;
        var en = endCpus[i].times;
        var idleDiff = en.idle - st.idle;
        var totalDiff = (en.user - st.user) + (en.nice - st.nice) + (en.sys - st.sys) + idleDiff + (en.irq - st.irq);
        var usage = totalDiff === 0 ? 0 : +((1 - idleDiff / totalDiff) * 100).toFixed(1);
        cores.push({ core: i, usage: usage });
        totalIdle += idleDiff;
        totalTick += totalDiff;
      }
      var average = totalTick === 0 ? 0 : +((1 - totalIdle / totalTick) * 100).toFixed(1);
      resolve({ cores: cores, average: average, coreCount: cores.length });
    }, interval);
  });
}

function getMemoryInfo() {
  var total = os.totalmem();
  var free = os.freemem();
  var used = total - free;
  return {
    totalBytes: total, freeBytes: free, usedBytes: used,
    totalGB: +(total / 1073741824).toFixed(2),
    freeGB: +(free / 1073741824).toFixed(2),
    usedGB: +(used / 1073741824).toFixed(2),
    usagePercent: +((used / total) * 100).toFixed(1)
  };
}
'''

print('Writing index.js...')
with open(os.path.join(d, 'index.js'), 'w', newline='
') as f:
    f.write(indexjs)

print('Done - partial')
