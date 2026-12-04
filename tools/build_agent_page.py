"""Build an agent copy of /tours/ whose WhatsApp buttons go to the agent's number.
Usage: python3 tools/build_agent_page.py <slug> <phone digits, e.g. 972515595780>
Output: <slug>/index.html (same depth as tours/, so ../images keep working).
The office Meta pixel is removed so agent leads stay separate from office leads."""
import re, sys, pathlib
slug, phone = sys.argv[1], re.sub(r'\D', '', sys.argv[2])
src = pathlib.Path('tours/index.html').read_text(encoding='utf-8')
out = src.replace('wa.me/972559237382', f'wa.me/{phone}')
out = re.sub(r'<!-- Meta Pixel -->.*?</noscript>\n', '', out, flags=re.S)
out = re.sub(r"<script>\s*document\.querySelectorAll\('a\[data-tour\]'\).*?</script>\n", '', out, flags=re.S)
out = out.replace('<head>', '<head>\n<meta name="robots" content="noindex">', 1)
assert '972559237382' not in out and 'fbq(' not in out
d = pathlib.Path(slug); d.mkdir(exist_ok=True)
(d / 'index.html').write_text(out, encoding='utf-8')
print(f'{slug}/index.html -> wa.me/{phone}')
