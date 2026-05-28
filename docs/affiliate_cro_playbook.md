# Affiliate CRO Playbook

## Objective
Turn documentation traffic into qualified Multilogin Cloud Phone clicks without scattering links, codes, or tracking logic across the repo.

## Promo Code Strategy
- `SAAS50`: position for SaaS teams, agencies, and operators who need scalable mobile infrastructure.
- `MIN50`: position for lean builders, testers, and first campaigns where lower setup friction matters.

## Placement Strategy
- `primary`: broad conversion block in the affiliate section.
- `quickstart`: contextual CTA after installation, when intent is highest.
- `validator`: trust CTA after stealth report workflow, when readers understand validation value.

## Rules
- Never hardcode links directly in docs.
- Change codes, CTA copy, UTM tags, and brand data only in `config/affiliate.yml`.
- Run `python scripts/build_docs.py` after copy/config updates.
- Run `python scripts/affiliate_audit.py` before publishing.

## Optimization Loop
1. Add a placement with a unique `utm_content`.
2. Render docs with `scripts/build_docs.py`.
3. Compare click quality by placement.
4. Promote the highest-intent angle into `primary`.
