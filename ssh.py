import paramiko
ssh = paramiko.SSHClient()

ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

ssh.connect('login.hpc.qmul.ac.uk', username='apx021', password='Ahyeedof+ee7', key_filename='/home/mo/copy-ssh/id_ed25519')

#stdin, stdout, stderr = ssh.exec_command('ls')
#print(stdout.readlines())

#print('success') 
ssh.close()

