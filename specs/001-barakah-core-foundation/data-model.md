# Data Model: BarakahCore Foundation

## Entities

### 1. User
- `id`: UUID (PK)
- `name`: String
- `cnic`: String (Unique)
- `risk_level`: Enum (LOW, MEDIUM, HIGH)
- `kyc_status`: Enum (PENDING, VERIFIED, REJECTED)
- `created_at`: Timestamp

### 2. Account
- `id`: UUID (PK)
- `user_id`: UUID (FK -> User.id)
- `account_type`: Enum (AMANAH, MUDARABAH)
- `balance`: Decimal (Precision 20, Scale 4)
- `zakat_eligible`: Boolean
- `hawl_start_date`: Timestamp (Nullable)
- `status`: Enum (ACTIVE, FROZEN, CLOSED)

### 3. LedgerEntry (Immutable)
- `id`: UUID (PK)
- `transaction_id`: UUID (FK -> Transaction.id)
- `account_id`: UUID (FK -> Account.id)
- `entry_type`: Enum (DEBIT, CREDIT)
- `amount`: Decimal (Precision 20, Scale 4)
- `asset_reference`: String (Reference to real asset/usufruct)
- `timestamp`: Timestamp

### 4. Transaction
- `id`: UUID (PK)
- `from_account_id`: UUID (FK -> Account.id)
- `to_account_id`: UUID (FK -> Account.id)
- `amount`: Decimal (Precision 20, Scale 4)
- `merchant_category_code`: String
- `shariah_cleared`: Boolean
- `status`: Enum (PENDING, COMPLETED, FAILED, BLOCKED)
- `timestamp`: Timestamp

### 5. Contract (Islamic Core)
- `id`: UUID (PK)
- `type`: Enum (MURABAHA)
- `user_id`: UUID (FK -> User.id)
- `asset_description`: Text
- `cost_price`: Decimal
- `selling_price`: Decimal
- `profit_margin`: Decimal
- `status`: Enum (DRAFT, ACTIVE, SETTLED, DEFAULTED)
- `created_at`: Timestamp

## Relationships

- **User -> Account**: One-to-Many
- **Account -> LedgerEntry**: One-to-Many
- **Transaction -> LedgerEntry**: One-to-Two (One Debit, One Credit)
- **User -> Contract**: One-to-Many
