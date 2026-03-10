import { Link, useLocation, useNavigate } from "react-router-dom";
import { useAuth } from "@/contexts/AuthContext";
import {
  LayoutDashboard, Users, BedDouble, ClipboardCheck, UserPlus,
  LogOut, Shield, QrCode, Menu, X, Home
} from "lucide-react";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";
import { useState } from "react";

const adminLinks = [
  { to: "/admin", label: "Dashboard", icon: LayoutDashboard },
  { to: "/admin/students", label: "Students", icon: Users },
  { to: "/admin/add-student", label: "Add Student", icon: UserPlus },
  { to: "/admin/rooms", label: "Rooms", icon: BedDouble },
  { to: "/admin/attendance", label: "Attendance", icon: ClipboardCheck },
];

const studentLinks = [
  { to: "/student", label: "Dashboard", icon: LayoutDashboard },
  { to: "/student/attendance", label: "Attendance", icon: ClipboardCheck },
];

export function AppLayout({ children }: { children: React.ReactNode }) {
  const { role, userName, logout } = useAuth();
  const location = useLocation();
  const navigate = useNavigate();
  const [mobileOpen, setMobileOpen] = useState(false);

  const links = role === "admin" ? adminLinks : studentLinks;

  const handleLogout = () => {
    logout();
    navigate("/");
  };

  return (
    <div className="min-h-screen flex">
      {/* Desktop Sidebar */}
      <aside className="hidden md:flex flex-col w-64 bg-card border-r border-border">
        <div className="p-5 border-b border-border">
          <Link to="/" className="flex items-center gap-2">
            <Shield className="h-7 w-7 text-primary" />
            <div>
              <span className="font-bold text-sm">HostelGuard</span>
              <span className="text-primary font-bold text-sm ml-1">AI</span>
            </div>
          </Link>
        </div>

        <nav className="flex-1 p-3 space-y-1">
          {links.map((link) => {
            const active = location.pathname === link.to;
            return (
              <Link
                key={link.to}
                to={link.to}
                className={cn(
                  "flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm transition-colors",
                  active
                    ? "bg-primary/10 text-primary font-medium"
                    : "text-muted-foreground hover:bg-muted hover:text-foreground"
                )}
              >
                <link.icon className="h-4 w-4" />
                {link.label}
              </Link>
            );
          })}
        </nav>

        <div className="p-4 border-t border-border">
          <div className="flex items-center gap-3 mb-3">
            <div className="h-8 w-8 rounded-full bg-primary/20 flex items-center justify-center text-primary text-sm font-bold">
              {userName?.[0]}
            </div>
            <div className="text-sm">
              <p className="font-medium">{userName}</p>
              <p className="text-xs text-muted-foreground capitalize">{role}</p>
            </div>
          </div>
          <Button variant="ghost" size="sm" className="w-full justify-start text-muted-foreground" onClick={handleLogout}>
            <LogOut className="h-4 w-4 mr-2" />
            Logout
          </Button>
        </div>
      </aside>

      {/* Mobile Header */}
      <div className="flex-1 flex flex-col">
        <header className="md:hidden flex items-center justify-between p-4 border-b border-border bg-card">
          <Link to="/" className="flex items-center gap-2">
            <Shield className="h-6 w-6 text-primary" />
            <span className="font-bold text-sm">HostelGuard AI</span>
          </Link>
          <Button variant="ghost" size="icon" onClick={() => setMobileOpen(!mobileOpen)}>
            {mobileOpen ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
          </Button>
        </header>

        {/* Mobile Nav */}
        {mobileOpen && (
          <div className="md:hidden bg-card border-b border-border p-3 space-y-1 animate-fade-in">
            {links.map((link) => {
              const active = location.pathname === link.to;
              return (
                <Link
                  key={link.to}
                  to={link.to}
                  onClick={() => setMobileOpen(false)}
                  className={cn(
                    "flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm transition-colors",
                    active ? "bg-primary/10 text-primary font-medium" : "text-muted-foreground hover:bg-muted"
                  )}
                >
                  <link.icon className="h-4 w-4" />
                  {link.label}
                </Link>
              );
            })}
            <button
              onClick={handleLogout}
              className="flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm text-muted-foreground hover:bg-muted w-full"
            >
              <LogOut className="h-4 w-4" />
              Logout
            </button>
          </div>
        )}

        <main className="flex-1 p-4 md:p-6 overflow-auto">{children}</main>
      </div>
    </div>
  );
}

Statcard.stx
import { cn } from "@/lib/utils";
import { LucideIcon } from "lucide-react";

interface StatCardProps {
  title: string;
  value: string | number;
  icon: LucideIcon;
  trend?: string;
  variant?: "default" | "primary" | "success" | "warning" | "destructive";
  className?: string;
}

const variantStyles = {
  default: "border-border",
  primary: "border-primary/30 shadow-glow",
  success: "border-success/30",
  warning: "border-warning/30",
  destructive: "border-destructive/30",
};

const iconStyles = {
  default: "bg-muted text-muted-foreground",
  primary: "bg-primary/10 text-primary",
  success: "bg-success/10 text-success",
  warning: "bg-warning/10 text-warning",
  destructive: "bg-destructive/10 text-destructive",
};

export function StatCard({ title, value, icon: Icon, trend, variant = "default", className }: StatCardProps) {
  return (
    <div className={cn("glass rounded-lg p-5 animate-fade-in", variantStyles[variant], className)}>
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm text-muted-foreground">{title}</p>
          <p className="text-3xl font-bold mt-1">{value}</p>
          {trend && <p className="text-xs text-muted-foreground mt-1">{trend}</p>}
        </div>
        <div className={cn("p-3 rounded-lg", iconStyles[variant])}>
          <Icon className="h-6 w-6" />
        </div>
      </div>
    </div>
  );
}

Authcontext.tsx
import { cn } from "@/lib/utils";
import { LucideIcon } from "lucide-react";

interface StatCardProps {
  title: string;
  value: string | number;
  icon: LucideIcon;
  trend?: string;
  variant?: "default" | "primary" | "success" | "warning" | "destructive";
  className?: string;
}

const variantStyles = {
  default: "border-border",
  primary: "border-primary/30 shadow-glow",
  success: "border-success/30",
  warning: "border-warning/30",
  destructive: "border-destructive/30",
};

const iconStyles = {
  default: "bg-muted text-muted-foreground",
  primary: "bg-primary/10 text-primary",
  success: "bg-success/10 text-success",
  warning: "bg-warning/10 text-warning",
  destructive: "bg-destructive/10 text-destructive",
};

export function StatCard({ title, value, icon: Icon, trend, variant = "default", className }: StatCardProps) {
  return (
    <div className={cn("glass rounded-lg p-5 animate-fade-in", variantStyles[variant], className)}>
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm text-muted-foreground">{title}</p>
          <p className="text-3xl font-bold mt-1">{value}</p>
          {trend && <p className="text-xs text-muted-foreground mt-1">{trend}</p>}
        </div>
        <div className={cn("p-3 rounded-lg", iconStyles[variant])}>
          <Icon className="h-6 w-6" />
        </div>
      </div>
    </div>
  );
}
Mock-data.ts
export interface Student {
  id: string;
  name: string;
  email: string;
  phone: string;
  roomNumber: string;
  feeStatus: "paid" | "pending" | "overdue";
  qrCode: string;
  avatar?: string;
  course: string;
  joinDate: string;
}

export interface Room {
  number: string;
  floor: number;
  capacity: number;
  occupied: number;
  students: string[];
}

export interface AttendanceLog {
  id: string;
  studentId: string;
  studentName: string;
  roomNumber: string;
  timestamp: string;
  type: "entry" | "exit";
}

export const ROOMS: Room[] = [
  { number: "101", floor: 1, capacity: 2, occupied: 2, students: ["s1", "s2"] },
  { number: "102", floor: 1, capacity: 2, occupied: 1, students: ["s3"] },
  { number: "201", floor: 2, capacity: 2, occupied: 2, students: ["s4", "s5"] },
  { number: "202", floor: 2, capacity: 2, occupied: 0, students: [] },
  { number: "203", floor: 2, capacity: 2, occupied: 1, students: ["s6"] },
  { number: "301", floor: 3, capacity: 2, occupied: 2, students: ["s7", "s8"] },
  { number: "302", floor: 3, capacity: 2, occupied: 0, students: [] },
  { number: "303", floor: 3, capacity: 2, occupied: 1, students: ["s9"] },
];

export const STUDENTS: Student[] = [
  { id: "s1", name: "Arjun Patel", email: "arjun@hostel.edu", phone: "+91 98765 43210", roomNumber: "101", feeStatus: "paid", qrCode: "QR-S1-2024", course: "B.Tech CSE", joinDate: "2024-07-15" },
  { id: "s2", name: "Priya Sharma", email: "priya@hostel.edu", phone: "+91 98765 43211", roomNumber: "101", feeStatus: "paid", qrCode: "QR-S2-2024", course: "B.Tech ECE", joinDate: "2024-07-15" },
  { id: "s3", name: "Rahul Kumar", email: "rahul@hostel.edu", phone: "+91 98765 43212", roomNumber: "102", feeStatus: "pending", qrCode: "QR-S3-2024", course: "B.Tech ME", joinDate: "2024-08-01" },
  { id: "s4", name: "Sneha Reddy", email: "sneha@hostel.edu", phone: "+91 98765 43213", roomNumber: "201", feeStatus: "paid", qrCode: "QR-S4-2024", course: "B.Tech IT", joinDate: "2024-07-20" },
  { id: "s5", name: "Vikram Singh", email: "vikram@hostel.edu", phone: "+91 98765 43214", roomNumber: "201", feeStatus: "overdue", qrCode: "QR-S5-2024", course: "B.Tech CSE", joinDate: "2024-07-15" },
  { id: "s6", name: "Ananya Gupta", email: "ananya@hostel.edu", phone: "+91 98765 43215", roomNumber: "203", feeStatus: "paid", qrCode: "QR-S6-2024", course: "B.Tech EE", joinDate: "2024-08-10" },
  { id: "s7", name: "Karthik Nair", email: "karthik@hostel.edu", phone: "+91 98765 43216", roomNumber: "301", feeStatus: "pending", qrCode: "QR-S7-2024", course: "B.Tech CE", joinDate: "2024-07-25" },
  { id: "s8", name: "Divya Menon", email: "divya@hostel.edu", phone: "+91 98765 43217", roomNumber: "301", feeStatus: "paid", qrCode: "QR-S8-2024", course: "B.Tech CSE", joinDate: "2024-07-15" },
  { id: "s9", name: "Amit Joshi", email: "amit@hostel.edu", phone: "+91 98765 43218", roomNumber: "303", feeStatus: "paid", qrCode: "QR-S9-2024", course: "B.Tech ME", joinDate: "2024-08-05" },
];

export const ATTENDANCE_LOGS: AttendanceLog[] = [
  { id: "a1", studentId: "s1", studentName: "Arjun Patel", roomNumber: "101", timestamp: "2026-03-08T08:15:00", type: "entry" },
  { id: "a2", studentId: "s2", studentName: "Priya Sharma", roomNumber: "101", timestamp: "2026-03-08T08:22:00", type: "entry" },
  { id: "a3", studentId: "s3", studentName: "Rahul Kumar", roomNumber: "102", timestamp: "2026-03-08T09:00:00", type: "entry" },
  { id: "a4", studentId: "s1", studentName: "Arjun Patel", roomNumber: "101", timestamp: "2026-03-08T10:30:00", type: "exit" },
  { id: "a5", studentId: "s4", studentName: "Sneha Reddy", roomNumber: "201", timestamp: "2026-03-08T07:45:00", type: "entry" },
  { id: "a6", studentId: "s5", studentName: "Vikram Singh", roomNumber: "201", timestamp: "2026-03-08T08:50:00", type: "entry" },
  { id: "a7", studentId: "s6", studentName: "Ananya Gupta", roomNumber: "203", timestamp: "2026-03-08T09:15:00", type: "entry" },
  { id: "a8", studentId: "s7", studentName: "Karthik Nair", roomNumber: "301", timestamp: "2026-03-08T07:30:00", type: "entry" },
  { id: "a9", studentId: "s8", studentName: "Divya Menon", roomNumber: "301", timestamp: "2026-03-08T08:00:00", type: "entry" },
  { id: "a10", studentId: "s9", studentName: "Amit Joshi", roomNumber: "303", timestamp: "2026-03-08T09:45:00", type: "entry" },
  { id: "a11", studentId: "s3", studentName: "Rahul Kumar", roomNumber: "102", timestamp: "2026-03-07T08:30:00", type: "entry" },
  { id: "a12", studentId: "s5", studentName: "Vikram Singh", roomNumber: "201", timestamp: "2026-03-07T07:50:00", type: "entry" },
];

export const ADMIN_CREDENTIALS = { email: "admin@hostelguard.ai", password: "admin123" };

Admindashboard.tsx
import { useState } from "react";
import { Users, BedDouble, ClipboardCheck, DoorOpen, AlertTriangle } from "lucide-react";
import { AppLayout } from "@/components/AppLayout";
import { StatCard } from "@/components/StatCard";
import { QRScanner } from "@/components/QRScanner";
import { STUDENTS, ROOMS, ATTENDANCE_LOGS, type AttendanceLog } from "@/lib/mock-data";

export default function AdminDashboard() {
  const [logs, setLogs] = useState<AttendanceLog[]>(ATTENDANCE_LOGS);

  const totalStudents = STUDENTS.length;
  const occupiedRooms = ROOMS.filter((r) => r.occupied > 0).length;
  const availableRooms = ROOMS.length - occupiedRooms;
  const pendingFees = STUDENTS.filter((s) => s.feeStatus !== "paid").length;

  const handleScan = (log: AttendanceLog) => {
    setLogs((prev) => [log, ...prev]);
  };

  const recentLogs = logs.slice(0, 8);

  return (
    <AppLayout>
      <div className="space-y-6">
        <div>
          <h1 className="text-2xl font-bold">Admin Dashboard</h1>
          <p className="text-muted-foreground text-sm">Overview of hostel operations</p>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <StatCard title="Total Students" value={totalStudents} icon={Users} variant="primary" />
          <StatCard title="Occupied Rooms" value={occupiedRooms} icon={BedDouble} variant="success" />
          <StatCard title="Available Rooms" value={availableRooms} icon={DoorOpen} variant="default" />
          <StatCard title="Pending Fees" value={pendingFees} icon={AlertTriangle} variant="warning" />
        </div>

        <QRScanner onScan={handleScan} />

        {/* Recent Entry Logs */}
        <div className="glass rounded-lg overflow-hidden">
          <div className="p-4 border-b border-border flex items-center gap-2">
            <ClipboardCheck className="h-5 w-5 text-primary" />
            <h3 className="font-semibold">Recent Entry Logs</h3>
          </div>
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b border-border text-muted-foreground">
                  <th className="text-left p-3 font-medium">Student</th>
                  <th className="text-left p-3 font-medium">Room</th>
                  <th className="text-left p-3 font-medium">Time</th>
                  <th className="text-left p-3 font-medium">Type</th>
                </tr>
              </thead>
              <tbody>
                {recentLogs.map((log) => (
                  <tr key={log.id} className="border-b border-border/50 hover:bg-muted/30">
                    <td className="p-3">{log.studentName}</td>
                    <td className="p-3 font-mono text-xs">{log.roomNumber}</td>
                    <td className="p-3 text-muted-foreground">
                      {new Date(log.timestamp).toLocaleString()}
                    </td>
                    <td className="p-3">
                      <span className={`inline-flex px-2 py-0.5 rounded text-xs font-medium ${
                        log.type === "entry" ? "bg-success/10 text-success" : "bg-warning/10 text-warning"
                      }`}>
                        {log.type}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </AppLayout>
  );
}

Adminlogin.tsx
import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import { useAuth } from "@/contexts/AuthContext";
import { Shield, ArrowLeft } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

export default function AdminLogin() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const { loginAsAdmin } = useAuth();
  const navigate = useNavigate();

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (loginAsAdmin(email, password)) {
      navigate("/admin");
    } else {
      setError("Invalid credentials. Try admin@hostelguard.ai / admin123");
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center p-4">
      <div className="w-full max-w-sm space-y-6">
        <Link to="/" className="inline-flex items-center gap-1 text-sm text-muted-foreground hover:text-foreground">
          <ArrowLeft className="h-4 w-4" /> Back
        </Link>

        <div className="text-center">
          <div className="inline-flex items-center justify-center p-3 rounded-xl bg-primary/10 mb-4">
            <Shield className="h-8 w-8 text-primary" />
          </div>
          <h1 className="text-2xl font-bold">Admin Login</h1>
          <p className="text-sm text-muted-foreground mt-1">HostelGuard AI Management</p>
        </div>

        <form onSubmit={handleSubmit} className="glass rounded-lg p-6 space-y-4">
          {error && <p className="text-sm text-destructive bg-destructive/10 p-2 rounded">{error}</p>}
          <div className="space-y-2">
            <Label>Email</Label>
            <Input type="email" value={email} onChange={(e) => setEmail(e.target.value)} placeholder="admin@hostelguard.ai" required className="bg-muted/50" />
          </div>
          <div className="space-y-2">
            <Label>Password</Label>
            <Input type="password" value={password} onChange={(e) => setPassword(e.target.value)} placeholder="••••••••" required className="bg-muted/50" />
          </div>
          <Button type="submit" className="w-full">Sign In</Button>
          <p className="text-xs text-center text-muted-foreground">Demo: admin@hostelguard.ai / admin123</p>
        </form>
      </div>
    </div>
  );
}
Homepage.tsx
import { Link } from "react-router-dom";
import { Shield, ArrowRight, Users, BedDouble, QrCode, BarChart3 } from "lucide-react";
import { Button } from "@/components/ui/button";

const features = [
  { icon: QrCode, title: "QR-Based Entry", desc: "Automated attendance via QR code scanning at the gate" },
  { icon: Users, title: "Student Management", desc: "Complete student records with room allocation & fee tracking" },
  { icon: BedDouble, title: "Room Management", desc: "Real-time room occupancy and assignment management" },
  { icon: BarChart3, title: "Smart Reports", desc: "Attendance analytics and occupancy reports at a glance" },
];

export default function HomePage() {
  return (
    <div className="min-h-screen">
      {/* Header */}
      <header className="flex items-center justify-between p-4 md:px-8 border-b border-border bg-card/50 backdrop-blur-md sticky top-0 z-50">
        <div className="flex items-center gap-2">
          <Shield className="h-7 w-7 text-primary" />
          <span className="font-bold">HostelGuard</span>
          <span className="text-primary font-bold">AI</span>
        </div>
        <div className="flex gap-2">
          <Button variant="ghost" size="sm" asChild>
            <Link to="/login/student">Student Login</Link>
          </Button>
          <Button size="sm" asChild>
            <Link to="/login/admin">Admin Login</Link>
          </Button>
        </div>
      </header>

      {/* Hero */}
      <section className="relative overflow-hidden">
        <div className="absolute inset-0 bg-gradient-to-b from-primary/5 to-transparent" />
        <div className="container mx-auto px-4 py-20 md:py-32 text-center relative">
          <div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full glass text-xs text-primary mb-6 animate-pulse-glow">
            <QrCode className="h-3.5 w-3.5" />
            Scanner-Based Entry System
          </div>
          <h1 className="text-4xl md:text-6xl font-extrabold tracking-tight max-w-3xl mx-auto leading-tight">
            Smart Hostel Management,{" "}
            <span className="text-gradient">Powered by AI</span>
          </h1>
          <p className="text-muted-foreground text-lg md:text-xl mt-6 max-w-xl mx-auto">
            Streamline student check-ins, room allocation, and attendance tracking with an intelligent QR-based system.
          </p>
          <div className="flex flex-col sm:flex-row gap-3 justify-center mt-10">
            <Button size="lg" asChild>
              <Link to="/login/admin">
                Admin Portal <ArrowRight className="ml-2 h-4 w-4" />
              </Link>
            </Button>
            <Button size="lg" variant="outline" asChild>
              <Link to="/login/student">Student Portal</Link>
            </Button>
          </div>
        </div>
      </section>

      {/* Features */}
      <section className="container mx-auto px-4 py-16 md:py-24">
        <h2 className="text-2xl md:text-3xl font-bold text-center mb-12">
          Everything you need to manage your hostel
        </h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
          {features.map((f) => (
            <div key={f.title} className="glass rounded-lg p-6 hover:border-primary/30 transition-colors group">
              <div className="p-3 rounded-lg bg-primary/10 w-fit mb-4 group-hover:shadow-glow transition-shadow">
                <f.icon className="h-6 w-6 text-primary" />
              </div>
              <h3 className="font-semibold mb-2">{f.title}</h3>
              <p className="text-sm text-muted-foreground">{f.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-border py-8 text-center text-sm text-muted-foreground">
        <p>© 2026 HostelGuard AI. Smart Hostel Management System.</p>
      </footer>
    </div>
  );
}
Roommanagement.tsx
import { AppLayout } from "@/components/AppLayout";
import { ROOMS, STUDENTS } from "@/lib/mock-data";
import { BedDouble, Users } from "lucide-react";
import { cn } from "@/lib/utils";

export default function RoomManagement() {
  return (
    <AppLayout>
      <div className="space-y-6">
        <div>
          <h1 className="text-2xl font-bold">Room Management</h1>
          <p className="text-muted-foreground text-sm">{ROOMS.length} rooms across 3 floors</p>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {ROOMS.map((room) => {
            const isFull = room.occupied >= room.capacity;
            const isEmpty = room.occupied === 0;
            const roomStudents = STUDENTS.filter((s) => s.roomNumber === room.number);

            return (
              <div
                key={room.number}
                className={cn(
                  "glass rounded-lg p-5 transition-colors",
                  isFull && "border-success/30",
                  isEmpty && "border-muted-foreground/20"
                )}
              >
                <div className="flex items-center justify-between mb-3">
                  <div className="flex items-center gap-2">
                    <BedDouble className={cn("h-5 w-5", isFull ? "text-success" : isEmpty ? "text-muted-foreground" : "text-primary")} />
                    <span className="font-bold text-lg">Room {room.number}</span>
                  </div>
                  <span className="text-xs text-muted-foreground">Floor {room.floor}</span>
                </div>

                <div className="flex items-center gap-2 mb-3">
                  <div className="flex-1 h-2 rounded-full bg-muted overflow-hidden">
                    <div
                      className={cn("h-full rounded-full transition-all", isFull ? "bg-success" : "bg-primary")}
                      style={{ width: `${(room.occupied / room.capacity) * 100}%` }}
                    />
                  </div>
                  <span className="text-xs text-muted-foreground">{room.occupied}/{room.capacity}</span>
                </div>

                {roomStudents.length > 0 ? (
                  <div className="space-y-2">
                    {roomStudents.map((s) => (
                      <div key={s.id} className="flex items-center gap-2 text-sm">
                        <div className="h-6 w-6 rounded-full bg-primary/20 flex items-center justify-center text-primary text-xs font-bold">
                          {s.name[0]}
                        </div>
                        <span>{s.name}</span>
                        <span className={`ml-auto text-xs px-1.5 py-0.5 rounded ${
                          s.feeStatus === "paid" ? "bg-success/10 text-success" :
                          s.feeStatus === "pending" ? "bg-warning/10 text-warning" :
                          "bg-destructive/10 text-destructive"
                        }`}>{s.feeStatus}</span>
                      </div>
                    ))}
                  </div>
                ) : (
                  <p className="text-sm text-muted-foreground italic">No students assigned</p>
                )}
              </div>
            );
          })}
        </div>
      </div>
    </AppLayout>
  );
}

Studentdashboard.tsx
import { useAuth } from "@/contexts/AuthContext";
import { AppLayout } from "@/components/AppLayout";
import { StatCard } from "@/components/StatCard";
import { STUDENTS, ROOMS, ATTENDANCE_LOGS } from "@/lib/mock-data";
import { BedDouble, ClipboardCheck, CreditCard, QrCode } from "lucide-react";

export default function StudentDashboard() {
  const { userId } = useAuth();
  const student = STUDENTS.find((s) => s.id === userId);

  if (!student) return <AppLayout><p>Student not found.</p></AppLayout>;

  const room = ROOMS.find((r) => r.number === student.roomNumber);
  const myLogs = ATTENDANCE_LOGS.filter((l) => l.studentId === student.id);
  const roommates = STUDENTS.filter((s) => s.roomNumber === student.roomNumber && s.id !== student.id);

  return (
    <AppLayout>
      <div className="space-y-6">
        <div>
          <h1 className="text-2xl font-bold">Welcome, {student.name}</h1>
          <p className="text-muted-foreground text-sm">{student.course} • Room {student.roomNumber}</p>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <StatCard title="Room Number" value={student.roomNumber} icon={BedDouble} variant="primary" />
          <StatCard title="Fee Status" value={student.feeStatus} icon={CreditCard}
            variant={student.feeStatus === "paid" ? "success" : student.feeStatus === "pending" ? "warning" : "destructive"} />
          <StatCard title="Entries This Month" value={myLogs.length} icon={ClipboardCheck} variant="default" />
          <StatCard title="QR Code" value={student.qrCode} icon={QrCode} variant="primary" />
        </div>

        {/* Room Details */}
        <div className="glass rounded-lg p-5">
          <h3 className="font-semibold mb-3">Room Details</h3>
          <div className="grid grid-cols-2 gap-4 text-sm">
            <div><span className="text-muted-foreground">Room:</span> <span className="font-medium ml-1">{student.roomNumber}</span></div>
            <div><span className="text-muted-foreground">Floor:</span> <span className="font-medium ml-1">{room?.floor}</span></div>
            <div><span className="text-muted-foreground">Capacity:</span> <span className="font-medium ml-1">{room?.capacity}</span></div>
            <div><span className="text-muted-foreground">Occupied:</span> <span className="font-medium ml-1">{room?.occupied}</span></div>
          </div>
          {roommates.length > 0 && (
            <div className="mt-4">
              <p className="text-sm text-muted-foreground mb-2">Roommate(s):</p>
              {roommates.map((r) => (
                <div key={r.id} className="flex items-center gap-2 text-sm">
                  <div className="h-6 w-6 rounded-full bg-primary/20 flex items-center justify-center text-primary text-xs font-bold">{r.name[0]}</div>
                  <span>{r.name}</span>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Attendance */}
        <div className="glass rounded-lg overflow-hidden">
          <div className="p-4 border-b border-border">
            <h3 className="font-semibold">My Attendance</h3>
          </div>
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b border-border text-muted-foreground">
                  <th className="text-left p-3 font-medium">Date & Time</th>
                  <th className="text-left p-3 font-medium">Type</th>
                </tr>
              </thead>
              <tbody>
                {myLogs.length > 0 ? myLogs.map((log) => (
                  <tr key={log.id} className="border-b border-border/50">
                    <td className="p-3 text-muted-foreground">{new Date(log.timestamp).toLocaleString()}</td>
                    <td className="p-3">
                      <span className={`inline-flex px-2 py-0.5 rounded text-xs font-medium ${
                        log.type === "entry" ? "bg-success/10 text-success" : "bg-warning/10 text-warning"
                      }`}>{log.type}</span>
                    </td>
                  </tr>
                )) : (
                  <tr><td colSpan={2} className="p-4 text-center text-muted-foreground">No attendance records yet.</td></tr>
                )}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </AppLayout>
  );
}

Studentlistpage.tsx
import { AppLayout } from "@/components/AppLayout";
import { STUDENTS } from "@/lib/mock-data";
import { Phone, Mail } from "lucide-react";

export default function StudentList() {
  return (
    <AppLayout>
      <div className="space-y-6">
        <div>
          <h1 className="text-2xl font-bold">Student List</h1>
          <p className="text-muted-foreground text-sm">{STUDENTS.length} registered students</p>
        </div>

        <div className="glass rounded-lg overflow-hidden">
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b border-border text-muted-foreground">
                  <th className="text-left p-3 font-medium">Name</th>
                  <th className="text-left p-3 font-medium">Phone</th>
                  <th className="text-left p-3 font-medium">Room</th>
                  <th className="text-left p-3 font-medium">Course</th>
                  <th className="text-left p-3 font-medium">Fee Status</th>
                  <th className="text-left p-3 font-medium">QR Code</th>
                </tr>
              </thead>
              <tbody>
                {STUDENTS.map((s) => (
                  <tr key={s.id} className="border-b border-border/50 hover:bg-muted/30">
                    <td className="p-3">
                      <div>
                        <p className="font-medium">{s.name}</p>
                        <p className="text-xs text-muted-foreground flex items-center gap-1"><Mail className="h-3 w-3" />{s.email}</p>
                      </div>
                    </td>
                    <td className="p-3">
                      <span className="flex items-center gap-1 text-muted-foreground"><Phone className="h-3 w-3" />{s.phone}</span>
                    </td>
                    <td className="p-3 font-mono text-xs">{s.roomNumber}</td>
                    <td className="p-3 text-muted-foreground">{s.course}</td>
                    <td className="p-3">
                      <span className={`inline-flex px-2 py-0.5 rounded text-xs font-medium ${
                        s.feeStatus === "paid" ? "bg-success/10 text-success" :
                        s.feeStatus === "pending" ? "bg-warning/10 text-warning" :
                        "bg-destructive/10 text-destructive"
                      }`}>
                        {s.feeStatus}
                      </span>
                    </td>
                    <td className="p-3 font-mono text-xs text-primary">{s.qrCode}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </AppLayout>
  );
}

Studentlogin.tsx
import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import { useAuth } from "@/contexts/AuthContext";
import { GraduationCap, ArrowLeft } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

export default function StudentLogin() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const { loginAsStudent } = useAuth();
  const navigate = useNavigate();

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (loginAsStudent(email, password)) {
      navigate("/student");
    } else {
      setError("Invalid credentials. Try any student email / student123");
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center p-4">
      <div className="w-full max-w-sm space-y-6">
        <Link to="/" className="inline-flex items-center gap-1 text-sm text-muted-foreground hover:text-foreground">
          <ArrowLeft className="h-4 w-4" /> Back
        </Link>

        <div className="text-center">
          <div className="inline-flex items-center justify-center p-3 rounded-xl bg-primary/10 mb-4">
            <GraduationCap className="h-8 w-8 text-primary" />
          </div>
          <h1 className="text-2xl font-bold">Student Login</h1>
          <p className="text-sm text-muted-foreground mt-1">HostelGuard AI Portal</p>
        </div>

        <form onSubmit={handleSubmit} className="glass rounded-lg p-6 space-y-4">
          {error && <p className="text-sm text-destructive bg-destructive/10 p-2 rounded">{error}</p>}
          <div className="space-y-2">
            <Label>Email</Label>
            <Input type="email" value={email} onChange={(e) => setEmail(e.target.value)} placeholder="arjun@hostel.edu" required className="bg-muted/50" />
          </div>
          <div className="space-y-2">
            <Label>Password</Label>
            <Input type="password" value={password} onChange={(e) => setPassword(e.target.value)} placeholder="••••••••" required className="bg-muted/50" />
          </div>
          <Button type="submit" className="w-full">Sign In</Button>
          <p className="text-xs text-center text-muted-foreground">Demo: arjun@hostel.edu / student123</p>
        </form>
      </div>
    </div>
  );
}