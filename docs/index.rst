AI Marketplace Monitor
======================

.. image:: AIMM_neutral.png
   :alt: AI Marketplace Monitor logo
   :align: center

AI Marketplace Monitor (aimm) watches online marketplaces for the items you describe, has an AI rate each listing it finds against what you want, and tells you about the good ones.

aimm is a core and plugins: each marketplace, AI service and notification channel is a package you install, and anyone can write more. Pick a bundle to start:

.. code-block:: console

    $ pip install "aimm-core[community]"

See :doc:`modular/aimm-core/index` for the bundles (``base``, ``unitysvc`` and ``community``), and how to run aimm.

To try aimm without installing anything, `UnitySVC runs it for you <https://unitysvc.com/services/labs/aimm-unitysvc>`_: **$15 a month, about $0.50 a day, billed by the minute** while it runs, plus the AI at its own price. See :doc:`modular/aimm-core/run` for this, Docker and self-hosting.

.. note::

    The classic, single-package version of aimm (`ai-marketplace-monitor <https://pypi.org/project/ai-marketplace-monitor/>`_ on PyPI) is frozen at version 0.10.16 and receives no new development. Its documentation is in the `repository at that release <https://github.com/BoPeng/ai-marketplace-monitor/tree/v0.10.16/docs>`_.

.. toctree::
   :maxdepth: 2
   :caption: Getting started

   modular/aimm-core/index
   modular/aimm-core/configuration
   modular/aimm-core/packages

.. toctree::
   :maxdepth: 2
   :caption: Plugins

   plugins

.. toctree::
   :maxdepth: 2
   :caption: Writing plugins

   modular/aimm-core/development/README
