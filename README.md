# antigravity-ruleset

Auto-updated Clash/mihomo domain rule-set for **Google Antigravity**.

## Sources

- MetaCubeX geosite: `google-gemini`, `google-deepmind`, `google`, `category-ai-!cn`
  (filtered by `antigravity`, `aicode`, `cloudcode`, `jetski`, `generativelanguage`)
- `curated.txt`: domains not yet covered upstream (e.g. `jetski-webchannel.googleapis.com`)

Updated daily by GitHub Actions.

## Usage

```yaml
rule-providers:
  antigravity:
    type: http
    behavior: domain
    format: yaml
    interval: 86400
    path: ./ruleset/antigravity.yaml
    url: https://raw.githubusercontent.com/KinoluKaslana/antigravity-ruleset/main/antigravity.yaml

rules:
  - RULE-SET,antigravity,Antigravity
```

If `raw.githubusercontent.com` is not reachable, prefix with `https://gh-proxy.com/`:

```
https://gh-proxy.com/https://raw.githubusercontent.com/KinoluKaslana/antigravity-ruleset/main/antigravity.yaml
```
