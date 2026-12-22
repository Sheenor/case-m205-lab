# SSH hardening verification

1. Config applied: /etc/ssh/sshd_config.d/01-hardening.conf (PasswordAuthentication no; PermitRootLogin no).
2. sshd -T reported passwordauthentication no and kbdinteractiveauthentication no.
3. Live test from the Mac (password only) was ACCEPTED, so the running service was not enforcing the file.
4. After sshd -t and a restart of the ssh service, the live test returned: Permission denied (publickey).
5. Key-based login from the workstation was confirmed to still work.

Lesson: a configuration file or sshd -T output does not prove a control is active. A live test does.
