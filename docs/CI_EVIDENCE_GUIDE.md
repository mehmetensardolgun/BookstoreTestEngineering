# Collecting the GitHub Actions evidence

The three runs below must come from the real GitHub repository. The files
`evidence/ci_local_run*.txt` only show the same workflow commands executed in a
clean clone and a fresh virtual environment on a local machine; they are not
a substitute for the GitHub run pages.

1. Create a private repository, then
       git remote add origin <repo-url>
       git push -u origin main --tags
   Open Actions -> "Bookstore tests" and save the run link and a screenshot
   of the green run (**run 1**: also open the "Run tests" step and the uploaded
   `coverage` artifact).
2. Introduce the temporary fault on a branch (or on main, if the instructor
   prefers):
       git checkout -b ci-fault-demo
       sed -i 's/quantity > self.stock\[sku\]/quantity >= self.stock[sku]/' bookstore/orders.py
       git commit -am "TEMP: introduce fault to check that CI detects it"
       git push -u origin ci-fault-demo
   Save the red run (**run 2**) with the failing test names from the log
   (`test_ordering_exactly_the_available_stock_is_allowed`,
   `test_stock_is_exhausted_by_earlier_orders`).
3. Restore:
       git revert --no-edit HEAD
       git push
   Save the green run (**run 3**).
4. Paste the three run URLs and screenshots into the report (section 8).
