"""Builds the Mossa documentation site into docs/ (served by GitHub Pages).

Usage: python3 build.py
JOTFORM_FORM_ID is the support form's ID (the number in its form.jotform.com
link). Leave it empty to show a "form coming soon" notice instead.
"""
import html
import os

JOTFORM_FORM_ID = '263305992844062'
THEME_VERSION = '1.0.0'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'docs')

NAV = [
    ('index.html', 'Getting started'),
    ('sections.html', 'Sections and blocks'),
    ('skincare.html', 'Skincare features'),
    ('settings.html', 'Theme settings'),
    ('faq.html', 'FAQ'),
    ('changelog.html', 'Changelog'),
    ('support.html', 'Support'),
]

PAGES = {}


def page(slug, title, description):
    def wrap(fn):
        PAGES[slug] = (title, description, fn())
        return fn
    return wrap


def steps(*items):
    return '<ol class="steps">' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'


def table(head, rows):
    h = ''.join(f'<th scope="col">{c}</th>' for c in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="table"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def note(text, kind='tip'):
    label = {'tip': 'Tip', 'note': 'Note', 'warn': 'Important'}[kind]
    return f'<aside class="callout callout--{kind}"><strong>{label}</strong> {text}</aside>'


def path(*parts):
    return '<span class="path">' + ' <span aria-hidden="true">›</span> '.join(parts) + '</span>'


# ---------------------------------------------------------------- pages

@page('index.html', 'Getting started', 'Install Mossa, choose your look and launch your skincare store.')
def _():
    return f'''
<p class="lead">Mossa is a Shopify theme for skincare and beauty brands. It keeps things calm and clear, so customers can see what's in each product and how to use it.</p>

<div class="cards">
  <a class="card" href="skincare.html"><span class="card__title">Set up skincare features</span><span>Formula labels, ingredient glossary, key ingredients, before and after, shop by skin type and routines.</span></a>
  <a class="card" href="sections.html"><span class="card__title">Build your pages</span><span>Every section and block, and what each one is for.</span></a>
  <a class="card" href="faq.html"><span class="card__title">Common questions</span><span>Quick answers to what merchants ask most.</span></a>
</div>

<h2 id="install">Install the theme</h2>
{steps(
    'In the Shopify Theme Store, open the Mossa page and click <strong>Try theme</strong> to add it to your theme library for free, or <strong>Buy theme</strong> when you are ready.',
    f'In your Shopify admin, go to {path("Online Store", "Themes")}. Mossa appears in your theme library.',
    'Click <strong>Customize</strong> to open the theme editor. You can change everything before your customers see it.',
    'When you are happy with it, click <strong>Publish</strong>. Your previous theme stays in your library, so you can switch back at any time.',
)}
{note('Trying a theme is free. You only pay when you publish it.')}

<h2 id="first-steps">Your first hour with Mossa</h2>
<p>Work through these in order. Each one takes a few minutes.</p>
{steps(
    f'<strong>Add your logo.</strong> {path("Theme settings", "Logo")}. Upload an SVG or PNG with a transparent background and set its width.',
    f'<strong>Set your colors.</strong> {path("Theme settings", "Colors")}. Mossa uses five color schemes. Change scheme 1 first: it is used on most pages. See <a href="settings.html#colors">Colors</a>.',
    f'<strong>Pick your fonts.</strong> {path("Theme settings", "Typography")}. Choose a heading, body and label font from the Shopify font library.',
    f'<strong>Set up your menus.</strong> In your admin, go to {path("Online Store", "Navigation")}. The header uses <em>Main menu</em> and the footer uses your footer menus.',
    '<strong>Replace the homepage content.</strong> Click each section on the homepage and swap in your own images and text. Delete any section you don\'t need.',
    '<strong>Set up the skincare features</strong> so product pages show ingredients and directions. Follow <a href="skincare.html">Skincare features</a>.',
)}

<h2 id="pages">What's included</h2>
{table(['Page', 'Template', 'Notes'], [
    ['Homepage', '<code>index</code>', 'Fully built from sections. Add, remove and reorder freely.'],
    ['Product', '<code>product</code>', 'Gallery with video and 3D models, variant swatches, key ingredients, collapsible rows and recommendations.'],
    ['Collection', '<code>collection</code>', 'Filters and sorting, with an optional collection image and description.'],
    ['Ingredient glossary', '<code>page.ingredients</code>', 'Searchable list of every ingredient. See <a href="skincare.html#glossary">Ingredient glossary</a>.'],
    ['Cart', '<code>cart</code>', 'Cart page and slide-out cart drawer, with discounts and accelerated checkout.'],
    ['Search', '<code>search</code>', 'Results with filters, plus search suggestions as you type.'],
    ['Blog and article', '<code>blog</code>, <code>article</code>', 'For routines, ingredient guides and news.'],
    ['Contact', '<code>page.contact</code>', 'Contact form section.'],
    ['Other', '', 'Collections list, password page, gift card and 404 page.'],
])}

<h2 id="editor">Using the theme editor</h2>
<ul>
  <li><strong>Sections</strong> are the large building blocks of a page, such as an image banner or a product grid. Click <strong>Add section</strong> to add one.</li>
  <li><strong>Blocks</strong> are the pieces inside a section, such as a heading or a button. Drag them to reorder.</li>
  <li>Use the page selector at the top of the editor to switch between the homepage, product pages, collections and other templates.</li>
  <li>Use the device icons at the top right to check how each page looks on mobile.</li>
</ul>
'''


@page('sections.html', 'Sections and blocks', 'What every Mossa section does and how to set it up.')
def _():
    return f'''
<p class="lead">Every Mossa page is built from sections. Most sections can be added to any page, and each has its own color scheme and spacing settings.</p>
{note('Every section has <strong>Color scheme</strong>, <strong>Top padding</strong> and <strong>Bottom padding</strong> settings. They aren\'t repeated in the tables below.', 'note')}

<h2 id="header-footer">Header, footer and announcement bar</h2>
{table(['Section', 'What it does', 'Main settings'], [
    ['Announcement bar', 'A strip of rotating messages above the header, such as free shipping offers.', 'Add one <em>Announcement</em> block per message, each with optional link. Turn on autoplay to rotate them.'],
    ['Header', 'Logo, menu, search, account and cart. Becomes translucent as customers scroll.', 'Menu, customer account menu, sticky header, country and language selectors.'],
    ['Footer', 'Menus, text, newsletter signup, social links and payment icons.', 'Add <em>Menu</em> and <em>Text</em> blocks. Show newsletter, social icons, Follow on Shop, country and language selectors, payment icons and policy links.'],
])}

<h2 id="homepage">Homepage and content sections</h2>
{table(['Section', 'What it does', 'Main settings'], [
    ['Image banner', 'The large hero at the top of the homepage.', 'Image, layout (full-width split, image beside text or text over image), image height. Blocks: eyebrow, heading, text, buttons and a <a href="skincare.html#formula">formula label</a> over the image.'],
    ['Scrolling text', 'A slow-moving line of short messages, such as product promises.', 'Text blocks (with optional italic), size, speed, direction and border.'],
    ['Collection list', 'Shop by concern: a row of collections with captions.', 'One <em>Collection</em> block per collection, with title and caption. Columns and image visibility.'],
    ['Featured collection', 'A grid of products from one collection, such as bestsellers.', 'Collection, products to show, columns, swipe on mobile, view all button.'],
    ['Shop by skin type', 'Tabs that show products for each skin type.', 'See <a href="skincare.html#skin-type">Shop by skin type</a>.'],
    ['Image with text', 'An image beside text, such as an ingredient spotlight.', 'Image and image position. Without an image, it shows short text such as an ingredient symbol, with a caption. Blocks: eyebrow, heading, text, facts, button.'],
    ['Before and after', 'A slider that compares two photos.', 'See <a href="skincare.html#before-after">Before and after</a>.'],
    ['Routine', 'Numbered steps with a product each, and an add all to cart button.', 'See <a href="skincare.html#routine">Routine</a>.'],
    ['Multicolumn', 'Short columns with an icon, image or large figure, such as brand promises.', 'Column style (icon beside text, large figure on card, or card), columns. One <em>Column</em> block each with icon, image or figure, title, text and an optional link.'],
    ['Featured product', 'One product with its buy buttons, anywhere on your store.', 'Product. Blocks: text, title, price, description, variant picker, quantity, buy buttons, Custom Liquid and apps.'],
    ['Rich text', 'Centered or left-aligned text with an optional button.', 'Alignment. Blocks: eyebrow, heading, text, button.'],
    ['Blog posts', 'Recent articles from a blog.', 'Blog, number of posts, show date, view all button.'],
    ['Newsletter', 'An email signup. Signups are added to your Shopify customer list.', 'Heading and text.'],
    ['Ingredient glossary', 'A searchable list of ingredients.', 'See <a href="skincare.html#glossary">Ingredient glossary</a>.'],
    ['Contact form', 'Name, email, phone and message form. Messages go to your store\'s email.', 'Heading.'],
    ['Custom Liquid', 'Add your own code, such as an embed.', 'Liquid code.'],
    ['Apps', 'Shows app blocks from apps you\'ve installed.', 'Include page margins.'],
])}

<h2 id="product">Product page</h2>
<p>Open a product page in the theme editor and click <strong>Product information</strong>. Each part of the product details is a block, so you can reorder, hide or duplicate them.</p>
{table(['Block', 'What it does'], [
    ['Text', 'A short line of text, such as the product type or a tagline.'],
    ['Title, Price', 'Product name, and price with sale price, unit price and Shop Pay Installments.'],
    ['Ingredient labels', 'Small labels such as <em>Fragrance-free</em> or <em>Vegan</em>. Separate labels with commas, or connect a product metafield to show different labels per product.'],
    ['Description', 'The product description from your admin.'],
    ['Formula label', 'The product\'s key actives and their strengths, shown as a lab-style label. See <a href="skincare.html#formula">Formula labels</a>.'],
    ['Key ingredients', 'The product\'s star ingredients, each linked to the glossary. See <a href="skincare.html#key-ingredients">Key ingredients</a>.'],
    ['Variant picker', 'Size and shade options, shown as buttons, color swatches or a dropdown.'],
    ['Quantity, Buy buttons', 'Quantity selector, add to cart, accelerated checkout buttons, subscription options and pickup availability.'],
    ['Collapsible row', 'Expandable rows for how to use, full ingredient list, shipping and more. Content can come from text, a page or a product metafield. Empty rows are hidden.'],
    ['Complementary products', 'Products that go well with this one, from the Shopify Search & Discovery app.'],
    ['Share', 'A share link for the product.'],
    ['Custom Liquid, Apps', 'Your own code, or blocks from apps.'],
])}
<p>Section settings: <strong>Image style</strong> (portrait to fill the frame, or square to show the whole image) and <strong>Show breadcrumb</strong>.</p>
<p>Below the product information, the <strong>Related products</strong> section shows products recommended by Shopify.</p>

<h2 id="collection">Collection and search pages</h2>
<p>The <strong>Product grid</strong> section on collection pages and the <strong>Search results</strong> section both support filtering and sorting. Choose products per page and columns on desktop and mobile.</p>
{note(f'To choose which filters appear (price, availability, product type, skin type and so on), install the free <strong>Shopify Search &amp; Discovery</strong> app and go to {path("Search & Discovery", "Filters")}.')}
'''


@page('skincare.html', 'Skincare features', 'Set up formula labels, the ingredient glossary, key ingredients, before and after slider, shop by skin type and routines.')
def _():
    return f'''
<p class="lead">These features are what make Mossa a skincare theme. Most of them use Shopify's <strong>custom data</strong> (metafields and metaobjects), so you add product details once in your admin and the theme shows them everywhere.</p>

<nav class="toc" aria-label="On this page">
  <a href="#formula">Formula labels</a>
  <a href="#glossary">Ingredient glossary</a>
  <a href="#key-ingredients">Key ingredients</a>
  <a href="#rows">How to use and full ingredients</a>
  <a href="#labels">Ingredient labels</a>
  <a href="#before-after">Before and after</a>
  <a href="#skin-type">Shop by skin type</a>
  <a href="#routine">Routine</a>
</nav>

<h2 id="formula">Formula labels</h2>
<p>Mossa's signature: a label like the one on a lab bottle, listing a product's key actives and their strengths, with dotted leaders between each name and value. It appears in three places:</p>
<ul>
  <li><strong>Product pages:</strong> the <strong>Formula label</strong> block, usually under the description.</li>
  <li><strong>Product cards:</strong> a thin strip under the product name with the product type and the first line of the formula, such as <em>Niacinamide 10%</em>.</li>
  <li><strong>Homepage hero:</strong> the <strong>Formula label</strong> block in the image banner, laid over the image.</li>
</ul>

<h3>1. Create the Formula metafield</h3>
{steps(
    f'Go to {path("Settings", "Custom data", "Products")} and click <strong>Add definition</strong>.',
    'Name it <strong>Formula</strong>, with namespace and key <code>custom.formula</code>.',
    'For the type, choose <strong>Multi-line text</strong>. Turn on <strong>Storefronts</strong> access, then save.',
)}

<h3>2. Add a formula to each product</h3>
<p>Open a product in your admin. Under <strong>Metafields</strong>, fill in <strong>Formula</strong> with one line per entry, written as <em>Name: value</em>:</p>
<pre><code>Niacinamide: 10%
Zinc PCA: 1%
pH: 6.0</code></pre>
<p>The first line is the one shown on product cards, so put the star active first. Up to six lines show on product pages, and four on the hero. Lines work for tools and kits too, such as <em>Stone: Jade</em> or <em>Contents: 4 minis</em>. A line without a colon shows as a single full-width row.</p>
{note('Only list strengths you can stand behind. Customers read these numbers as a promise, and claims about concentrations may need to match your product labels and local rules.', 'warn')}

<h3>3. Show the labels</h3>
{steps(
    'In the theme editor, open a product page. In <strong>Product information</strong>, add the <strong>Formula label</strong> block (it may already be there) and drag it where you want it. You can change its heading and choose whether to show the product name.',
    f'To show formulas on product cards, go to {path("Theme settings", "Formula labels")} and check <strong>Show the first formula line on product cards</strong>.',
    'To add a label to the homepage hero, select the <strong>Image banner</strong> section and add a <strong>Formula label</strong> block. Pick a product to use its formula, or type the lines yourself. Choose where it sits on the image: bottom left, bottom right or top right. On phones it always sits at the bottom left, clear of faces in portrait photos.',
)}
{note('Using a different metafield? Type its namespace and key into <strong>Formula metafield</strong> under ' + path("Theme settings", "Formula labels") + '. Products without a formula simply don\'t show a label.', 'tip')}

<h2 id="glossary">Ingredient glossary</h2>
<p>A page that lists every ingredient you use, with a search box, category filters and an A–Z index. Each ingredient is a <strong>metaobject</strong> entry, so you can also link products to it.</p>

<h3>1. Create the Ingredient definition</h3>
{steps(
    f'In your admin, go to {path("Settings", "Custom data", "Metaobjects")} and click <strong>Add definition</strong>.',
    'Name it <strong>Ingredient</strong>. Check that the type is <code>ingredient</code>.',
    'Add these fields. Use these exact keys, so the theme can find them:' + table(['Field name', 'Key', 'Type'], [
        ['Name', '<code>name</code>', 'Single line text'],
        ['Category', '<code>category</code>', 'Single line text (for example <em>Humectant</em>, <em>Vitamin</em>, <em>Soothing</em>)'],
        ['Benefit', '<code>benefit</code>', 'Single line text: one short sentence'],
        ['Description', '<code>description</code>', 'Multi-line text or rich text'],
        ['Image', '<code>image</code>', 'File (image), optional'],
    ]),
    'Under <strong>Access options</strong>, turn on <strong>Storefronts</strong>. Without this, the glossary stays empty.',
    'Click <strong>Save</strong>.',
)}

<h3>2. Add your ingredients</h3>
<p>Go to {path("Content", "Metaobjects", "Ingredient")} and click <strong>Add entry</strong> for each ingredient. Only <em>Name</em> is required.</p>

<h3>3. Create the glossary page</h3>
{steps(
    f'Go to {path("Online Store", "Pages")} and click <strong>Add page</strong>. Call it <em>Ingredient glossary</em>.',
    'Under <strong>Theme template</strong>, choose <code>ingredients</code> and save.',
    'Open the page in the theme editor. In the <strong>Ingredient glossary</strong> section, check that <strong>Metaobject type</strong> is <code>ingredient</code>.',
    'Add the page to a menu so customers can find it.',
)}
{note('No metaobjects? You can add ingredients as <strong>Ingredient</strong> blocks in the glossary section instead. Blocks appear after any metaobject entries.')}
<p><strong>Settings:</strong> show search, show category filters, show A–Z index, show images and columns on desktop.</p>

<h2 id="key-ingredients">Key ingredients on product pages</h2>
<p>Shows up to six star ingredients on each product page, each with its benefit. Each one links to its glossary entry.</p>
{steps(
    f'Go to {path("Settings", "Custom data", "Products")} and click <strong>Add definition</strong>.',
    'Name it <strong>Key ingredients</strong>, with namespace and key <code>custom.ingredients</code>.',
    'For the type, choose <strong>Metaobject</strong>, pick <strong>Ingredient</strong>, and select <strong>List of entries</strong>. Turn on <strong>Storefronts</strong> access, then save.',
    'Open each product in your admin. Under <strong>Metafields</strong>, choose its key ingredients.',
    'In the theme editor, open a product page. In <strong>Product information</strong>, add the <strong>Key ingredients</strong> block (it may already be there).',
    'In the block, set <strong>Ingredient glossary page</strong> to your glossary page.',
)}
{note('If a product has no key ingredients, the block is hidden on that product.', 'note')}
{note('Using a different metafield? Type its namespace and key into the block\'s <strong>Product metafield</strong> setting.', 'tip')}

<h2 id="rows">How to use and full ingredient list</h2>
<p>Use <strong>Collapsible row</strong> blocks connected to product metafields, so each product shows its own directions and full INCI list.</p>
{steps(
    f'Go to {path("Settings", "Custom data", "Products")} and add two definitions: <em>How to use</em> (<code>custom.how_to_use</code>, multi-line text) and <em>Full ingredient list</em> (<code>custom.full_ingredients</code>, multi-line text).',
    'Fill them in on each product.',
    'In the theme editor, select a <strong>Collapsible row</strong> block on the product page. Next to <strong>Row content</strong>, click the <strong>Connect dynamic source</strong> icon and choose the metafield.',
)}
{note('Rows with no content are hidden automatically, so products without directions won\'t show an empty row.', 'note')}

<h2 id="labels">Ingredient labels</h2>
<p>Small labels such as <em>Fragrance-free, Vegan, Cruelty-free</em> under the product title. Type them into the <strong>Ingredient labels</strong> block, separated by commas. To show different labels per product, create a single line text product metafield (for example <code>custom.labels</code>) and connect it to the block.</p>

<h2 id="before-after">Before and after slider</h2>
<p>Compares two photos with a slider that customers drag. It works with touch, mouse and keyboard, and screen readers announce its position.</p>
{steps(
    'In the theme editor, click <strong>Add section</strong> and choose <strong>Before and after</strong>.',
    'Upload a <strong>Before image</strong> and an <strong>After image</strong>, and set their labels.',
    'Choose the image ratio (portrait, square or landscape), the starting position and the layout (text first, image first or stacked).',
    'Add a heading, text and a caption.',
)}
{note('For a clean comparison, take both photos from the same angle, distance and light, and crop them identically.')}
{note('Only show real, unretouched results, and use the caption to say how long the product was used. Misleading before and after images can break advertising rules in many countries. You can also use this section for texture shots, packaging or anything else worth comparing.', 'warn')}

<h2 id="skin-type">Shop by skin type</h2>
<p>Tabs, one per skin type, that each show products from a collection. Customers switch tabs with a click or the arrow keys.</p>
{steps(
    'Create one collection per skin type. The easiest way: tag products (for example <em>Dry skin</em>), then create automated collections with the condition <em>Product tag is equal to Dry skin</em>.',
    'In the theme editor, add the <strong>Shop by skin type</strong> section.',
    'Add one <strong>Skin type</strong> block per tab. For each, set the label, a short description, the collection and the link label.',
    'Choose how many products to show per tab (2 to 4).',
)}

<h2 id="routine">Routine</h2>
<p>Shows a routine as numbered steps, such as cleanse, treat and protect, with one product per step. The <strong>Add all to cart</strong> button adds every step in one click.</p>
{steps(
    'Add the <strong>Routine</strong> section.',
    'Add one <strong>Step</strong> block per step. Choose the product and give the step a name and short text.',
    'Turn <strong>Show add all to cart button</strong> on or off, and set the text beside it.',
)}
{note('Add all to cart skips sold-out products. For products with options, such as size, it adds the first available option. Customers can open any step to choose a different one.', 'note')}
'''


@page('settings.html', 'Theme settings', 'Logo, colors, typography, layout, animations and other theme-wide settings.')
def _():
    return f'''
<p class="lead">Theme settings apply across your whole store. In the theme editor, click the gear icon labeled <strong>Theme settings</strong>.</p>

<h2 id="logo">Logo</h2>
<p>Upload your logo and set its width. Add a <strong>favicon</strong>, the small icon in browser tabs: use a square image, at least 32 × 32px. Without a logo, your store name is shown in the header font.</p>

<h2 id="colors">Colors</h2>
<p>Mossa has five <strong>color schemes</strong>. Each one sets a background, text, muted text, accent, surface, border, button and badge color. Every section has a <strong>Color scheme</strong> setting, so changing a scheme updates every section that uses it.</p>
{table(['Scheme', 'Used by default for'], [
    ['Scheme 1', 'Page background, header, most sections'],
    ['Scheme 2', 'White sections, such as bestsellers'],
    ['Scheme 3', 'Deep green feature sections'],
    ['Scheme 4', 'Dark sections'],
    ['Scheme 5', 'Newsletter and highlights'],
])}
<p><strong>Tints 1 to 4</strong> are soft colors shown behind product images on cards, which is useful for photos with transparent or white backgrounds. Cards cycle through the four tints. Turn them on under <strong>Product cards › Show tinted image backgrounds</strong>.</p>
{note('Keep enough contrast between text and background colors so everyone can read your store. Aim for a contrast ratio of at least 4.5:1.')}

<h2 id="typography">Typography</h2>
<p>Choose separate fonts for headings, body text and labels (the small uppercase text above headings, on badges and in formula labels). Headings and body text each have a size scale. Turn off <strong>Use uppercase labels</strong> for sentence case labels. Fonts come from the Shopify font library and load quickly.</p>
<p>By default, headings and body text use Instrument Sans and labels use IBM Plex Mono. The monospace label font gives formula labels their precise, lab-sheet look.</p>

<h2 id="formula-labels">Formula labels</h2>
{table(['Setting', 'What it does'], [
    ['Formula metafield', 'The product metafield that holds each formula, as namespace and key. Default: <code>custom.formula</code>. See <a href="skincare.html#formula">Formula labels</a>.'],
    ['Show the first formula line on product cards', 'Adds a strip under each product card with the product type and the formula\'s first line.'],
    ['Number section headings', 'Adds a fine rule and an index number, such as (01), above each section heading.'],
])}

<h2 id="layout">Layout</h2>
<ul>
  <li><strong>Page width:</strong> the widest your content gets, from 1000 to 1600px.</li>
  <li><strong>Space between sections:</strong> vertical spacing on every page.</li>
  <li><strong>Button and badge shape</strong> and <strong>Image corner radius</strong>.</li>
</ul>

<h2 id="animations">Animations</h2>
{table(['Setting', 'What it does'], [
    ['Reveal sections on scroll', 'Text rises and images unveil as they scroll into view.'],
    ['Hover effects', 'Zooms images, fills buttons and shows quick add on product images on devices with a mouse.'],
    ['Parallax images', 'Large images move slightly slower than the page.'],
    ['Page transitions', 'Pages fade into each other, in browsers that support it.'],
])}
{note('Customers who turn on reduced motion on their device never see these animations, whatever your settings.', 'note')}

<h2 id="cards">Product cards</h2>
<p>Product cards appear in collections, search, recommendations and featured collections. Choose the image ratio, tinted image backgrounds, second image on hover, product type, vendor and the <strong>quick add</strong> button. The product type shows in the strip under the product name, together with the first formula line when <a href="#formula-labels">formula labels</a> are on. Quick add adds products with one option straight to the cart; for products with options it links to the product page.</p>

<h2 id="cart">Cart</h2>
<ul>
  <li><strong>Cart type:</strong> a slide-out drawer, or the cart page.</li>
  <li><strong>Show cart note:</strong> lets customers add a note to their order.</li>
  <li><strong>Collection for empty cart:</strong> products to suggest when the cart is empty.</li>
</ul>

<h2 id="other">Currency, search and social media</h2>
<ul>
  <li><strong>Show currency codes</strong>, useful if you sell in several currencies.</li>
  <li><strong>Search suggestions</strong> show products, collections and pages as customers type.</li>
  <li><strong>Social media</strong>: add links to your profiles. Icons appear in the footer.</li>
</ul>
'''


FAQ = [
    ('Setup', [
        ('How do I change the homepage?', 'Open the theme editor, then click any section on the homepage to edit it. Use <strong>Add section</strong> to add new ones, drag sections to reorder them, or click the eye icon to hide one.'),
        ('Can I try Mossa before buying?', 'Yes. Click <strong>Try theme</strong> in the Theme Store. You can customize it fully, and you only pay when you publish it.'),
        ('Where do I edit the menus?', 'In your admin, go to <strong>Online Store › Navigation</strong>. The header uses <em>Main menu</em> by default. You can choose a different menu in the Header section.'),
        ('How do I add filters to collection pages?', 'Install the free Shopify Search &amp; Discovery app and choose your filters there. Filters show on collection and search pages automatically.'),
        ('How do I turn off animations?', 'Go to <strong>Theme settings › Animations</strong> and turn off any group you don\'t want.'),
    ]),
    ('Skincare features', [
        ('My ingredient glossary is empty. What should I check?', 'Check three things: the Ingredient metaobject definition has <strong>Storefronts</strong> access turned on; you\'ve added at least one entry; and the section\'s <strong>Metaobject type</strong> matches your definition\'s type (usually <code>ingredient</code>).'),
        ('Key ingredients don\'t show on a product.', 'The block hides when the product has no ingredients. Check that the product\'s <em>Key ingredients</em> metafield is filled in, that the metafield has Storefronts access, and that the block\'s <strong>Product metafield</strong> setting matches its namespace and key (for example <code>custom.ingredients</code>).'),
        ('A formula label doesn\'t show on a product.', 'The label hides when the product has no formula. Check that the product\'s <em>Formula</em> metafield is filled in, that the metafield has Storefronts access, and that <strong>Formula metafield</strong> in Theme settings › Formula labels matches its namespace and key (for example <code>custom.formula</code>).'),
        ('Can I use the glossary without metaobjects?', 'Yes. Add <strong>Ingredient</strong> blocks to the glossary section. You won\'t be able to link products to them, though.'),
        ('How do I show different directions on each product?', 'Create a <em>How to use</em> product metafield, then connect it to a Collapsible row block. See <a href="skincare.html#rows">How to use and full ingredients</a>.'),
        ('What photos work best for the before and after slider?', 'Two photos with the same framing, angle and light, cropped to the same size. Only show real results.'),
    ]),
    ('Store and checkout', [
        ('Does Mossa support Shop Pay, Apple Pay and Google Pay?', 'Yes. Accelerated checkout buttons appear on product pages and in the cart when those payment methods are turned on in your Shopify payments settings.'),
        ('Does it work with subscriptions?', 'Yes. Subscription options from subscription apps appear on product pages and in the cart.'),
        ('Can I sell in several languages and currencies?', 'Yes. Mossa includes country and language selectors. Set up your markets and languages in your Shopify admin, and use the Translate &amp; Adapt app to translate content.'),
        ('Will apps work with Mossa?', 'Mossa is an Online Store 2.0 theme, so apps that add app blocks or app embeds work with it. Add app blocks on product pages, in the footer, or with the Apps section.'),
    ]),
    ('Updates and support', [
        ('How do I update Mossa?', 'When a new version is out, Shopify shows an update notice in <strong>Online Store › Themes</strong>. Updating adds a new copy of the theme with your settings and content carried over, so you can check it before publishing. Code edits you made yourself aren\'t carried over.'),
        ('What does support cover?', 'Help with Mossa\'s features and settings, and fixes for bugs in the theme. It doesn\'t cover custom code changes, third-party apps or general store setup.'),
        ('How quickly will I hear back?', 'Within 2 business days. Include your store URL and screenshots to help us answer faster.'),
    ]),
]


@page('faq.html', 'FAQ', 'Answers to common questions about the Mossa Shopify theme.')
def _():
    out = ['<p class="lead">Can\'t find your answer? <a href="support.html">Contact support</a>.</p>']
    for group, items in FAQ:
        out.append(f'<h2>{group}</h2>')
        for q, a in items:
            out.append(f'<details class="faq"><summary>{q}</summary><div class="faq__answer"><p>{a}</p></div></details>')
    return '\n'.join(out)


@page('changelog.html', 'Changelog', 'What changed in each version of Mossa.')
def _():
    return f'''
<h2 id="v1-0-0">1.0.0 <span class="muted">· First release</span></h2>
<ul>
  <li>Calm, modern design with Instrument Sans, IBM Plex Mono labels, square buttons, a split hero, numbered section headings and a scrolling text section.</li>
  <li>Formula labels: a lab-style label with each product's key actives and strengths, on product pages, product cards and the homepage hero.</li>
  <li>Skincare features: ingredient glossary from metaobjects, key ingredients on product pages, a before and after slider, shop by skin type tabs and a routine builder.</li>
  <li>Scroll reveals, parallax, hover effects and page transitions, each with a setting to turn it off.</li>
  <li>Filtering, predictive search, cart drawer, accelerated checkout, subscriptions, gift cards, pickup availability, and country and language selectors.</li>
</ul>
'''


@page('support.html', 'Support', 'Get help with the Mossa Shopify theme.')
def _():
    if JOTFORM_FORM_ID:
        fid = JOTFORM_FORM_ID
        form = (f'<iframe id="JotFormIFrame-{fid}" title="Mossa support request" allow="fullscreen" '
                f'src="https://form.jotform.com/{fid}" class="support-form" scrolling="no"></iframe>'
                '<script src="https://cdn.jotfor.ms/s/umd/latest/for-form-embed-handler.js"></script>'
                f'<script>window.jotformEmbedHandler("iframe[id=\'JotFormIFrame-{fid}\']", "https://form.jotform.com/")</script>'
                f'<p class="muted small">Form not loading? <a href="https://form.jotform.com/{fid}">Open it in a new page</a>.</p>')
    else:
        form = note('The support form is being set up and will be here shortly.', 'note')
    return f'''
<p class="lead">We're happy to help with Mossa. We reply within <strong>2 business days</strong>, Monday to Friday.</p>

<h2 id="before">Before you contact us</h2>
<ul>
  <li>Check the <a href="faq.html">FAQ</a> and the <a href="skincare.html">skincare features guide</a>. Most setup questions are answered there.</li>
  <li>Make sure you're on the latest version of Mossa (see <a href="changelog.html">Changelog</a>).</li>
  <li>If something looks broken, try turning off recently installed apps to see whether one of them is the cause.</li>
</ul>

<h2 id="covered">What support covers</h2>
<div class="two-col">
  <div>
    <h3>We can help with</h3>
    <ul>
      <li>Setting up Mossa's sections, blocks and settings</li>
      <li>The skincare features: glossary, key ingredients, metafields</li>
      <li>Bugs in the theme</li>
    </ul>
  </div>
  <div>
    <h3>We can't help with</h3>
    <ul>
      <li>Custom code changes or new features</li>
      <li>Third-party apps and their settings</li>
      <li>Shopify admin, payments, shipping or domains: <a href="https://help.shopify.com">Shopify Help Center</a></li>
    </ul>
  </div>
</div>

<h2 id="form">Send a support request</h2>
<p>Include your store URL, what you expected to happen, what happened instead, and a screenshot or screen recording if you can. If we need to look inside your store, we'll send a collaborator access request through Shopify.</p>
{form}
'''


# ---------------------------------------------------------------- layout

CSS = r'''
:root{--bg:#EEF0EC;--surface:#fff;--text:#1C211E;--muted:#4A524D;--accent:#3E5A47;--border:#C9CFC7;--peach:#F2C9A8;--radius:4px;--max:72rem}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-padding-top:6rem}
body{margin:0;background:var(--bg);color:var(--text);font:400 17px/1.65 "Instrument Sans",system-ui,-apple-system,"Segoe UI",sans-serif}
a{color:var(--accent);text-underline-offset:.2em}
a:hover{color:var(--text)}
:focus-visible{outline:2px solid var(--text);outline-offset:2px}
.skip{position:absolute;left:-999px}.skip:focus{left:1rem;top:1rem;background:var(--surface);padding:.5rem 1rem;z-index:10}
.topbar{position:sticky;top:0;z-index:5;background:rgba(238,240,236,.9);backdrop-filter:blur(12px);border-bottom:1px solid var(--border)}
.topbar__inner{max-width:var(--max);margin:0 auto;padding:1rem 1.5rem;display:flex;align-items:center;gap:1rem;justify-content:space-between}
.brand{font-size:1.6rem;font-weight:400;letter-spacing:-.02em;color:var(--text);text-decoration:none}
.brand span{color:var(--muted);font-size:.85rem;margin-left:.5rem;letter-spacing:.06em;text-transform:uppercase}
.topbar a.cta{border:1px solid var(--text);padding:.45rem 1rem;color:var(--text);text-decoration:none;font-weight:500;font-size:.9rem}
.topbar a.cta:hover{background:var(--text);color:var(--bg)}
.layout{max-width:var(--max);margin:0 auto;padding:2.5rem 1.5rem 5rem;display:grid;gap:3rem}
@media(min-width:900px){.layout{grid-template-columns:14rem minmax(0,1fr)}}
.sidenav ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:.25rem .5rem}
@media(min-width:900px){.sidenav{position:sticky;top:6rem;align-self:start}.sidenav ul{flex-direction:column;gap:.1rem}}
.sidenav a{display:block;padding:.35rem .6rem;border-radius:var(--radius);color:var(--muted);text-decoration:none;font-weight:500}
.sidenav a:hover{color:var(--text);background:rgba(28,33,30,.05)}
.sidenav a[aria-current=page]{color:var(--text);background:var(--surface)}
main{min-width:0;max-width:46rem}
.eyebrow{font-size:.8rem;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);font-weight:500;margin:0 0 .5rem}
h1{font-weight:400;font-size:clamp(2.4rem,5vw,3.4rem);line-height:1.05;letter-spacing:-.03em;margin:0 0 1.25rem}
h2{font-weight:500;font-size:1.6rem;letter-spacing:-.015em;line-height:1.2;margin:3rem 0 1rem;padding-top:1.5rem;border-top:1px solid var(--border)}
h3{font-weight:500;font-size:1.15rem;margin:2rem 0 .5rem}
.lead{font-size:1.2rem;color:var(--muted);margin:0 0 2rem}
.muted{color:var(--muted);font-weight:400}.small{font-size:.9rem}
code{font:500 .88em ui-monospace,SFMono-Regular,Menlo,monospace;background:rgba(62,90,71,.1);padding:.1em .35em;border-radius:3px}
pre{margin:0 0 1.2em;padding:1em 1.2em;background:rgba(62,90,71,.07);border:1px solid rgba(62,90,71,.18);border-radius:6px;overflow-x:auto;line-height:1.7}
pre code{background:none;padding:0;font-size:.92em}
.path{font-weight:500}
@media(min-width:640px){.path{white-space:nowrap}}
.cards{display:grid;gap:1rem;margin:0 0 1rem}
@media(min-width:640px){.cards{grid-template-columns:repeat(3,1fr)}}
.card{display:flex;flex-direction:column;gap:.4rem;padding:1.25rem;background:var(--surface);border:1px solid var(--border);border-radius:var(--radius);color:var(--muted);text-decoration:none;font-size:.95rem;transition:border-color .2s,transform .2s}
.card:hover{border-color:var(--text);color:var(--muted);transform:translateY(-2px)}
.card__title{color:var(--text);font-weight:500;font-size:1.05rem}
.steps{counter-reset:s;list-style:none;padding:0;margin:1rem 0 1.5rem}
.steps>li{counter-increment:s;position:relative;padding:0 0 1rem 2.75rem}
.steps>li::before{content:counter(s);position:absolute;left:0;top:-.05rem;width:1.8rem;height:1.8rem;border-radius:50%;background:var(--accent);color:#fff;font-size:.85rem;font-weight:500;display:grid;place-items:center}
.callout{display:block;margin:1rem 0 1.5rem;padding:1rem 1.25rem;border-radius:var(--radius);background:var(--surface);border-left:3px solid var(--accent)}
.callout--note{border-left-color:var(--muted)}
.callout--warn{border-left-color:#B5583B;background:#FBF1EC}
.callout strong:first-child{margin-right:.35rem}
.table{overflow-x:auto;margin:1rem 0 1.5rem;border:1px solid var(--border);border-radius:var(--radius);background:var(--surface)}
table{border-collapse:collapse;width:100%;font-size:.95rem}
th,td{text-align:left;vertical-align:top;padding:.7rem .9rem;border-bottom:1px solid var(--border)}
th{font-weight:500;background:rgba(62,90,71,.06)}
tr:last-child td{border-bottom:0}
td:first-child{font-weight:500;white-space:nowrap}
.toc{display:flex;flex-wrap:wrap;gap:.5rem;margin:0 0 1rem}
.toc a{padding:.35rem .8rem;border:1px solid var(--border);border-radius:999px;text-decoration:none;color:var(--text);font-size:.9rem;background:var(--surface)}
.toc a:hover{border-color:var(--text)}
.faq{border-bottom:1px solid var(--border)}
.faq summary{cursor:pointer;padding:1rem 2rem 1rem 0;font-weight:500;list-style:none;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";position:absolute;right:.25rem;top:.85rem;font-size:1.3rem;color:var(--muted)}
.faq[open] summary::after{content:"–"}
.faq__answer p{margin:0 0 1rem;color:var(--muted)}
.two-col{display:grid;gap:0 2rem}
@media(min-width:640px){.two-col{grid-template-columns:1fr 1fr}}
.two-col h3{margin-top:.5rem}
footer{border-top:1px solid var(--border);color:var(--muted);font-size:.9rem}
footer .inner{max-width:var(--max);margin:0 auto;padding:2rem 1.5rem;display:flex;flex-wrap:wrap;gap:1rem;justify-content:space-between}
iframe{border:0}
.support-form{display:block;width:100%;min-height:1100px;margin:1rem 0;border-radius:var(--radius);background:#fff}
'''


def render(slug, title, description, body):
    nav = ''.join(
        f'<li><a href="{s}"{" aria-current=\"page\"" if s == slug else ""}>{t}</a></li>' for s, t in NAV)
    page_title = 'Mossa theme documentation' if slug == 'index.html' else f'{title} · Mossa theme documentation'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(page_title)}</title>
<meta name="description" content="{html.escape(description)}">
<meta name="author" content="Webspark Studio">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%233E5A47'/%3E%3Ctext x='16' y='22' font-family='sans-serif' font-size='18' fill='%23EEF0EC' text-anchor='middle'%3EM%3C/text%3E%3C/svg%3E">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header class="topbar"><div class="topbar__inner">
  <a class="brand" href="index.html">Mossa.<span>Docs</span></a>
  <a class="cta" href="support.html">Get support</a>
</div></header>
<div class="layout">
  <nav class="sidenav" aria-label="Documentation"><ul>{nav}</ul></nav>
  <main id="content">
    <p class="eyebrow">Mossa {THEME_VERSION}</p>
    <h1>{title}</h1>
    {body}
  </main>
</div>
<footer><div class="inner"><span>Mossa, a Shopify theme for skincare brands, by Webspark Studio.</span><a href="support.html">Contact support</a></div></footer>
</body>
</html>
'''


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for slug, (title, description, body) in PAGES.items():
        open(os.path.join(OUT, slug), 'w').write(render(slug, title, description, body))
    open(os.path.join(OUT, 'style.css'), 'w').write(CSS.strip() + '\n')
    open(os.path.join(OUT, '.nojekyll'), 'w').write('')
    print('built', len(PAGES), 'pages into', OUT)
