#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
build and run a docker container
"""


# imports
import argparse
import docker
import os
import subprocess
import sys


def main(args=sys.argv[1:]):
    """CLI"""

    # parse command line
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('dockerfile',
                        help='docker file or directory')
    parser.add_argument('-i', '--it', dest='interactive',
                        action='store_true', default=False,
                        help="run the container interactively")
    options = parser.parse_args(args)

    # sanity
    if not os.path.exists(options.dockerfile):
        parser.error("Path '{0}' does not exist".format(options.dockerfile))
    options.dockerfile = os.path.abspath(options.dockerfile)
    if os.path.isfile(options.dockerfile):
        options.dockerfile = os.path.dirname(options.dockerfile)
    assert os.path.isdir(options.dockerfile)

    # build the container
    container = docker.build(options.dockerfile)

    # run it!
    command = ['docker', 'run']
    if options.interactive:
        command.append('-it')
    command.append(container)
    print "Running:"
    print subprocess.list2cmdline(command)
    subprocess.call(command)

if __name__ == '__main__':
    main()
