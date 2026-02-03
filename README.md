# Random Data Generator

Generate fake data for testing and development.

## Features

- Generate users, companies, transactions
- Realistic names, emails, addresses
- Configurable count
- JSON output
- Zero dependencies

## Usage

### Generate users
```bash
python random_data_generator.py -u -c 5
```

### Generate all data types
```bash
python random_data_generator.py -a -c 10
```

### Save to file
```bash
python random_data_generator.py -a -c 100 -o test_data.json
```

### Generate companies only
```bash
python random_data_generator.py -C -c 20
```

## Output Example

```json
{
  "users": [
    {
      "id": 12345,
      "name": "John Smith",
      "email": "john.smith@gmail.com",
      "phone": "+1-555-123-4567",
      "address": {
        "street": "123 Main St",
        "city": "New York",
        "state": "NY",
        "zip": "10001",
        "country": "USA"
      }
    }
  ]
}
```

## Use Cases

- Software testing
- Database seeding
- Demo environments
- Prototyping
- Load testing

## Support

If this tool helps you, consider supporting development:
- GitHub Sponsors: @aidencole
- Ko-fi: ko-fi.com/aidencole
