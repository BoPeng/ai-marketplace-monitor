.. highlight:: shell

============
Installation
============

Prerequisites
-------------

- Python 3.10 or higher
- Internet connection

Quick Installation
------------------

Install the program:

.. code-block:: console

    $ pip install ai-marketplace-monitor

Install a browser for Playwright:

.. code-block:: console

    $ playwright install

For community-contributed instructions, see:

- `Community installation instructions #234 <https://github.com/BoPeng/ai-marketplace-monitor/issues/234>`_

Modular aimm (aimm-core)
------------------------

Development of this program, classic aimm, has stopped. Its successor, `aimm-core <https://github.com/BoPeng/aimm-core>`_, is built from a core and plugins: the web UI, the configure chat, and each marketplace, AI service and notification channel are separate packages. It installs from bundles, and needs Python 3.10 or higher:

.. list-table::
   :header-rows: 1
   :widths: 14 38 48

   * - Bundle
     - Install
     - For
   * - **base**
     - ``pip install "aimm-core[base]"``
     - the essentials (the web UI, the configure chat and an MCP server): add the marketplaces, AI services and notification channels you want
   * - **unitysvc**
     - ``pip install "aimm-core[unitysvc]"``
     - base, and AI, notifications and email through UnitySVC, with the key of the aimm-unitysvc app or one you made yourself
   * - **community**
     - ``pip install "aimm-core[community]"``
     - base, and the AI services (OpenAI and compatible services, Anthropic, Ollama), email and notification channels (ntfy, Pushover, Pushbullet, Telegram) that need only your own account or key

Marketplaces are not part of a bundle. Add the ones you use, for example ``pip install aimm-ebay``. The `package table <https://github.com/BoPeng/aimm-core#packages>`_ of aimm-core lists every plugin and the bundles that include it.

Linux Installation (using pipx)
--------------------------------

.. include:: linux-installation.md
   :parser: myst_parser.sphinx_

Docker
------

.. include:: docker-installation.md
   :parser: myst_parser.sphinx_

Development Installation
------------------------

If you want to contribute to the project:

.. code-block:: console

    $ git clone https://github.com/BoPeng/ai-marketplace-monitor.git
    $ cd ai-marketplace-monitor
    $ uv sync --extra dev
    $ playwright install

This will install the project with development dependencies using `uv`.
