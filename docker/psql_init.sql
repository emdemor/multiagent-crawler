-- Database initialization script for PostgreSQL
-- This file is automatically run when the PostgreSQL container starts

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Transparency requests table
CREATE TABLE IF NOT EXISTS transparency_requests (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    request_id VARCHAR(255) UNIQUE NOT NULL,
    status VARCHAR(50) NOT NULL DEFAULT 'pending',
    progress INTEGER DEFAULT 0,
    message TEXT,
    content TEXT,
    metadata JSONB,
    result JSONB,
    error_message TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMP WITH TIME ZONE
);

-- Index for faster queries
CREATE INDEX IF NOT EXISTS idx_transparency_requests_status ON transparency_requests(status);
CREATE INDEX IF NOT EXISTS idx_transparency_requests_created_at ON transparency_requests(created_at);

-- Function to update the updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Trigger to automatically update updated_at
CREATE TRIGGER update_transparency_requests_updated_at 
    BEFORE UPDATE ON transparency_requests 
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();