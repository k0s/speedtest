- Genericize Docker templatization:
  A generic Docker project template should be
  made and templates should be made to extend that.

- Much of what is done, or what is desired to be done, as far as
  interacting with [Docker](http://docker.io/) my have a good library
  solution. For a proof of concept, I didn't want to stray to much to
  explore versus getting what I wanted working.  But, in general, for
  next steps third-party libraries should be vetted and standardized
  on.  A potential winner:
  https://docker-py.readthedocs.org/en/latest/api/#create_container

        Client(os.environ['DOCKER_HOST']).create_container('elasticsearch:1.5')
