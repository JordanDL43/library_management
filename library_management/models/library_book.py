from odoo import fields, models
from datetime import date


class LibraryBook(models.Model):
    _name = 'library.book'
    _description = "Library Book"

    title = fields.Char(string='Title', required = True)
    author = fields.Char(string='Author')
    date = fields.Date(string='Publication Date')
    state = fields.Selection([('borrowed', 'Borrowed'), ('available', 'Available'), ('reserved', 'Reserved')],
                             string='State',
                             default='available')
    borrowed_by = fields.Many2one('res.partner', string='Borrowed by')
    borrowed_date = fields.Date(string='Borrowed Date')
    library = fields.Char(string='Library')

    def change_state(self):
        for record in self:
            if record.state == 'available':
                record.state = 'reserved'
            elif record.state == 'reserved':
                record.state = 'borrowed'
                record.borrowed_date = date.today()

            else:
                record.state = 'available'
                record.borrowed_by = False
                record.borrowed_date = False
                record.library = False
