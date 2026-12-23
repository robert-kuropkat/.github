# Studio wiki authoring standards

Apply these conventions to all studio `*.wiki` repositories.

## Breadcrumbs

- Make breadcrumbs the first nonempty line on every new or revised wiki content page, above the page title.
- Start with `[Home](Home)` and append ancestor sections in reading order, separated by ` | `.
- Use existing canonical wiki page names and filename casing. Include intermediate sections such as Documentation and Onboarding where applicable.
- Follow the breadcrumb line with a blank line. Do not repeat it below the title or link the current page to itself.
- Home is the root and may omit breadcrumbs; `_Sidebar.md` and `_Footer.md` are layout fragments and are exempt. Repository guidance and tooling files are not wiki content pages.
- Verify breadcrumb links against real pages during review. Breadcrumbs are navigation, separate from native GitHub issue ownership.

Example for a nested guide:

```markdown
[Home](Home) | [Documentation](Documentation) | [Onboarding](Studio-Onboarding)

# Guide title
```

For another wiki, use that site's real ancestor pages rather than copying links to pages it does not have.
