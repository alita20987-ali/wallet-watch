import streamlit as st
import json
import random
from datetime import datetime, timedelta
import time
import threading

# ======================== PAGE CONFIG ========================
st.set_page_config(
    page_title="Wallet Watch",
    page_icon="💙",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ======================== CUSTOM CSS ========================
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #F0F4F8 0%, #E8EEF5 100%);
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #6366F1 0%, #8B5CF6 100%) !important;
    }
    .main-card {
        background: white;
        border-radius: 20px;
        padding: 25px;
        box-shadow: 0 8px 32px rgba(99, 102, 241, 0.1);
        margin-bottom: 20px;
    }
    .quote-card {
        background: linear-gradient(135deg, #FEF3C7 0%, #FDE68A 100%);
        border-left: 5px solid #F59E0B;
        border-radius: 20px;
        padding: 25px;
        margin-bottom: 25px;
    }
    .task-card {
        background: white;
        border-radius: 16px;
        padding: 18px;
        margin-bottom: 12px;
        box-shadow: 0 2px 12px rgba(0,0,0,0.06);
        border-left: 4px solid;
    }
    .cat-student { border-left-color: #8B5CF6 !important; }
    .cat-household { border-left-color: #14B8A6 !important; }
    .cat-office { border-left-color: #F59E0B !important; }
    .cat-health { border-left-color: #EC4899 !important; }
    .cat-creative { border-left-color: #3B82F6 !important; }
    .cat-social { border-left-color: #10B981 !important; }
    .cat-custom { border-left-color: #64748B !important; }
    .timer-display {
        background: linear-gradient(135deg, #1E1B4B 0%, #312E81 100%);
        border-radius: 24px;
        padding: 40px;
        text-align: center;
    }
    .timer-text {
        font-family: 'Courier New', monospace;
        font-size: 64px;
        font-weight: bold;
        color: #F59E0B;
    }
    .stat-card {
        background: white;
        border-radius: 16px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 4px 16px rgba(0,0,0,0.08);
    }
    .stat-number { font-size: 36px; font-weight: bold; }
    .schedule-item {
        background: white;
        border-radius: 16px;
        padding: 18px;
        margin-bottom: 12px;
        box-shadow: 0 2px 12px rgba(0,0,0,0.06);
        border-left: 4px solid #10B981;
    }
    .time-badge {
        background: linear-gradient(135deg, #6366F1 0%, #8B5CF6 100%);
        color: white;
        padding: 8px 16px;
        border-radius: 12px;
        font-weight: bold;
    }
    .status-ready {
        background: linear-gradient(135deg, #10B981 0%, #34D399 100%);
        color: white;
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: bold;
    }
    .status-waiting {
        background: linear-gradient(135deg, #F59E0B 0%, #FBBF24 100%);
        color: white;
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: bold;
    }
    .app-header {
        background: linear-gradient(135deg, #6366F1 0%, #8B5CF6 100%);
        color: white;
        padding: 20px 30px;
        border-radius: 20px;
        margin-bottom: 25px;
    }
    #MainMenu, footer, header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ======================== QUOTES ========================
QUOTES = [
    "Believe you can and you're halfway there. – Theodore Roosevelt",
    "The future belongs to those who believe in the beauty of their dreams. – Eleanor Roosevelt",
    "Don't watch the clock; do what it does. Keep going. – Sam Levenson",
    "The only way to do great work is to love what you do. – Steve Jobs",
    "Success is not final, failure is not fatal: it is the courage to continue that counts. – Winston Churchill",
    "Your time is limited, don't waste it living someone else's life. – Steve Jobs",
    "The best way to predict the future is to create it. – Peter Drucker",
    "Dream big and dare to fail. – Norman Vaughan",
    "It always seems impossible until it's done. – Nelson Mandela",
    "The secret of getting ahead is getting started. – Mark Twain",
    "Education is the passport to the future. – Malcolm X",
    "The beautiful thing about learning is that no one can take it away from you. – B.B. King",
    "Success is the sum of small efforts, repeated day in and day out. – Robert Collier",
    "The harder you work for something, the greater you'll feel when you achieve it. – Unknown",
    "Don't stop when you're tired. Stop when you're done. – Unknown",
    "Your limitation—it's only your imagination. – Unknown",
    "Push yourself, because no one else is going to do it for you. – Unknown",
    "Great things never come from comfort zones. – Unknown",
    "Dream it. Wish it. Do it. – Unknown",
    "Success doesn't just find you. You have to go out and get it. – Unknown",
    "The key to success is to focus on goals, not obstacles. – Unknown",
    "Dream bigger. Do bigger. – Unknown",
    "Little things make big days. – Unknown",
    "Don't give up! The beginning is always the hardest. – Unknown",
    "Wake up with determination. Go to bed with satisfaction. – Unknown",
    "Do something today that your future self will thank you for. – Unknown",
    "You don't have to be great to start, but you have to start to be great. – Zig Ziglar",
    "A journey of a thousand miles begins with a single step. – Lao Tzu",
    "What we learn with pleasure we never forget. – Alfred Mercier",
    "Be the change that you wish to see in the world. – Mahatma Gandhi",
    "Everything you've ever wanted is on the other side of fear. – George Addair",
    "Opportunities don't happen. You create them. – Chris Grosser",
    "It does not matter how slowly you go as long as you do not stop. – Confucius",
    "The only limit to our realization of tomorrow will be our doubts of today. – Franklin D. Roosevelt",
    "Do what you can, with what you have, where you are. – Theodore Roosevelt",
    "Start where you are. Use what you have. Do what you can. – Arthur Ashe",
    "Fall seven times, stand up eight. – Japanese Proverb",
    "Everything is hard before it is easy. – Goethe",
    "You are never too old to set another goal or to dream a new dream. – C.S. Lewis",
    "The expert in anything was once a beginner. – Helen Hayes"
]

CATEGORIES = {
    "Student": ["Study Math", "Study Science", "Read Book", "Write Assignment", "Prepare for Exam", "Attend Online Class", "Do Homework", "Research Project", "Practice Coding", "Review Notes"],
    "Household": ["Clean Room", "Do Laundry", "Cook Meal", "Wash Dishes", "Organize Closet", "Water Plants", "Grocery Shopping", "Take Out Trash", "Dust Furniture", "Make Bed"],
    "Office": ["Check Emails", "Write Report", "Attend Meeting", "Plan Project", "Review Documents", "Make Presentation", "Call Client", "Update Spreadsheet", "Team Discussion", "File Organization"],
    "Health": ["Morning Exercise", "Evening Walk", "Drink Water", "Meditation", "Yoga Session", "Healthy Meal", "Sleep Early", "Stretching", "Eye Rest Break", "Deep Breathing"],
    "Creative": ["Draw/Paint", "Write Journal", "Play Music", "Photography", "Craft Project", "Write Story", "Design Something", "Brainstorm Ideas", "Learn New Skill", "Watch Tutorial"],
    "Social": ["Call Family", "Meet Friends", "Reply Messages", "Plan Outing", "Birthday Wish", "Help Someone", "Community Service", "Networking", "Family Dinner", "Video Call"]
}

CAT_COLORS = {
    "Student": "#8B5CF6", "Household": "#14B8A6", "Office": "#F59E0B",
    "Health": "#EC4899", "Creative": "#3B82F6", "Social": "#10B981", "Custom": "#64748B"
}

# ======================== SESSION STATE ========================
def init_session_state():
    if 'user_name' not in st.session_state:
        st.session_state.user_name = ""
    if 'tasks' not in st.session_state:
        st.session_state.tasks = []
    if 'page' not in st.session_state:
        st.session_state.page = "welcome"
    if 'selected_category' not in st.session_state:
        st.session_state.selected_category = None
    if 'timer_running' not in st.session_state:
        st.session_state.timer_running = False
    if 'timer_task' not in st.session_state:
        st.session_state.timer_task = None
    if 'timer_start_time' not in st.session_state:
        st.session_state.timer_start_time = None
    if 'timer_duration' not in st.session_state:
        st.session_state.timer_duration = 0

init_session_state()

# ======================== HELPERS ========================
def get_daily_quote():
    return QUOTES[datetime.now().day % len(QUOTES)]

def format_duration(minutes):
    if minutes >= 60:
        hours = minutes // 60
        rem = minutes % 60
        return f"{hours} hour{'s' if hours > 1 else ''}" if rem == 0 else f"{hours}h {rem}m"
    return f"{minutes} min"

def get_cat_class(cat):
    return {"Student":"cat-student","Household":"cat-household","Office":"cat-office",
            "Health":"cat-health","Creative":"cat-creative","Social":"cat-social"}.get(cat,"cat-custom")

# ======================== SIDEBAR ========================
def sidebar():
    with st.sidebar:
        st.markdown("<h1 style='color:white;text-align:center;'>💙 Wallet Watch</h1>", unsafe_allow_html=True)
        if st.session_state.user_name:
            st.markdown(f"<p style='color:rgba(255,255,255,0.8);text-align:center;'>Hello, {st.session_state.user_name}! 👋</p>", unsafe_allow_html=True)
        st.markdown("<hr style='border-color:rgba(255,255,255,0.2);margin:20px 0;'>", unsafe_allow_html=True)
        
        pages = [("🏠 Dashboard","dashboard"),("➕ Add Task","add_task"),("📋 My Tasks","task_list"),
                 ("📅 Smart Schedule","schedule"),("⏱️ Task Timer","timer"),("📊 Audit Log","audit")]
        for label, key in pages:
            if st.button(label, key=f"nav_{key}", use_container_width=True):
                st.session_state.page = key
                st.rerun()

# ======================== PAGES ========================
def welcome():
    st.markdown("""
    <div style="text-align:center;padding:60px 20px;">
        <div style="font-size:48px;font-weight:bold;background:linear-gradient(135deg,#6366F1,#8B5CF6,#EC4899);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">💙 Wallet Watch</div>
        <div style="font-size:20px;color:#64748B;margin-bottom:40px;">Your Personal Productivity Assistant</div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        st.markdown("<div style='background:white;border-radius:20px;padding:30px;box-shadow:0 8px 32px rgba(99,102,241,0.1);text-align:center;'>", unsafe_allow_html=True)
        st.markdown("<h3 style='color:#6366F1;'>What's your name?</h3>", unsafe_allow_html=True)
        name = st.text_input("", placeholder="Enter your name...", key="welcome_name", label_visibility="collapsed")
        if st.button("✨ Let's Get Started!", type="primary", use_container_width=True):
            if name.strip():
                st.session_state.user_name = name.strip()
                st.session_state.page = "dashboard"
                st.rerun()
            else:
                st.error("Please enter your name! 😊")
        st.markdown("</div>", unsafe_allow_html=True)

def dashboard():
    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#6366F1,#8B5CF6);color:white;padding:20px 30px;border-radius:20px;margin-bottom:25px;">
        <h1 style="margin:0;">👋 Welcome back, {st.session_state.user_name}!</h1>
        <p style="margin:5px 0 0 0;opacity:0.9;">Let's make today productive and amazing ✨</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Quote
    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#FEF3C7,#FDE68A);border-left:5px solid #F59E0B;border-radius:20px;padding:25px;margin-bottom:25px;">
        <h4 style="color:#B45309;">💫 Today's Motivation</h4>
        <p style="font-size:18px;font-style:italic;color:#78350F;">"{get_daily_quote()}"</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Stats
    c1, c2, c3 = st.columns(3)
    for col, num, label, color in [(c1,len(st.session_state.tasks),"Total Tasks","#8B5CF6"),
                                    (c2,sum(1 for t in st.session_state.tasks if t.get("completed")),"Completed","#10B981"),
                                    (c3,len(st.session_state.tasks)-sum(1 for t in st.session_state.tasks if t.get("completed")),"Pending","#F59E0B")]:
        with col:
            st.markdown(f"""
            <div style="background:white;border-radius:16px;padding:20px;text-align:center;box-shadow:0 4px 16px rgba(0,0,0,0.08);">
                <div style="font-size:36px;font-weight:bold;color:{color};">{num}</div>
                <div style="font-size:14px;color:#64748B;">{label}</div>
            </div>
            """, unsafe_allow_html=True)
    
    # Quick Actions
    st.markdown("<h3 style='margin-top:30px;'>⚡ Quick Actions</h3>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        if st.button("➕ Add New Task", type="primary", use_container_width=True):
            st.session_state.page = "add_task"; st.rerun()
    with c2:
        if st.button("📅 View Schedule", type="secondary", use_container_width=True):
            st.session_state.page = "schedule"; st.rerun()
    
    # Recent tasks
    if st.session_state.tasks:
        st.markdown("<h3 style='margin-top:30px;'>📝 Recent Tasks</h3>", unsafe_allow_html=True)
        for task in st.session_state.tasks[-3:]:
            color = CAT_COLORS.get(task.get("category","Custom"),"#64748B")
            st.markdown(f"""
            <div style="background:white;border-radius:16px;padding:18px;margin-bottom:12px;box-shadow:0 2px 12px rgba(0,0,0,0.06);border-left:4px solid {color};">
                <div style="display:flex;justify-content:space-between;">
                    <span style="font-weight:bold;color:{color};">{task['name']}</span>
                    <span style="background:linear-gradient(135deg,#6366F1,#8B5CF6);color:white;padding:4px 12px;border-radius:20px;font-size:12px;">{format_duration(task['duration'])}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

def add_task():
    st.markdown("""
    <div style="background:linear-gradient(135deg,#6366F1,#8B5CF6);color:white;padding:20px 30px;border-radius:20px;margin-bottom:25px;">
        <h1 style="margin:0;">➕ Add New Task</h1>
        <p style="margin:5px 0 0 0;opacity:0.9;">Organize your day, one task at a time</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<h3 style='color:#6366F1;'>Step 1: Choose Category</h3>", unsafe_allow_html=True)
    cols = st.columns(3)
    colors = ["#8B5CF6","#14B8A6","#F59E0B","#EC4899","#3B82F6","#10B981"]
    for i, (cat, color) in enumerate(zip(CATEGORIES.keys(), colors)):
        with cols[i % 3]:
            btn_type = "primary" if st.session_state.selected_category == cat else "secondary"
            if st.button(cat, key=f"cat_{cat}", use_container_width=True, type=btn_type):
                st.session_state.selected_category = cat
                st.rerun()
    
    if st.session_state.selected_category:
        st.markdown(f"<h3 style='color:{CAT_COLORS[st.session_state.selected_category]};'>Step 2: Select Task from {st.session_state.selected_category}</h3>", unsafe_allow_html=True)
        selected = st.selectbox("Choose:", CATEGORIES[st.session_state.selected_category], key="task_sel")
        custom = st.text_input("Or custom task:", placeholder="Type your own...", key="custom")
        
        st.markdown("<h3 style='color:#6366F1;'>Step 3: Duration</h3>", unsafe_allow_html=True)
        c1, c2 = st.columns([2,1])
        with c1: dur_val = st.number_input("Duration:", min_value=1, value=30, key="dur")
        with c2: dur_unit = st.selectbox("Unit:", ["minutes","hours"], key="unit")
        
        pref = st.text_input("Preferred time (optional):", placeholder="HH:MM e.g. 14:30", key="pref")
        
        if st.button("✨ Add Task", type="primary", use_container_width=True):
            name = custom.strip() if custom.strip() else selected
            dur_min = int(dur_val * 60) if dur_unit == "hours" else int(dur_val)
            
            existing = next((t for t in st.session_state.tasks if t["name"] == name), None)
            if existing:
                existing["duration"] += dur_min
                st.success(f"✅ Added time to '{name}'! Total: {format_duration(existing['duration'])}")
            else:
                st.session_state.tasks.append({
                    "id": len(st.session_state.tasks)+1, "name": name, "duration": dur_min,
                    "unit": dur_unit, "preferred_time": pref, "category": st.session_state.selected_category if not custom.strip() else "Custom",
                    "completed": False, "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
                })
                st.success(f"✅ Task '{name}' added!")
            st.session_state.selected_category = None
            time.sleep(1)
            st.rerun()

def task_list():
    st.markdown("""
    <div style="background:linear-gradient(135deg,#6366F1,#8B5CF6);color:white;padding:20px 30px;border-radius:20px;margin-bottom:25px;">
        <h1 style="margin:0;">📋 My Tasks</h1>
    </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.tasks:
        st.info("📝 No tasks yet!")
        return
    
    for i, task in enumerate(st.session_state.tasks):
        color = CAT_COLORS.get(task.get("category","Custom"),"#64748B")
        st.markdown(f"""
        <div style="background:white;border-radius:16px;padding:18px;margin-bottom:12px;box-shadow:0 2px 12px rgba(0,0,0,0.06);border-left:4px solid {color};">
            <div style="display:flex;justify-content:space-between;align-items:center;">
                <div>
                    <span style="font-weight:bold;color:{color};font-size:17px;">{task['name']}</span>
                    <span style="background:{color}20;color:{color};padding:2px 10px;border-radius:12px;font-size:11px;margin-left:10px;">{task.get('category','Custom')}</span>
                    <div style="color:#64748B;font-size:13px;">Duration: {format_duration(task['duration'])} | Created: {task.get('created_at','')}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        c1, c2 = st.columns([6,1])
        with c2:
            if st.button("🗑️", key=f"del_{i}"):
                st.session_state.tasks.pop(i)
                st.success("🗑️ Deleted!")
                time.sleep(0.5)
                st.rerun()

def schedule():
    st.markdown("""
    <div style="background:linear-gradient(135deg,#6366F1,#8B5CF6);color:white;padding:20px 30px;border-radius:20px;margin-bottom:25px;">
        <h1 style="margin:0;">📅 Smart Schedule</h1>
    </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.tasks:
        st.info("📅 No tasks!"); return
    
    tasks_copy = st.session_state.tasks.copy()
    with_time = [t for t in tasks_copy if t.get("preferred_time")]
    without_time = [t for t in tasks_copy if not t.get("preferred_time")]
    with_time.sort(key=lambda x: x["preferred_time"])
    without_time.sort(key=lambda x: x["duration"])
    schedule_list = with_time + without_time
    
    now = datetime.now()
    st.markdown(f"""
    <div style="text-align:center;margin:20px 0;">
        <span style="background:linear-gradient(135deg,#6366F1,#8B5CF6);color:white;padding:10px 25px;border-radius:20px;font-size:16px;font-weight:bold;">
            📆 {now.strftime('%A, %B %d, %Y')}
        </span>
    </div>
    """, unsafe_allow_html=True)
    
    current = now.replace(hour=9, minute=0)
    for i, task in enumerate(schedule_list):
        end = current + timedelta(minutes=task["duration"])
        st.markdown(f"""
        <div style="background:white;border-radius:16px;padding:18px;margin-bottom:12px;box-shadow:0 2px 12px rgba(0,0,0,0.06);border-left:4px solid #10B981;display:flex;align-items:center;gap:15px;">
            <div style="background:linear-gradient(135deg,#6366F1,#8B5CF6);color:white;padding:8px 16px;border-radius:12px;font-weight:bold;min-width:120px;text-align:center;">
                {current.strftime('%H:%M')} - {end.strftime('%H:%M')}
            </div>
            <div style="flex:1;">
                <div style="font-weight:bold;font-size:16px;">{task['name']}</div>
                <div style="color:#64748B;font-size:13px;">{format_duration(task['duration'])}</div>
            </div>
            <div style="background:linear-gradient(135deg,#10B981,#34D399);color:white;width:36px;height:36px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:bold;">
                {i+1}
            </div>
        </div>
        """, unsafe_allow_html=True)
        current = end + timedelta(minutes=10)

def timer():
    st.markdown("""
    <div style="background:linear-gradient(135deg,#6366F1,#8B5CF6);color:white;padding:20px 30px;border-radius:20px;margin-bottom:25px;">
        <h1 style="margin:0;">⏱️ Task Timer</h1>
    </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.tasks:
        st.info("⏱️ No tasks!"); return
    
    names = [f"{t['name']} ({format_duration(t['duration'])})" for t in st.session_state.tasks]
    idx = st.selectbox("Choose:", range(len(names)), format_func=lambda i: names[i], key="timer_sel")
    task = st.session_state.tasks[idx]
    
    if st.session_state.timer_running and st.session_state.timer_task == task["name"]:
        elapsed = (datetime.now() - st.session_state.timer_start_time).total_seconds()
        remaining = max(0, st.session_state.timer_duration - int(elapsed))
        mins, secs = remaining // 60, remaining % 60
        
        st.markdown(f"""
        <div style="background:linear-gradient(135deg,#1E1B4B,#312E81);border-radius:24px;padding:40px;text-align:center;margin:20px 0;">
            <div style="color:rgba(255,255,255,0.7);font-size:18px;">⏱️ {st.session_state.timer_task}</div>
            <div style="font-family:'Courier New',monospace;font-size:64px;font-weight:bold;color:#F59E0B;">{mins:02d}:{secs:02d}</div>
        </div>
        """, unsafe_allow_html=True)
        
        if remaining <= 0:
            st.session_state.timer_running = False
            st.balloons()
            st.success(f"🎉 '{task['name']}' complete!")
        else:
            time.sleep(1)
            st.rerun()
    else:
        st.markdown(f"""
        <div style="background:linear-gradient(135deg,#1E1B4B,#312E81);border-radius:24px;padding:40px;text-align:center;margin:20px 0;">
            <div style="color:rgba(255,255,255,0.7);font-size:18px;">Ready</div>
            <div style="font-family:'Courier New',monospace;font-size:64px;font-weight:bold;color:#F59E0B;">{format_duration(task['duration'])}</div>
        </div>
        """, unsafe_allow_html=True)
    
    c1, c2 = st.columns(2)
    with c1:
        if not st.session_state.timer_running:
            if st.button("▶️ Start", type="primary", use_container_width=True):
                st.session_state.timer_running = True
                st.session_state.timer_task = task["name"]
                st.session_state.timer_start_time = datetime.now()
                st.session_state.timer_duration = task["duration"] * 60
                st.rerun()
    with c2:
        if st.session_state.timer_running:
            if st.button("⏹️ Stop", type="secondary", use_container_width=True):
                st.session_state.timer_running = False
                st.session_state.timer_task = None
                st.rerun()
    
    if idx + 1 < len(st.session_state.tasks):
        next_t = st.session_state.tasks[idx + 1]
        st.markdown(f"""
        <div style="background:white;border-radius:16px;padding:15px;margin-top:20px;box-shadow:0 2px 12px rgba(0,0,0,0.06);border-left:4px solid #F59E0B;">
            <div style="color:#64748B;font-size:13px;">⏭️ Next</div>
            <div style="font-weight:bold;">{next_t['name']}</div>
        </div>
        """, unsafe_allow_html=True)

def audit():
    st.markdown("""
    <div style="background:linear-gradient(135deg,#6366F1,#8B5CF6);color:white;padding:20px 30px;border-radius:20px;margin-bottom:25px;">
        <h1 style="margin:0;">📊 Audit Log</h1>
    </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.tasks:
        st.info("📊 No tasks!"); return
    
    now = datetime.now()
    current = now.replace(hour=9, minute=0)
    for i, task in enumerate(st.session_state.tasks):
        status = "status-ready" if i == 0 else "status-waiting"
        text = "READY" if i == 0 else "WAITING"
        color = CAT_COLORS.get(task.get("category","Custom"),"#64748B")
        st.markdown(f"""
        <div style="background:white;border-radius:16px;padding:18px;margin-bottom:12px;box-shadow:0 2px 12px rgba(0,0,0,0.06);border-left:4px solid {color};display:flex;align-items:center;gap:15px;">
            <div class="{status}">{text}</div>
            <div style="flex:1;">
                <div style="font-weight:bold;">{task['name']}</div>
                <div style="color:#64748B;font-size:12px;">{current.strftime('%H:%M')} | {format_duration(task['duration'])}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        current += timedelta(minutes=task["duration"] + 10)

# ======================== MAIN ========================
def main():
    if st.session_state.page != "welcome":
        sidebar()
    
    pages = {"welcome": welcome, "dashboard": dashboard, "add_task": add_task,
             "task_list": task_list, "schedule": schedule, "timer": timer, "audit": audit}
    pages.get(st.session_state.page, welcome)()

if __name__ == "__main__":
    main()