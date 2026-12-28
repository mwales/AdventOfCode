#!/usr/bin/env python3

import sys


def debug(msg):
    if True:
        sys.stderr.write(f"{msg}\n")

def try_barcode_len(bc_len, pattern):
    bc_string = "?" * bc_len
    bc_list = [ c for c in bc_string ]
    bad_bar_code = False
        
    for i in range(len(pattern)):
        debug(f"i={i}, bc_list={bc_list}")
        cur_pattern_char = pattern[i]
        cur_bc_pos = i % bc_len

        if cur_pattern_char == "?":
            # Anything matches, continue to next character
            continue
        else:
            if bc_list[cur_bc_pos] == cur_pattern_char:
                # We match the character at this position already
                continue
            elif bc_list[cur_bc_pos] == "?":
                # We have to set this barcode character at this position
                bc_list[cur_bc_pos] = cur_pattern_char
            else:
                # Barcode is already set and doesn't match, failure
                debug(f"BC len={bc_len} fails at {i}: {bc_list}")
                return False, bc_list
                break

    return True, bc_list



def get_barcode(pattern):
    bc_len = 1
    while True:
        success, bc = try_barcode_len(bc_len, pattern)

        if success:
            return bc

        bc_len += 1

        
def main(argv):

    if (len(argv) < 2):
        print("Usage: {} inputfile".format(sys.argv[0]))
        return

    f = open(argv[1])
    data = f.read().strip().split("\n")
    f.close()

    num_ins = 0
    for tc in data:
        bc = get_barcode(tc)
        num_ins += len(bc)
        debug(f"Barcode: {bc}, len={len(bc)}")

    print(f"Part 1 = {num_ins}")

    p2_pattern = "".join(data)
    bc = get_barcode(p2_pattern)
    num_ins = len(bc)
    debug(f"Barcode: {bc}, len={len(bc)}")

    print(f"Part 2 = {num_ins}")





if __name__ == "__main__":
    main(sys.argv)
