from hypothesis import given, settings, Verbosity, strategies as st


def if_else_test(buf0, buf1, buf2):
    if strlen(buf0) < 100:
        if strlen(buf0) > 10:
            if strlen(buf0) < 70:
                if strlen(buf0) > 20:
                    if strlen(buf1) < 250:
                        if strlen(buf1) < 200:
                            if strlen(buf1) > 20:
                                if strlen(buf1) > 30:
                                    if strlen(buf2) < 350:
                                        if strlen(buf2) < 300:
                                            if strlen(buf2) > 100:
                                                if strlen(buf2) > 120:
                                                    return True
    return False


def strlen(s):
    return len(s)


@given(
    buf0=st.text(min_size=0, max_size=150),
    buf1=st.text(min_size=0, max_size=400),
    buf2=st.text(min_size=0, max_size=400),
)
@settings(max_examples=100000, verbosity=Verbosity.verbose)
def test_string_shrinking(buf0, buf1, buf2):
    assert if_else_test(buf0, buf1, buf2) == False

if __name__ == "__main__":
    test_string_shrinking()