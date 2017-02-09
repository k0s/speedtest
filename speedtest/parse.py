# -*- coding: utf-8 -*-

"""
parsing functions for speedtest
"""

def parse_columns(output, headers=None):
    """
    parse column delimited output:

    >>> parse_columns('''
    NAME      ACTIVE   DRIVER       STATE     URL   SWARM
    default   -        virtualbox   Stopped
    ''')
    [{'NAME': 'default', 'ACTIVE': '-', 'DRIVER': 'virtualbox', 'STATE': 'Stopped': 'URL': '', 'SWARM': ''}]
    """
    lines = output.strip().splitlines()
    if not lines:
        return []
    header_line = lines.pop(0)
    if not headers:
        headers = header_line.strip().split()
    start = 0
    indices = []
    for header in headers:
        indices.append(header_line.find(header, start))
        start = indices[-1] + len(header)
    indices = zip(indices, indices[1:]+[None])
    rows = [[line[start:end].strip() for start, end, in indices]
            for line in lines]
    rows = [dict(zip(headers, row))
            for row in rows]
    return rows
