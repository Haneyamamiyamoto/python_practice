def mutate_list(lst: list) -> None:
    """
    Mutate `lst` in place by appending the value 4 to it.
    Do not reassign lst to a new object. Return nothing.
    """
    lst.append(4)
    


def reassign_list(lst: list) -> list:
    """
    Create a brand-new list [9, 9, 9] and return it, without
    mutating the original `lst` in any way.
    """
    new_lst = [9,9,9]
    return new_lst
    


def observe_through_alias(original: list) -> dict:
    # 1. Create an alias pointing to the exact same object
    alias = original

    # 2. Mutate `original` in place (this also updates `alias`)
    original.append(100)
    step_2_snapshot = alias.copy()  # Capture contents right after step 2

    # 3. Reassign `original` to a brand-new list (`alias` stays on the old list)
    original = [0, 0, 0]

    return {
        "alias_after_mutation": step_2_snapshot,
        "alias_after_reassignment": alias,
        "original_final": original
    }


def is_mutable_type(value) -> bool:
    """
    Return True if the type of `value` is mutable (list, dict,
    set, or a typical custom object instance), False if it's
    immutable (int, float, bool, str, tuple, frozenset).
    """
    immutable = [int, float, bool, str, tuple, frozenset]

    if type(value) in immutable:
        return False
    else:
        return True
        


def tuple_inner_mutation_check(t: tuple) -> dict:
    """
    Given a tuple `t` whose first element is a list, mutate that
    inner list by appending the value 100 to it. Do NOT attempt
    to reassign any slot of the tuple itself.

    Return a dictionary:
      {
        "tuple_id_before": <id of t before mutation>,
        "tuple_id_after": <id of t after mutation>,
        "inner_list_after": <contents of t[0] after mutation>
      }
    tuple_id_before and tuple_id_after should be equal, since the
    tuple itself was never reassigned.
    """
    t[0].append(100)
    new_t = t
    
    dictionary = {'tuple_id_before': id(t), 'tuple_id_after': id(new_t), 'inner_list_after': t[0]}
    return dictionary
