#!/usr/bin/env python

"""
Dockerfile templatization and boilerplate for speedtest
"""


# imports
import argparse
import os
import shutil
import sys
import tempfile
from .docker import build
from makeitso.template import MakeItSoTemplate
from makeitso.template import Variable


# module globals
here = os.path.dirname(os.path.abspath(__file__))


class SpeedtestTemplate(MakeItSoTemplate):
    """
    template for dockerized speedtests
    """

    templates = [('templates', 'speedtest')]
    modules = ['speedtest.py']
    vars = [Variable('url', 'URL to run speedtest against'),
            Variable('output', 'where to output speedtest results to')]
    look = False

    def pre(self, variables, output):
        """before the template is rendered"""

        # set script variables
        variables['scripts'] = [script
                                for script in self.modules]

    def post(self, variables, output):
        """after the template is rendered"""

        # copy script to context directory
        for script in self.modules:
            script = os.path.join(here, script)
            shutil.copy2(script, output)


def main(args=sys.argv[1:]):
    """CLI"""

    # parse command line
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument('url',
                        help="URL to speedtest")
    parser.add_argument('-o', '--output', dest='output',
                        help="output directory")
    parser.add_argument('--build', dest='build',
                        action='store_true', default=False,
                        help="build the container")
    options = parser.parse_args(args)

    # ensure output directory
    working_dir = options.output
    if working_dir is None:
        if not options.build:
            parser.error("Either `--build`, `--output`, or both must be specified")
        working_dir = tempfile.mkdtemp()
    else:
        if os.path.exists(working_dir):
            if not os.path.isdir(working_dir):
                raise AssertionError("Not a directory: {}".format(working_dir))
        else:
            os.makedirs(working_dir)

    # render the template
    variables = {'url': options.url,
                 'output': '/dev/stdout'
                 }
    template = SpeedtestTemplate()
    template.substitute(variables, working_dir)

    if options.build:
        # build the container
        build(working_dir)

    # cleanup
    if not options.output:
        shutil.rmtree(working_dir, ignore_errors=True)


if __name__ == '__main__':
    main()
