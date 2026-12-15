# from odoo import http


# class LabEquipment(http.Controller):
#     @http.route('/lab_equipment/lab_equipment', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/lab_equipment/lab_equipment/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('lab_equipment.listing', {
#             'root': '/lab_equipment/lab_equipment',
#             'objects': http.request.env['lab_equipment.lab_equipment'].search([]),
#         })

#     @http.route('/lab_equipment/lab_equipment/objects/<model("lab_equipment.lab_equipment"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('lab_equipment.object', {
#             'object': obj
#         })

