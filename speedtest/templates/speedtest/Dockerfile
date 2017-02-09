# image
FROM centos:6

# environment
ENV working_dir /opt/env
WORKDIR $working_dir
RUN mkdir -p $working_dir

# install dependencies:
# python-argparse python-requests
RUN yum clean all
RUN yum -y update
RUN yum -y install python-argparse python-requests

# install EPEL:
# Alternative RUN rpm -ivh http://dl.fedoraproject.org/pub/epel/6/x86_64/epel-release-6-8.noarch.rpm
RUN yum -y install epel-release

# install pip:
# https://pypi.python.org/pypi/pip
RUN yum -y install python-pip
RUN pip install --upgrade pip

# install boto:
RUN pip install boto

# COPY scripts:
# http://docs.docker.com/engine/reference/builder/#copy
{{for script in scripts}}
COPY {{script}} ${working_dir}
{{endfor}}

# setup the command for running later
CMD ["python", \
     "speedtest.py", \
     "{{url}}", \
     "-o", "{{output}}"]
