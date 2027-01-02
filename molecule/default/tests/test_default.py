import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ["MOLECULE_INVENTORY_FILE"]).get_hosts("all")


def test_hosts_file(host):
    f = host.file("/etc/hosts")

    assert f.exists
    assert f.user == "root"
    assert f.group == "root"


def test_cockpit_installed(host):
    assert host.package("cockpit").is_installed
    assert host.file("/usr/share/cockpit").exists


def test_cockpit_socket_unit(host):
    f = host.file("/usr/lib/systemd/system/cockpit.socket")
    assert f.exists
