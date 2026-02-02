def generate_table(headers, rows):
    table_html = '<table border="1">'
    if headers:
        table_html += '<tr>'
        for header in headers:
            table_html += f'<th>{header}</th>'
        table_html += '</tr>'
    for row in rows:
        table_html += '<tr>'
        for cell in row:
            table_html += f'<td>{cell}</td>'
        table_html += '</tr>'
    table_html += '</table>'
    return table_html