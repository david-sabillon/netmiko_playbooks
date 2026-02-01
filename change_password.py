from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException, NetmikoAuthenticationException
import secrets
import string

cr1 = {'device_type':'juniper','ip':'10.100.1.1','username': 'lab','password': 'lab123','port': 22}
cr2 = {'device_type':'juniper','ip':'10.100.1.2','username': 'lab','password': 'lab123','port': 22}
cr3 = {'device_type':'juniper','ip':'10.100.1.3','username': 'lab','password': 'lab123','port': 22}
cr4 = {'device_type':'juniper','ip':'10.100.1.4','username': 'lab','password': 'lab123','port': 22}
cr5 = {'device_type':'juniper','ip':'10.100.1.5','username': 'lab','password': 'lab123','port': 22}

def generate_password(length=16):
    alphabet = string.ascii_letters + string.digits + "!@#$%&*()-_=+"
    return ''.join(secrets.choice(alphabet) for _ in range(length))

hosts = [cr1, cr2, cr3, cr4, cr5]

def change_password_process(routers):
    try:
        cmd_root = "set system root-authentication plain-text-password"
        cmd_local = "set system login user localuser plain-text-password"
        for router in routers:
            control1 = ConnectHandler(**router)
            host = control1.find_prompt()

            # Cambiar contraseña de root
            control1.send_command_timing("configure")
            root_pw = generate_password()
            control1.send_command_timing(cmd_root, strip_prompt=False, strip_command=False)
            control1.send_command_timing(root_pw, strip_prompt=False, strip_command=False)

            # Cambiar contraseña de usuario local
            local_pw = generate_password()
            control1.send_command_timing(cmd_local, strip_prompt=False, strip_command=False)
            control1.send_command_timing(local_pw, strip_prompt=False, strip_command=False)

            # Impresion de contraseña y commit
            print(f'{host}: Contrasena root: {root_pw}, Contrasena usuario local: {local_pw}')
            out = control1.send_command_timing("commit", strip_prompt=False, strip_command=False)
            control1.send_command_timing("exit", strip_prompt=False, strip_command=False)

            control1.disconnect()

    except NetmikoTimeoutException:
        print('Error de conexion al host')
    except NetmikoAuthenticationException:
        print('Error de autenticacion')
    except Exception as e:
        print(e)

if __name__ == '__main__':
    change_password_process(hosts)
