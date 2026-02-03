#!/usr/bin/env python3
"""
Random Data Generator - Generate fake data for testing.
"""

import random
import string
import json
import argparse
from typing import List, Dict, Any
from datetime import datetime, timedelta


FIRST_NAMES = ['James', 'Mary', 'John', 'Patricia', 'Robert', 'Jennifer', 
               'Michael', 'Linda', 'William', 'Elizabeth', 'David', 'Barbara',
               'Richard', 'Susan', 'Joseph', 'Jessica', 'Thomas', 'Sarah',
               'Charles', 'Karen', 'Christopher', 'Nancy', 'Daniel', 'Lisa',
               'Matthew', 'Margaret', 'Anthony', 'Betty', 'Mark', 'Sandra']

LAST_NAMES = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia',
              'Miller', 'Davis', 'Rodriguez', 'Martinez', 'Hernandez', 'Lopez',
              'Gonzalez', 'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore',
              'Jackson', 'Martin', 'Lee', 'Perez', 'Thompson', 'White',
              'Harris', 'Sanchez', 'Clark', 'Ramirez', 'Lewis', 'Robinson']

DOMAINS = ['gmail.com', 'yahoo.com', 'outlook.com', 'hotmail.com', 'icloud.com',
           'protonmail.com', 'mail.com', 'aol.com', 'fastmail.com', 'zoho.com']

CITIES = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix',
          'Philadelphia', 'San Antonio', 'San Diego', 'Dallas', 'San Jose',
          'Austin', 'Jacksonville', 'Fort Worth', 'Columbus', 'Charlotte',
          'Seattle', 'Denver', 'Washington', 'Boston', 'Nashville']

COMPANIES = ['TechCorp', 'DataSystems', 'CloudFirst', 'InnovateTech', 'NextGen',
             'Digital Solutions', 'Smart Systems', 'FutureTech', 'PrimeLogic',
             'AlphaTech', 'BetaWorks', 'GammaSoft', 'DeltaDev', 'EpsilonCode',
             'ZetaTech', 'Omega Solutions', 'SigmaDev', 'ThetaWorks']

JOB_TITLES = ['Software Engineer', 'Data Scientist', 'Product Manager', 'Designer',
              'Marketing Manager', 'Sales Representative', 'Account Executive',
              'Business Analyst', 'Project Manager', 'DevOps Engineer', 'CTO',
              'VP Engineering', 'Tech Lead', 'Frontend Developer', 'Backend Developer']


def random_name() -> str:
    return f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"


def random_email(name: str = None) -> str:
    if not name:
        name = random_name()
    parts = name.lower().split()
    formats = [
        f"{parts[0]}.{parts[1]}",
        f"{parts[0]}{parts[1][0]}",
        f"{parts[0]}{random.randint(1,999)}",
        f"{parts[0][0]}{parts[1]}{random.randint(1,99)}",
    ]
    return f"{random.choice(formats)}@{random.choice(DOMAINS)}"


def random_phone() -> str:
    return f"+1-{random.randint(200,999)}-{random.randint(100,999)}-{random.randint(1000,9999)}"


def random_address() -> Dict[str, str]:
    return {
        'street': f"{random.randint(100,9999)} {random.choice(['Main', 'Oak', 'Maple', 'Cedar', 'Pine'])} {random.choice(['St', 'Ave', 'Blvd', 'Dr', 'Ln'])}",
        'city': random.choice(CITIES),
        'state': random.choice(['CA', 'TX', 'NY', 'FL', 'IL', 'PA', 'OH', 'GA', 'NC', 'MI']),
        'zip': str(random.randint(10000, 99999)),
        'country': 'USA'
    }


def random_date(start_days: int = 365, end_days: int = 0) -> str:
    start = datetime.now() - timedelta(days=start_days)
    end = datetime.now() - timedelta(days=end_days)
    delta = end - start
    random_days = random.randint(0, delta.days)
    return (start + timedelta(days=random_days)).strftime('%Y-%m-%d')


def random_company() -> Dict[str, str]:
    return {
        'name': f"{random.choice(COMPANIES)} {random.choice(['Inc', 'LLC', 'Corp', 'Group', 'Systems'])}",
        'industry': random.choice(['Technology', 'Healthcare', 'Finance', 'Retail', 'Manufacturing',
                                   'Education', 'Media', 'Consulting', 'Real Estate', 'Hospitality']),
        'size': random.choice(['1-10', '11-50', '51-200', '201-500', '501-1000', '1000+'])
    }


def random_job() -> Dict[str, str]:
    return {
        'title': random.choice(JOB_TITLES),
        'department': random.choice(['Engineering', 'Product', 'Design', 'Marketing', 'Sales',
                                    'Operations', 'Finance', 'HR', 'Legal', 'Executive']),
        'salary': random.randint(40000, 200000)
    }


def random_uuid() -> str:
    return ''.join(random.choices(string.hexstring.lower[:8] + '-' + 
                                  string.hexstring.lower[:4] + '-' +
                                  string.hexstring.lower[:4] + '-' +
                                  string.hexstring.lower[:4] + '-' +
                                  string.hexstring.lower[:12], k=36))


def generate_users(count: int = 10, include_email: bool = True) -> List[Dict]:
    users = []
    for _ in range(count):
        name = random_name()
        user = {
            'id': random.randint(1000, 99999),
            'name': name,
            'email': random_email(name) if include_email else None,
            'phone': random_phone(),
            'address': random_address(),
            'created_at': random_date(180, 0),
        }
        users.append(user)
    return users


def generate_companies(count: int = 5) -> List[Dict]:
    companies = []
    for _ in range(count):
        company = random_company()
        company['contact'] = {
            'name': random_name(),
            'email': random_email(),
            'phone': random_phone(),
        }
        companies.append(company)
    return companies


def generate_transactions(count: int = 20) -> List[Dict]:
    transactions = []
    for i in range(count):
        transactions.append({
            'id': f"TX-{random.randint(10000, 99999)}",
            'amount': round(random.uniform(10, 5000), 2),
            'currency': random.choice(['USD', 'EUR', 'GBP', 'CAD']),
            'status': random.choice(['completed', 'pending', 'failed', 'refunded']),
            'type': random.choice(['purchase', 'subscription', 'refund', 'transfer']),
            'date': random_date(30, 0),
        })
    return transactions


def main():
    parser = argparse.ArgumentParser(
        description="Generate fake data for testing"
    )
    parser.add_argument('-c', '--count', type=int, default=10, help='Number of records')
    parser.add_argument('-u', '--users', action='store_true', help='Generate users')
    parser.add_argument('-C', '--companies', action='store_true', help='Generate companies')
    parser.add_argument('-t', '--transactions', action='store_true', help='Generate transactions')
    parser.add_argument('-a', '--all', action='store_true', help='Generate all types')
    parser.add_argument('-o', '--output', help='Output file')
    parser.add_argument('-j', '--json', action='store_true', help='JSON output')
    
    args = parser.parse_args()
    
    result = {}
    
    if args.users or args.all:
        result['users'] = generate_users(args.count)
    
    if args.companies or args.all:
        result['companies'] = generate_companies(args.count // 2)
    
    if args.transactions or args.all:
        result['transactions'] = generate_transactions(args.count)
    
    if not result:
        result['users'] = generate_users(args.count)
    
    output = json.dumps(result, indent=2)
    
    if args.output:
        with open(args.output, 'w') as f:
            f.write(output)
        print(f"Saved to {args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()
