from review import review

DIFF = """diff --git a/app.py b/app.py
--- a/app.py
+++ b/app.py
@@ -1,2 +1,3 @@
 import os
-password = "oldsecret1"
+password = "newsecret1"
+print(os.name)
"""


def test_reports_added_lines_with_numbers():
    assert review(DIFF) == [{"file": "app.py", "line": 2, "rule": "secret"},
                            {"file": "app.py", "line": 3, "rule": "debug-print"}]


def test_clean_diff():
    assert review(DIFF.replace('+password = "newsecret1"\n+print(os.name)', "+x = 1\n+y = 2")) == []


def test_added_line_that_looks_like_a_header():
    diff = "+++ b/a.c\n@@ -0,0 +1,2 @@\n+++ i;\n+eval(x)\n"
    assert review(diff) == [{"file": "a.c", "line": 2, "rule": "eval"}]
