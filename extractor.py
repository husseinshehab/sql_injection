import re

class DataExtractor:
    def __init__(self):
        self.db_patterns = {
            'mysql': [
                r"MySQL server version",
                r"You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version",
                r"com\.mysql\.jdbc\.exceptions"
            ],
            'mssql': [
                r"Microsoft SQL Server",
                r"System\.Data\.SqlClient\.SqlException",
                r"Unclosed quotation mark after the character string",
                r"OLE DB Provider for SQL Server"
            ]
        }
        
        self.error_patterns = [
            r"SQL syntax",
            r"syntax error",
            r"unexpected end of SQL command",
            r"quoted string not properly terminated",
            r"ORA-[0-9]{5}",
            r"Warning: mysql_",
            r"Microsoft OLE DB Provider for SQL Server"
        ]
        
        self.data_patterns = {
            'mysql': {
                'database': r"<td>([^<]+)</td>",
                'table': r"<td>([^<]+)</td>",
                'column': r"<td>([^<]+)</td>",
                'row': r":([^:]+):"
            },
            'mssql': {
                'database': r"<td>([^<]+)</td>",
                'table': r"<td>([^<]+)</td>",
                'column': r"<td>([^<]+)</td>",
                'row': r"\|([^\|]+)\|"
            }
        }
    
    def is_vulnerable(self, response_text):
        for pattern in self.error_patterns:
            if re.search(pattern, response_text, re.IGNORECASE):
                return True
        return False
    
    def detect_db(self, response_text):
        for db_type, patterns in self.db_patterns.items():
            for pattern in patterns:
                if re.search(pattern, response_text, re.IGNORECASE):
                    return db_type
        return None
    
    def parse_response(self, response_text, db_type, data_type):
        if data_type not in ['databases', 'tables', 'columns', 'dump']:
            return None
        
        pattern_key = {
            'databases': 'database',
            'tables': 'table',
            'columns': 'column',
            'dump': 'row'
        }.get(data_type)
        
        if not pattern_key:
            return None
        
        pattern = self.data_patterns[db_type][pattern_key]
        matches = re.findall(pattern, response_text)
        
        if matches:
            return list(set(matches))  # Remove duplicates
        return None