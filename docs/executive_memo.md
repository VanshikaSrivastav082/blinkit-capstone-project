# Executive memo

**To:** Regional Operations Director  
**From:** Operations Analytics  
**Date:** 21 December 2026  
**Subject:** Prioritising the 10-minute delivery SLA investigation

## Problem
The four-week synthetic sample shows a material gap hidden by the overall average: 77.9025% of 8,734 cleaned orders met the inclusive 10-minute SLA. The decision is where to focus three operational improvement tests across Mumbai and Bengaluru.

## Challenge
The raw extract contained 9,060 rows; 60 exact duplicates were removed and 266 blank delivery times were excluded. The weakest cells are Andheri–Evening (8.2627%, 472 orders), Koramangala–Evening (30.5785%, 484) and Whitefield–Lunch (51.4986%, 367). The bottleneck test is selected after observing the weakest cells, so its p-value is not confirmatory. Regression is observational; cause unknown.

## Resolution
The pure modelled opportunity ranking is shorter radius by 0.5 km (9,028.5037 minutes), evening-peak capacity (7,017.7456) and produce picking (2,960.5123). I recommend piloting evening rider capacity first in the two weakest evening clusters because it is targeted and reversible, then testing radius and produce interventions separately. These estimates are not guaranteed or additive. Andheri's +0.9345-minute mean residual shows the model underpredicts that cluster, and further dispatch/queue data could change priorities.

**Next step:** Regional Operations Director to appoint Mumbai and Bengaluru City Operations Managers to design a four-week randomised store-evening-shift pilot, with a pre-registered on-time-rate metric and control/treatment allocation, by **5 January 2027**. Scale only after the test result and operational costs are reviewed.
