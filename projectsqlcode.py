CREATE DATABASE bank_system;

USE bank_system;
set autocommit=0;

CREATE TABLE user (
    name VARCHAR(100),
    account_no int auto_increment,
    mobile_no int,
    pin int,
    action_type VARCHAR(50),
    balance bigint,
	debit bigint,
    credit bigint,
    primary key(account_no)
);
alter table user modify mobile_no int not null,
add constraint mobile unique key (mobile_no);
select * from user;
desc user;

CREATE TABLE admins (
    id int primary key AUTO_INCREMENT,
    username VARCHAR(50),
    password int
);
select * from admins;
desc admins;

CREATE TABLE transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    account_no BIGINT NOT NULL,
    action_type VARCHAR(50) NOT NULL, 
    amount bigint,
    balance_after bigint,
    action_time DATETIME DEFAULT CURRENT_TIMESTAMP
);
select * from transactions;
desc transactions;



