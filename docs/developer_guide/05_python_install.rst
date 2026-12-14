Python installation
==============================

.. note::

    Precondition

      * Linux is required. Ubuntu works best, but also Debian or Raspian should be ok.
      * `uv <https://docs.astral.sh/uv/getting-started/installation/>`_
      * `VSCode <https://code.visualstudio.com/>`_ is recommended.

git repo and python
---------------------

.. code-block:: bash

    # Clone the repo
    git clone https://github.com/octoprobe/testbed_heatguard
    cd testbed_heatguard

.. code-block:: bash

    # Install python and dependencies
    uv venv
    . .venv/bin/activate
    uv pip install -e .[dev]

    # Command shell completion
    op --install-completion

Required dependencies to be installed by root
---------------------------------------------------------

.. code-block:: bash

    # Required dependencies to be installed by root
    op install

``op install`` will instruct you with this output:

.. code-block:: bash

    echo 'PATH=$HOME/octoprobe_downloads/binaries/x86_64:$PATH' >> ~/.profile
    sudo cp /home/.../work_octoprobe_octoprobe/src/octoprobe/udev/*.rules /etc/udev/rules.d
    sudo udevadm control --reload-rules
    sudo udevadm trigger

Commissioning of the tentacle
------------------------------------------------------------------------------------------------------------
If not already done, the tentacle has to be :doc:`commissioned <10_commissioning>`.

Eventually run pytest from the command line
------------------------------------------------------------------------------------------------------------

.. code-block:: bash

    # Test heatguard
    pytest

Eventually run pytest from VSCode
------------------------------------------------------------------------------------------------------------

.. image:: images/vscode_pytest_explorer.png
   :align: center
