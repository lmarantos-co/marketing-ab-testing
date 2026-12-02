# Data dictionary

One row per synthetic `visitor_id`; `variant` is Control or Treatment; `device` and `channel` are fictional context labels; `converted` is a binary purchase outcome; `revenue_eur` is zero for nonconversions and a positive simulated order value for conversions.

Generated with NumPy random seed 33, fixed 1,600 visitors per arm; completely fictional, not a live experiment.