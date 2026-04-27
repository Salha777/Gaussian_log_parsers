import paramiko

#import paramiko
#ssh = paramiko.SSHClient()

#ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

#ssh.connect('<hostname>', username='<username>', password='<password>', key_filename='<path/to/openssh-private-key-file>')

#stdin, stdout, stderr = ssh.exec_command('ls')
#print stdout.readlines()
#ssh.close()


with paramiko.SSHClient() as ssh:
    ssh.load_system_host_keys()
    ssh.connect('login.hpc.qmul.ac.uk', username='apx021', password='Ahyeedof+ee7', key_filename='/home/mo/.ssh/id_ed25519')

    print('connection established successfully')

    sftp = ssh.open_sftp()

    sftp.chdir('dump')
    sftp.put('ethanol1_1.com', 'ethanol1_1.com')
    sftp.close()

