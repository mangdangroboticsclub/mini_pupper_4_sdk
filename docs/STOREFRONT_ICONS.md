# Storefront icons and banners

Storefront artwork is optional. Images must use these exact dimensions and be in WebP format:

| Artwork | Required size | Manifest field | Default when skipped |
|---|---:|---|---|
| Icon | **512 × 512 pixels** | `icon_url` | Mini Pupper eyes |
| Banner | **1600 × 900 pixels** | `banner_url` | Standard card artwork |

## Temporarily host a WebP image with Pasteboard

**This is a temporary hosting workaround. A proper CDN will be implemented soon.**

[Pasteboard](https://www.pasteboard.co/) can host WebP images and provide a direct image URL:

1. Open <https://www.pasteboard.co/> and upload your WebP image.
2. Open the uploaded image, right-click it, and choose **Copy image link** (the wording may be
   **Copy image address** in some browsers).
3. Use that copied URL as `icon_url` or `banner_url`. It must be the direct HTTPS `.webp` image URL,
   not the URL of the Pasteboard page containing the image.

Set the URLs from your skill's project directory:

```bash
mpx update-manifest . \
  --icon-url "https://example.com/icon.webp" \
  --banner-url "https://example.com/banner.webp"
```

You can also edit `manifest.json` directly:

```json
{
  "icon_url": "https://example.com/icon.webp",
  "banner_url": "https://example.com/banner.webp"
}
```

Run `mpx publish .` after changing the artwork.

## Skip or remove artwork

Leave `icon_url` and `banner_url` blank when creating or editing the manifest. In interactive
`mpx update-manifest`, press Enter to skip a blank field or keep its current URL. The default
artwork is used for blank fields, so no image hosting is needed.

To remove an existing icon or banner, pass an empty value and publish again:

```bash
mpx update-manifest . --icon-url "" --banner-url ""
mpx publish .
```

The equivalent manifest values are:

```json
{
  "icon_url": "",
  "banner_url": ""
}
```
