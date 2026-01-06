from hypothesis import given, settings, Verbosity, strategies as st

def has_duplicate_elements(lst: list) -> bool:
    return len(lst) != len(set(lst))

def delete_duplicate_elements(lst: list) -> list:
    i = len(lst) - 1  
    seen = set()  
    while i > 0:    # <- Should be: i>=0
        if lst[i] not in seen: 
            seen.add(lst[i])  
        else:
            del lst[i]
        i -= 1 
    i = len(lst) - 1 
    return lst

@given(st.lists(st.integers(), min_size=0, max_size=100))
@settings(max_examples=1000, verbosity=Verbosity.verbose)
def test_list_shrinking(lst):
    lst = delete_duplicate_elements(lst)
    assert not has_duplicate_elements(lst), f"has duplicate element"

if __name__ == "__main__":
    test_list_shrinking()