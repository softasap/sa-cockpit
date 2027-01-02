sa-cockpit
==========

[![Build Status](https://github.com/softasap/sa-cockpit/workflows/CI/badge.svg?event=push)](https://github.com/softasap/sa-cockpit/actions?query=workflow%3ACI)

Simple:

```YAML


     - {
         role: "sa-cockpit"       
      }

```


Installs the [Cockpit](https://cockpit-project.org/) web console — a
web-based graphical interface for servers — and enables it via systemd
socket activation (`cockpit.socket` listens on `9090/tcp`; the cockpit
bridge spawns on first connection). The web console answers on
`https://<host>:9090/` with a self-signed certificate.

Supported platforms: Ubuntu (jammy, noble), Debian (bookworm, trixie),
Rocky Linux 9 (cockpit from AppStream). **Alpine is NOT supported**
(cockpit is not packaged for Alpine).

Role variables (defaults, see `defaults/main.yml`):

| Variable | Default | Purpose |
|----------|---------|---------|
| *(none)* | — | the role installs the distro `cockpit` package set and enables `cockpit.socket`; tuning happens via cockpit's own UI/storage config |


Molecule testing
----------------

Default scenario (libvirt/KVM, local): `make molecule-libvirt`
(= `MOLECULE_TEST_ROLE=sa-cockpit poetry run molecule test -s default`)
across rocky9, debian13 and ubuntu2404. Acceptance proves the console
WORKS: `cockpit.socket` active+enabled, the 9090/tcp listener bound, and a
GOLD web probe — `https://127.0.0.1:9090/` answering with a sane HTTP code
(self-signed cert; connection-refused would mean the console is dead).
Docker scenario (CI): `make molecule-docker` — geerlingguy
ubuntu2404/ubuntu2604 containers with the safe cgroup-v2 recipe; the
containers run systemd as PID1, so socket activation and the web probe
execute in-container too.



Copyright and license
---------------------

Code licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) or the [MIT License] (http://opensource.org/licenses/MIT).

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)

Join gitter discussion channel at [Gitter](https://gitter.im/softasap)
