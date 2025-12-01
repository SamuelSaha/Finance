-- Accounts: every bank, card, wrapper
CREATE TABLE IF NOT EXISTS accounts (
  account_id        TEXT PRIMARY KEY,
  institution       TEXT,          -- Boursorama, Fortuneo, Revolut, TR, etc.
  account_name      TEXT,          -- "Compte courant Boursorama", "PEA Fortuneo"
  account_type      TEXT,          -- checking, savings, PEA, AV, PER, CTO, credit_card, wallet
  currency          TEXT,          -- 'EUR', 'USD'
  tax_wrapper       TEXT,          -- NULL, 'PEA', 'AV', 'PER'
  is_credit         BOOLEAN,       -- true for Amex, Revolut credit line, etc.
  credit_limit      DOUBLE,        -- for utilization
  opened_on         DATE,
  closed_on         DATE
);

-- Transactions: Linxo + TR normalized here
CREATE TABLE IF NOT EXISTS transactions (
  tx_id             TEXT PRIMARY KEY,
  source            TEXT,          -- 'linxo', 'trade_republic'
  account_id        TEXT REFERENCES accounts(account_id),
  tx_date           DATE,
  booking_date      DATE,
  description       TEXT,
  merchant          TEXT,
  amount            DOUBLE,        -- + income, - expense/investment
  currency          TEXT,
  category_raw      TEXT,          -- original category from source
  category_group    TEXT,          -- Needs/Wants/Growth/Tax/Fee/Transfer
  category_type     TEXT,          -- 'income','expense','investment','tax','fee','transfer'
  is_planned        BOOLEAN,       -- manually tagged
  is_recurring      BOOLEAN,       -- detected from pattern
  is_fx             BOOLEAN,       -- foreign currency tx
  fx_optimal        BOOLEAN,       -- true if card choice optimal
  is_tax            BOOLEAN,
  is_fee            BOOLEAN,
  is_passive_income BOOLEAN,       -- dividends, interests, cashback
  tags              TEXT[]         -- json/array of extra tags
);

-- Holdings & prices (for TR + PEA/CTO)
CREATE TABLE IF NOT EXISTS holdings (
  holding_id        TEXT PRIMARY KEY,
  account_id        TEXT REFERENCES accounts(account_id),
  symbol            TEXT,
  name              TEXT,
  asset_class       TEXT,      -- equity, bond, cash, crypto, reit, etc.
  region            TEXT,      -- EU, US, EM, etc.
  currency          TEXT,
  quantity          DOUBLE,
  cost_basis        DOUBLE      -- total cost in EUR
);

CREATE TABLE IF NOT EXISTS prices (
  symbol            TEXT,
  price_date        DATE,
  price             DOUBLE,
  currency          TEXT,
  PRIMARY KEY (symbol, price_date)
);

-- Taxes and fees can also be deduced from transactions,
-- but a helper table for mapping rules is nice:
CREATE TABLE IF NOT EXISTS rule_tags (
  rule_id           TEXT,
  pattern           TEXT,      -- regex on description / merchant
  tag_type          TEXT,      -- 'tax','fee','fx','subscription'
  weight            DOUBLE
);
