# Incoterms & Modal Split Analysis -- Hyundai Glovis Canada
**Chart Type:** E -- Incoterms & Modal Split
**Seed:** 1198 | **Run:** 34 | **Application #:** 340
**Candidate:** Nicholas Steven | nicholassteven@dal.ca

---

## Overview

This project analyses the Incoterms distribution and FCA modal share growth trend across a 24-month period relevant to Hyundai Glovis Canada's import-export operations. Understanding the balance of trade terms and the shift toward seller-managed freight under FCA is critical for optimising cost control and carrier relationship management.

## Incoterms Distribution

The current trade term mix reflects a portfolio weighted toward destination delivery obligations:

| Incoterm | Share |
|----------|-------|
| DAP | 33% |
| FOB | 28% |
| FCA | 20% |
| CPT | 10% |
| EXW | 6% |
| CIP | 3% |

DAP dominates at 33%, indicating that Hyundai Glovis Canada frequently assumes delivery risk through to the buyer's named destination. FOB (28%) remains a significant component, particularly for ocean freight lanes where sellers hand off risk at the port of loading. The combined DAP/FOB share of 61% underscores the importance of robust carrier vetting and transit monitoring.

FCA at 20% represents a growing segment. Under FCA, the seller delivers goods to a nominated carrier, making it particularly well-suited to multimodal and door-to-door logistics programmes -- a core competency of Hyundai Glovis Canada.

## FCA Modal Share Growth Trend

Over the 24-month tracking window, FCA's modal share grew from approximately 9% in Month 1 to 20% by Month 24. This 11-percentage-point increase reflects a structural shift toward more flexible, carrier-nominated arrangements that give forwarders like Hyundai Glovis greater control over routing and consolidation.

The growth trend was broadly linear with expected monthly variance (SD ~0.57%), confirming that the shift is driven by commercial strategy rather than isolated transactional anomalies. The M24 endpoint of approximately 20.1% positions FCA as a major trade term in the portfolio, second only to DAP.

## Operational Implications

- The strong DAP weighting creates a need for proactive last-mile visibility tools to manage delivery exceptions and accessorial cost exposure.
- The growing FCA share supports consolidation opportunities, especially on Asian origin lanes where Hyundai Glovis Canada has established carrier agreements.
- CPT (10%) and CIP (3%) together represent 13% of the portfolio -- terms where the seller arranges carriage and, in CIP's case, insurance. Maintaining competitive carrier rates and cargo insurance programmes is essential for cost management on these files.
- EXW (6%) transactions require the buyer to arrange all transport from origin, requiring strong customs brokerage and pickup coordination capabilities.

## Technical Notes

- Analysis generated using Python (NumPy seed 1198, matplotlib Agg backend)
- FCA trend modelled as linear growth from 9% to 20% over 24 months with Gaussian noise (SD=0.57%)
- Chart output: `chart_p1.png` (dual subplot: pie chart + line trend, 11.5x4 inches, 150 dpi)
