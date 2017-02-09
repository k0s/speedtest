#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
evaluate a bash script or command
"""

# imports
import argparse
import os
import subprocess
import sys
import tempfile


def parse_env(output):
    """parse environment content a la `env` output"""

    output = output.strip()
    lines = output.splitlines()
    return dict([line.split('=', 1) for line in lines])


def source(src, update=True):
    """
    eval a file and return the environment dictionary
    """
    command = 'set -e && source "{src}" && env'.format(src=src)
    output = subprocess.check_output(command, shell=True)
    env = parse_env(output)
    if update:
        os.environ.update(env)
    return env


def eval_command(command, update=True):
    """
    evaluate a command

    command -- command to evaluate
    update -- whether to update os.environ with result
    """

    output = subprocess.check_output(command, shell=True)
    fd, name = tempfile.mkstemp()
    try:
        os.write(fd, output)
        os.close(fd)
        env = source(name, update=update)
    finally:
        try:
            os.remove(name)
        except:
            pass
    return env


def main(args=sys.argv[1:]):

    # parse command line
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', help="command to run")
    options = parser.parse_args(args)

    # keep copy of the old env
    old_env = os.environ.copy()

    # calcaulate the new environment
    new_env = eval_command(options.command)

    # compute difference
    updated = []
    for key, value in new_env.items():
        if value != old_env.get(key):
            updated.append(key)
    updated.sort()

    # output
    for key in updated:
        print ('{key}={value}'.format(key=key, value=new_env[key]))


if __name__ == '__main__':
    main()
