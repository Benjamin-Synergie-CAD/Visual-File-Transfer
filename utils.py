import paramiko

class FileTransfer:
    def __init__(self, hostname, port, username, password):
        self.hostname = hostname
        self.port = port
        self.username = username
        self.password = password

        self.ssh_client = paramiko.SSHClient()

        self.ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        self.ssh_client.connect(
            hostname=self.hostname,
            port=self.port,
            username=self.username,
            password=self.password
        )


    def sftp_get(self, remotepath, localpath):

        sftp_client = self.ssh_client.open_sftp()

        try:
            sftp_client.get(remotepath, localpath)
            print(f"Téléchargement réussi : {remotepath}")
        except Exception as e:
            print(f"Erreur : {e}")
        finally:
            sftp_client.close()

    def sftp_put(self, localpath, remotepath):
        sftp_client = self.ssh_client.open_sftp()

        try:
            sftp_client.put(localpath, remotepath)
            print(f"Upload successful : {remotepath}")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            sftp_client.close()