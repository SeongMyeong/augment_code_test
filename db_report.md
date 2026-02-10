# Database Schema Report: student_management

## Table: `attendance`

### Columns
| Name | Type | Nullable | PK |
|------|------|----------|----|
| `id` | `BIGINT` | NOT NULL |  |
| `student_id` | `BIGINT` | NOT NULL |  |
| `timestamp` | `DATETIME` | NOT NULL |  |
| `status` | `ENUM` | NOT NULL |  |


## Table: `messages`

### Columns
| Name | Type | Nullable | PK |
|------|------|----------|----|
| `id` | `BIGINT` | NOT NULL |  |
| `sender_id` | `BIGINT` | NOT NULL |  |
| `receiver_id` | `BIGINT` | NOT NULL |  |
| `content` | `TEXT COLLATE "utf8mb4_unicode_ci"` | NOT NULL |  |
| `is_read` | `TINYINT` | NOT NULL |  |
| `timestamp` | `DATETIME` | NOT NULL |  |

### Foreign Keys
- `receiver_id` -> `users.id`
- `sender_id` -> `users.id`

## Table: `seats`

### Columns
| Name | Type | Nullable | PK |
|------|------|----------|----|
| `id` | `BIGINT` | NOT NULL |  |
| `seat_number` | `INTEGER` | NOT NULL |  |
| `is_occupied` | `TINYINT` | NOT NULL |  |
| `student_id` | `BIGINT` | NULL |  |

### Foreign Keys
- `student_id` -> `users.id`

## Table: `student_admin_map`

### Columns
| Name | Type | Nullable | PK |
|------|------|----------|----|
| `id` | `BIGINT` | NOT NULL |  |
| `student_id` | `BIGINT` | NOT NULL |  |
| `admin_id` | `BIGINT` | NOT NULL |  |

### Foreign Keys
- `admin_id` -> `users.id`
- `student_id` -> `users.id`

## Table: `student_parent_map`

### Columns
| Name | Type | Nullable | PK |
|------|------|----------|----|
| `id` | `BIGINT` | NOT NULL |  |
| `student_id` | `BIGINT` | NOT NULL |  |
| `parent_id` | `BIGINT` | NOT NULL |  |

### Foreign Keys
- `parent_id` -> `users.id`
- `student_id` -> `users.id`

## Table: `users`

### Columns
| Name | Type | Nullable | PK |
|------|------|----------|----|
| `id` | `BIGINT` | NOT NULL |  |
| `username` | `VARCHAR(255) COLLATE "utf8mb4_unicode_ci"` | NOT NULL |  |
| `password_hash` | `VARCHAR(255) COLLATE "utf8mb4_unicode_ci"` | NOT NULL |  |
| `role` | `ENUM` | NOT NULL |  |
| `class_name` | `VARCHAR(50) COLLATE "utf8mb4_unicode_ci"` | NULL |  |
| `device_token` | `VARCHAR(255) COLLATE "utf8mb4_unicode_ci"` | NULL |  |


