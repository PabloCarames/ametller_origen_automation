# TODO: Fix pytest iOS collection error - By.IOS_PREDICATE

## Plan Summary
Fix AttributeError in locators/ios/login_locators.py by using AppiumBy.IOS_PREDICATE.

## Steps
- [ ] 1. Create this TODO.md (current step)
- [x] 2. Edit locators/ios/login_locators.py 
  - Add `from appium.webdriver.common.appiumby import AppiumBy`
  - Replace `By.IOS_PREDICATE` with `AppiumBy.IOS_PREDICATE` for EMAIL_INPUT, PASSWORD_INPUT, LOGIN_BUTTON
- [x] 3. Update TODO.md: Mark step 2 done, run `pytest tests/ios/ -v` to verify
  - Collection fixed, now 25 tests collect. Next errors: driver_factory deprecated arg, missing driver fixture in test_home_ios.py, empty home_locators.py
- [ ] 4. Fix pytest mark warnings (add to pytest.ini): `markers =\n    home: tests for home page`
- [ ] 5. Check empty locators/ios/home_locators.py if test_home_ios fails
- [ ] 6. attempt_completion

**Next**: Step 2 after confirmation.
