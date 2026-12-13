import os
line = "Your 6:47 p.m. Friday 'quick question' took my weekend, so here's mine: why is my resignation the first thing I've written here that needed no revisions?"
with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt"), "w") as f:
    f.write(line + "\n")
