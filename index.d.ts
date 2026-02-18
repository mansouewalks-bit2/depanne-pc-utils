export interface SystemInfo {
  platform: string;
  arch: string;
  hostname: string;
  type: string;
  release: string;
  totalmem: number;
  freemem: number;
  cpus: number;
  uptime: number;
}

export interface CpuInfo {
  count: number;
  model: string;
  speed: number;
  cores: number;
  totalSpeed: number;
}

export interface MemoryInfo {
  total: number;
  free: number;
  used: number;
  usagePercent: string;
  unit: string;
}

export interface DiskInfo {
  raw: string;
  platform: string;
  info: string;
  error?: string;
}

export interface NetworkInterface {
  family: string;
  address: string;
  netmask: string;
  mac: string;
}

export interface NetworkInterfaces {
  [key: string]: NetworkInterface[];
}

export interface UptimeInfo {
  days: number;
  hours: number;
  minutes: number;
  seconds: number;
  totalSeconds: number;
}

export interface ProcessInfo {
  platform: string;
  processCount: number;
  processes: string;
  error?: string;
}

export interface BrowserInfo {
  name: string;
  version: string;
}

export function getSystemInfo(): SystemInfo;
export function getCpuInfo(): CpuInfo;
export function getMemoryInfo(): MemoryInfo;
export function getDiskInfo(): DiskInfo;
export function getNetworkInterfaces(): NetworkInterfaces;
export function checkPort(port: number, host?: string): Promise<boolean>;
export function checkInternet(): Promise<boolean>;
export function getUptime(): UptimeInfo;
export function getProcessInfo(): ProcessInfo;
export function parseBrowserInfo(userAgent: string): BrowserInfo;
