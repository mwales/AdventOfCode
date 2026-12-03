#!/usr/bin/env python3

import sys


def debug(msg):
    if True:
        sys.stderr.write(f"{msg}\n")

def dist_pattern(pat):
    single_path = "roygbv"
    double_path = single_path * 2
    debug(f"wrap val = {len(single_path)}")

    cur_index = 0
    cur_dist = 0

    for p in pat:
        next_pos = double_path.find(p, cur_index+1)
        nd = (next_pos - cur_index)
        cur_dist += nd
        cur_index = next_pos % len(single_path)
        debug(f"Searching for {p}, cur_index={cur_index}, next_pos={next_pos}, nd={nd}, cur_dist={cur_dist}")

    return cur_dist

def new_path(pat):
    single_path = "roygbv"
    ret_val = ""
    double_path = single_path * 2
    debug(f"wrap val = {len(single_path)}")

    freq_map = {}
    for p in pat:
        val = freq_map.get(p, 0)
        val += 1
        freq_map[p] = val

    cur_index = 0
    cur_dist = 0

    for i in range(len(pat)):
        max_dist_path = double_path[cur_index+1: cur_index + len(single_path)+1]
        max_dist_path = max_dist_path[::-1]

        nd = 6
        for m  in max_dist_path:
            cf = freq_map.get(m,0)
            if cf > 0:
                freq_map[m] = cf - 1
                ret_val += m
                cur_index %= cur_index + nd
                
                debug(f"mdp={max_dist_path}, cur_index={cur_index}, freq_map={freq_map}, ret_val={ret_val}")
                break
            nd -= 1

    return ret_val

def main(argv):

    if (len(argv) < 2):
        print("Usage: {} inputfile".format(sys.argv[0]))
        return

    f = open(argv[1])
    data = f.read().strip().split("\n")
    f.close()

    for pattern in data:
        np = new_path(pattern)
        sol = dist_pattern(np)
        print(f"Solution: {sol}")
               
if __name__ == "__main__":
    main(sys.argv)
