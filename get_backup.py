from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException, NetmikoAuthenticationException
from time import strftime

cr1 = {'device_type':'juniper','ip':'10.100.1.1','username': 'lab','password': 'lab123','port': 22}
cr2 = {'device_type':'juniper','ip':'10.100.1.2','username': 'lab','password': 'lab123','port': 22}
cr3 = {'device_type':'juniper','ip':'10.100.1.3','username': 'lab','password': 'lab123','port': 22}
cr4 = {'device_type':'juniper','ip':'10.100.1.4','username': 'lab','password': 'lab123','port': 22}
cr5 = {'device_type':'juniper','ip':'10.100.1.5','username': 'lab','password': 'lab123','port': 22}

hosts = [cr1, cr2, cr3, cr4, cr5]

def make_network_backup(routers):
    try:
        for router in routers:
            control2 = ConnectHandler(**router)
            host = control2.find_prompt()
            host = host.split('@'); host = host[1]
            host = host[:-1]

            # Envio del comando al equipo
            out = control2.send_command('show configuration | display set')

            # Guardamos la informacion que devuelve en un archivo plano
            with open(f'{host}-{strftime('%d-%m-%y')}.bk', 'w') as f:
                f.write(out)

            print(f'Backup generado para router: {host}')
            control2.disconnect()

    except NetmikoTimeoutException:
        print('Error de conexion al host')
    except NetmikoAuthenticationException:
        print('Error de autenticacion')
    except Exception as e:
        print(e)

if __name__ == '__main__':
    make_network_backup(hosts)
