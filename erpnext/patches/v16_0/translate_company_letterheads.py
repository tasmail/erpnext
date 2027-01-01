import frappe

TRANSLATED = {
	"{{ doc.doctype }}": "{{ _(doc.doctype) }}",
	'{{ company_address.country or ""}}': '{{ _(company_address.country) if company_address.country else "" }}',
}


def execute():
	"""The setup makes the letterheads once and no migrate updates them: put the translated expressions of their files into
	the existing records. Only these expressions change, so what a user edited stays."""
	for name in ("Company Letterhead", "Company Letterhead - Grey"):
		if not frappe.db.exists("Letter Head", name):
			continue
		letter_head = frappe.get_doc("Letter Head", name)
		content = letter_head.content or ""
		for old, new in TRANSLATED.items():
			content = content.replace(old, new)
		if content != letter_head.content:
			letter_head.db_set("content", content)
