# Sanitization Map

Every piece of content must be sanitized before publication.
Apply substitutions below to all posts, code blocks, and config examples.

---

## Network Addressing

| Real value | Sanitized value | Context |
|---|---|---|
| `192.168.x.x` | `10.0.0.x` | Home LAN subnet |
| _add your ranges_ | | |

## Hostnames and Domains

| Real value | Sanitized value | Context |
|---|---|---|
| `your-tailscale-domain.ts.net` | `homelab.ts.net` | Tailscale domain |
| `your-real-hostname` | `node-01` | Server hostname |
| _add your hostnames_ | | |

## Personal Identifiers

| Real value | Sanitized value | Context |
|---|---|---|
| `YourGitHubUsername` | *(omit)* | GitHub username |
| `your@email.com` | `admin@example.com` | Email address |
| `yourlocaluser` | `admin` | Local username |
| _add your identifiers_ | | |

## Vendor Branding — KEEP

These are product/vendor names, not personal information. Keep them:
- (list the vendor tools your series covers)

## Omitted Content

Remove all references to the following:

| Content | Reason |
|---|---|
| _list anything that must be omitted_ | |

## NFS Paths / File Paths

| Real path | Sanitized path |
|---|---|
| `/home/yourusername/` | `/home/admin/` |
| _add your paths_ | | |

---

## Sanitization Method

### Text search verification

```bash
# Check for remaining personal info after substitution
grep -r "your-real-value" --include="*.yaml" --include="*.md" --include="*.tf" .

# Check for remaining IPs
grep -r "192\.168\." --include="*.yaml" --include="*.md" .
```

### Bulk substitution

```bash
find . -type f \( -name "*.yaml" -o -name "*.md" -o -name "*.tf" -o -name "*.sh" \) \
  | xargs sed -i \
    -e 's/real-value/sanitized-value/g' \
    -e 's/192\.168\./10.0.0./g'
```

---

*Map version: [date]*
