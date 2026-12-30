# Cloud Lab 8 Submission — Cost Estimation


- **Student name: Heng Oulng**
- **Student ID: e20221390**
- **Date completed: 29/12/2026**
- **Public estimate link:** <[This is my estimate cost](https://calculator.aws/#/estimate?id=1db8ba5f2858251c97440e62d346630890ffc9eb)>
  
- **CSV export:** [estimate.csv](estimate.csv)

---

## 1. Services added

![My Estimate with three services](images/01-services-added.png)

## 2. Load balancer configuration

![Elastic Load Balancing configuration](images/02-load-balancer.png)

## 3. EC2 configuration

![EC2 configuration](images/03-ec2.png)

## 4. Cost summary

![Estimate summary](images/04-summary.png)

| Service | Monthly cost (USD) | 12-month cost (USD) |
|---|---:|---:|
| Elastic Load Balancing |51.47 |617.64 |
| Amazon EC2 | 23.30|279.6|
| Amazon RDS for MySQL |285.07 | 3,420.84|
| **Total** |359.84|4,318.08 |

## 5. CSV export

![CSV export](images/05-csv-export.png)

## 6. Shared link

![Share dialog](images/06-share-link.png)

---

## Questions

1. Which service costs the most in your estimate? Give one reason from its configuration.

    **Amazon RDS for MySQL** (`Database`) costs the most in this estimate. The main reason is that it is configured with a **Multi-AZ** deployment (`db.m6g.large` with **100 GB** of `gp2` storage), which provisions and maintains a full synchronous standby copy in a second Availability Zone—effectively **doubling both the database compute and storage costs** compared to a single instance.

2. Change the RDS deployment from **Multi-AZ** to **Single-AZ** (do not save it in your shared estimate). How does the RDS cost change, and what do you lose by choosing Single-AZ?

    - **Cost change:** Switching from **Multi-AZ** to **Single-AZ** cuts the RDS cost roughly **in half** (about a 50% reduction on both instance hours and storage), because AWS only runs one database instance and one storage volume instead of maintaining a standby replica.
   - **What you lose:** You lose **high availability, data redundancy across Availability Zones, and automatic failover**. If your single Availability Zone experiences an outage, hardware failure, or scheduled maintenance, your database will go offline and experience downtime until it is manually recovered or restored from backups.

3. The EC2 workload uses **Daily spike traffic** (1 instance, 2 at peak). Why is this cheaper than running 2 instances all the time?

     With **On-Demand** pricing, AWS bills strictly for the hours your instances actually run. By running **1 baseline instance** during normal/off-peak hours and scaling up to **2 instances only during weekday peak traffic** (Monday–Friday), you avoid paying for an idle second instance during nights and weekends when the extra capacity is not needed.

4. Why is it useful to estimate the cost of an architecture **before** deploying it?

   Estimating costs before deployment helps prevent unexpected monthly bills ("bill shock"), lets you **compare architectural trade-offs** (such as Multi-AZ vs. Single-AZ or different instance sizes) without spending real money, and ensures your cloud design stays within your project's budget before provisioning live resources.

