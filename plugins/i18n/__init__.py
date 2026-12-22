"""Split the site into English and Chinese editions.

English stays on the existing URLs. Chinese listings live under ``/zh/``.
Articles keep their current addresses; a post's ``Lang`` decides which
edition it belongs to. A Chinese slug ending in ``-cn`` is treated as the
translation of the English slug without that suffix.

The English generator then lists only English articles. This plugin writes
the Chinese index, category pages, tag pages and Atom feed.
"""

from collections import defaultdict

from pelican import signals
from pelican.utils import order_content

ZH_PREFIX = "zh"


UI = {
    "en": {
        "blog": "Blog",
        "about": "About",
        "projects": "Projects ↗\uFE0E",
        "category": "Category",
        "tag": "Tag",
        "author": "Author",
        "date": "Date",
        "tags": "Tags",
        "newer": "← Newer",
        "older": "Older →",
        "pagination": "Pagination",
        "empty": "Nothing here yet. Check back soon.",
        "feed": "Atom Feed",
        "not_found_title": "Page not found",
        "not_found": "The page you requested could not be found.",
        "switch_label": "Language",
    },
    "zh": {
        "blog": "博客",
        "about": "关于",
        "projects": "项目 ↗\uFE0E",
        "category": "分类",
        "tag": "标签",
        "author": "作者",
        "date": "日期",
        "tags": "标签",
        "newer": "← 较新",
        "older": "较旧 →",
        "pagination": "分页",
        "empty": "这里还没有文章。",
        "feed": "Atom 订阅",
        "not_found_title": "页面不存在",
        "not_found": "找不到你要打开的页面。",
        "switch_label": "语言",
    },
}


def _pair_key(article):
    slug = article.slug
    if article.lang == "zh" and slug.endswith("-cn"):
        return slug[:-3]
    return slug


def _zh_articles(generator):
    articles = [
        article
        for article in list(generator.articles) + list(generator.translations)
        if article.lang == "zh"
    ]
    return order_content(articles, generator.settings["ARTICLE_ORDER_BY"])


def split_languages(generator):
    """Keep Chinese articles off the English index, including Chinese-only posts."""
    seen = []
    for article in list(generator.articles) + list(generator.translations):
        if article not in seen:
            seen.append(article)
    english = [article for article in seen if article.lang != "zh"]
    chinese = [article for article in seen if article.lang == "zh"]
    generator.articles = english
    generator.translations = chinese

    by_key = defaultdict(list)
    for article in seen:
        by_key[_pair_key(article)].append(article)
        article.counterpart = None
    for group in by_key.values():
        langs = {article.lang: article for article in group}
        if "en" in langs and "zh" in langs:
            langs["en"].counterpart = langs["zh"]
            langs["zh"].counterpart = langs["en"]

    generator.context["UI"] = UI
    generator.context["SITESUBTITLE_ZH"] = generator.settings.get(
        "SITESUBTITLE_ZH", generator.settings.get("SITESUBTITLE", "")
    )
    generator.context["ZH_CATEGORY_SLUGS"] = sorted(
        {article.category.slug for article in chinese}
    )
    generator.context["ZH_TAG_SLUGS"] = sorted(
        {tag.slug for article in chinese for tag in getattr(article, "tags", [])}
    )


def _taxonomy(articles, attr):
    grouped = defaultdict(list)
    for article in articles:
        values = getattr(article, attr, None)
        if not values:
            continue
        if attr == "category":
            grouped[values].append(article)
        else:
            for value in values:
                grouped[value].append(article)
    return grouped


def write_chinese_site(generator, writer):
    settings = generator.settings
    zh_articles = _zh_articles(generator)
    relative = settings.get("RELATIVE_URLS", False)
    subtitle = settings.get("SITESUBTITLE_ZH", settings.get("SITESUBTITLE", ""))
    context = generator.context
    shared = {
        "CURRENT_LANG": "zh",
        "SITESUBTITLE": subtitle,
        "OG_DEFAULT_IMAGE": context.get("OG_DEFAULT_IMAGE_ZH", context.get("OG_DEFAULT_IMAGE")),
        "FEED_ALL_ATOM": "feed/zh_atom.xml",
    }

    writer.write_file(
        f"{ZH_PREFIX}/index.html",
        generator.get_template("index"),
        context,
        relative_urls=relative,
        template_name="index",
        url=f"{ZH_PREFIX}/",
        articles=zh_articles,
        blog=True,
        **shared,
    )

    category_template = generator.get_template("category")
    for category, articles in _taxonomy(zh_articles, "category").items():
        writer.write_file(
            f"{ZH_PREFIX}/category/{category.slug}.html",
            category_template,
            context,
            relative_urls=relative,
            template_name="category",
            url=f"{ZH_PREFIX}/category/{category.slug}.html",
            articles=articles,
            category=category,
            blog=True,
            **shared,
        )

    tag_template = generator.get_template("tag")
    for tag, articles in _taxonomy(zh_articles, "tags").items():
        writer.write_file(
            f"{ZH_PREFIX}/tag/{tag.slug}.html",
            tag_template,
            context,
            relative_urls=relative,
            template_name="tag",
            url=f"{ZH_PREFIX}/tag/{tag.slug}.html",
            articles=articles,
            tag=tag,
            blog=True,
            **shared,
        )

    english_articles = order_content(
        [article for article in generator.articles if article.lang != "zh"],
        settings["ARTICLE_ORDER_BY"],
    )
    if settings.get("FEED_ALL_ATOM"):
        writer.write_feed(
            english_articles,
            context,
            settings["FEED_ALL_ATOM"],
            settings.get("FEED_ALL_ATOM_URL", settings["FEED_ALL_ATOM"]),
            override_output=True,
        )
    zh_context = context.copy()
    zh_context["SITESUBTITLE"] = subtitle
    writer.write_feed(
        zh_articles,
        zh_context,
        "feed/zh_atom.xml",
        "feed/zh_atom.xml",
        override_output=True,
    )


def register():
    signals.article_generator_pretaxonomy.connect(split_languages)
    signals.article_writer_finalized.connect(write_chinese_site)
