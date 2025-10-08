-- 智能眼镜社交辅助系统数据库 schema

-- 创建 contacts 表
CREATE TABLE IF NOT EXISTS contacts (
    contact_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    tags TEXT,  -- 可以存储为JSON数组或逗号分隔的字符串
    last_meeting TEXT,  -- 日期格式 YYYY-MM-DD
    avatar BLOB,  -- 可选的头像数据
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 创建 interactions 表
CREATE TABLE IF NOT EXISTS interactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    contact_id TEXT,
    scene TEXT NOT NULL,
    suggestion TEXT,
    used BOOLEAN DEFAULT 0,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (contact_id) REFERENCES contacts(contact_id)
);

-- 创建 users 表
CREATE TABLE IF NOT EXISTS users (
    user_id TEXT PRIMARY KEY,
    username TEXT NOT NULL,
    settings TEXT,  -- 存储用户设置（JSON格式）
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 插入初始测试数据
INSERT OR IGNORE INTO contacts (contact_id, name, tags, last_meeting) VALUES 
    ('c_001', 'Alice', '["AI", "创业"]', '2025-09-20'),
    ('c_002', 'Bob', '["音乐", "旅行"]', '2025-09-28');

-- 创建索引以提高查询性能
CREATE INDEX IF NOT EXISTS idx_contacts_name ON contacts (name);
CREATE INDEX IF NOT EXISTS idx_interactions_contact_id ON interactions (contact_id);
CREATE INDEX IF NOT EXISTS idx_interactions_timestamp ON interactions (timestamp);