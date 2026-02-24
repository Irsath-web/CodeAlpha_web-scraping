import os
import sys
import logging
from datetime import datetime

# ── ensure project root is on path ───────────────────────────
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.settings  import START_URL, MAX_PAGES, LOG_PATH
from src.scraper      import BookScraper
from src.parser       import BookParser
from src.cleaner      import BookCleaner
from src.exporter     import BookExporter


# ── Logging setup ────────────────────────────────────────────
def setup_logging():
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s  [%(levelname)s]  %(name)s — %(message)s",
        handlers=[
            logging.FileHandler(LOG_PATH),
            logging.StreamHandler(sys.stdout),
        ],
    )

# ── Pipeline ─────────────────────────────────────────────────
def run_pipeline():
    setup_logging()
    logger = logging.getLogger("main")

    start_time = datetime.now()
    logger.info("=" * 55)
    logger.info("  WEB SCRAPING PIPELINE STARTED")
    logger.info(f"  Target  : {START_URL}")
    logger.info(f"  Pages   : {MAX_PAGES}")
    logger.info("=" * 55)

    scraper  = BookScraper()
    parser   = BookParser()
    cleaner  = BookCleaner()
    exporter = BookExporter()

    try:
        # ── STEP 1: Scrape ───────────────────────────────────
        logger.info("\n[STEP 1] Fetching pages...")
        pages = scraper.scrape_all_pages(START_URL, MAX_PAGES)

        if not pages:
            logger.error("No pages fetched. Exiting.")
            return

        # ── STEP 2: Parse ────────────────────────────────────
        logger.info("\n[STEP 2] Parsing HTML...")
        raw_books = parser.parse_all_pages(pages)

        if not raw_books:
            logger.error("No books parsed. Exiting.")
            return

        # ── STEP 3: Save raw data ────────────────────────────
        logger.info("\n[STEP 3] Saving raw data...")
        exporter.save_raw_csv(raw_books)

        # ── STEP 4: Clean ────────────────────────────────────
        logger.info("\n[STEP 4] Cleaning data...")
        df = cleaner.clean(raw_books)

        # ── STEP 5: Export ───────────────────────────────────
        logger.info("\n[STEP 5] Exporting cleaned data...")
        exporter.save_clean_csv(df)
        exporter.save_excel(df)

        # ── STEP 6: Report ───────────────────────────────────
        logger.info("\n[STEP 6] Generating report & charts...")
        stats = cleaner.summary(df)
        exporter.save_report(stats)
        exporter.save_charts(df)

        # ── Done ─────────────────────────────────────────────
        elapsed = (datetime.now() - start_time).seconds
        logger.info("\n" + "=" * 55)
        logger.info("  PIPELINE COMPLETE ✅")
        logger.info(f"  Books scraped : {stats['total_books']}")
        logger.info(f"  Avg price     : £{stats['avg_price']}")
        logger.info(f"  Avg rating    : {stats['avg_rating']} / 5")
        logger.info(f"  Time taken    : {elapsed}s")
        logger.info("=" * 55)

        print("\n📁 Output files:")
        print("   data/raw/books_raw.csv")
        print("   data/processed/books_cleaned.csv")
        print("   data/processed/books_cleaned.xlsx")
        print("   output/reports/summary_report.txt")
        print("   output/charts/price_distribution.png")
        print("   output/charts/ratings_chart.png")
        print("   output/charts/price_vs_rating.png")
        print("   logs/scraper.log")

    except KeyboardInterrupt:
        logger.warning("Scraping interrupted by user.")
    finally:
        scraper.close()


if __name__ == "__main__":
    run_pipeline()
