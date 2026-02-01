from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException, NetmikoAuthenticationException

cr1 = {'device_type':'juniper','ip':'10.100.1.1','username': 'lab','password': 'lab123','port': 22}
cr2 = {'device_type':'juniper','ip':'10.100.1.2','username': 'lab','password': 'lab123','port': 22}
cr3 = {'device_type':'juniper','ip':'10.100.1.3','username': 'lab','password': 'lab123','port': 22}
cr4 = {'device_type':'juniper','ip':'10.100.1.4','username': 'lab','password': 'lab123','port': 22}
cr5 = {'device_type':'juniper','ip':'10.100.1.5','username': 'lab','password': 'lab123','port': 22}

hosts = [cr1, cr2, cr3, cr4, cr5]

def get_parameter(routers):
    try:
        for router in routers:
            control3 = ConnectHandler(**router)
            host = control3.find_prompt()
            host = host.split('@'); host = host[1]
            host = host[:-1]

            # Envio del comando al equipo de consulta al equipo
            out = control3.send_command('show configuration firewall family inet filter CONTROL-FILTER term ALLOW-SSH')

            # Validacion de parametro en el router
            if out:
                print(f'Politica de acceso presente en router: {host}')
            else:
                print(f'RIESGO DE SEGURIDAD. No se encontro politica de acceso presente en router: {host}')

            control3.disconnect()

    except NetmikoTimeoutException:
        print('Error de conexion al host')
    except NetmikoAuthenticationException:
        print('Error de autenticacion')
    except Exception as e:
        print(e)

if __name__ == '__main__':
    get_parameter(hosts)
