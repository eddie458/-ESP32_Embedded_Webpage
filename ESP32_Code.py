#---------------------------------------------------------------------------#
#								Proyecto Final								#
#---------------------------------------------------------------------------#

#---------------------------------------------------------------------------#
#								Librerias									#
#---------------------------------------------------------------------------#

import network  			# Conexión  a la red.
import usocket as socket  	# Requerimietno WEB.
import time, sys
import gc
from machine import Pin, ADC, PWM

#---------------------------------------------------------------------------#
#								Inicializacion								#
#---------------------------------------------------------------------------#

# Variables y constantes

RES = 0.0002442
PWMValue1 = 0
PWMValue2 = 0
ADCValue35 = 0
ADCValue34 = 0

# Entradas y salidas

ADC35 = ADC(Pin(35,Pin.IN))
ADC34 = ADC(Pin(34,Pin.IN))

PWM_23 = PWM(Pin(23),12)
PWM_22 = PWM(Pin(22),12)

LED21 = Pin(21, Pin.OUT)
LED19 = Pin(19, Pin.OUT)

Switch18 = Pin(18, Pin.IN, Pin.PULL_UP)
Switch5 = Pin(5, Pin.IN, Pin.PULL_UP)

gc.collect()

#---------------------------------------------------------------------------#
#							Conexion a Internet								#
#---------------------------------------------------------------------------#

station = network.WLAN(network.STA_IF)   	# Crea un objeto client o estacion (solicitará un IP address).

print("La estación o cliente se encuentra...:",station.active()) 	# Comúnmente el objeto estacion se encuentra inactivo.
station.active(True)    	# Se activa el objeto para poder escanear y conectarse a algun punto de acceso Wi-Fi.
print("Ahora se encuentra escaneando las redes activas...")
print(station.scan())   	# Escanea para ver las redes accesibles. Estas se presentan en forma de tuples.
# Tuples = (SSID (nombre de la red), MAC address (el punto de acceso proporcionado por la red), canal, RSSI, Modo de autentificación, bandera oculta)).
# Modos de autentificación: 0(open) 1 (WEP), 2(WPA-PSK), 3(WPA2'PSK) y 4(WPA/WPA2-PSK).

while not station.isconnected():
    # station.connect('INFINITUM5826_2.4','FGqJLU7KAq')
    # station.connect('PUACJ','Puacj2022')
    # station.connect('Turbo_Casita','stmEKq&jcBA@')
    station.connect('Turbo_Casita_Wi-Fi5','stmEKq&jcBA@')
    time.sleep(2)
    
ip = station.ifconfig()

print(ip[0]) # Proporciona el IP address al cual esta conectado el ESP32.

if station.isconnected():
    print('Conectado')
else:
    print('No conectado')
    sys.exit()

mysocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    mysocket.bind(("",80))   # Une al socket con una direccion X  y un puerto especifico.
except:
    print("Falló el método Bind")
    mysocket.close()
    sys.exit()
    
mysocket.listen(5)  # Espera que se conecten a lo mas 5 clientes.

#---------------------------------------------------------------------------#
#								Pagina Web									#
#---------------------------------------------------------------------------#

def web_page():
		
	html = """<!DOCTYPE html>
<html lang="en">
<head>
	<meta charset="UTF-8">
	<meta name="viewport" content="width=device-width, initial-scale=1.0">
	<style>
		html
		{
			font-family: Century Gothic; 
			display:inline-block; 
			margin: 0px auto; 
			text-align: center; 
			background-color: OldLace;
		}
		h1
		{
			color: #0F3376; 
			padding: 2vh;
		}
		p
		{
			font-size: 1.5rem;
		}
      	.button
      	{
      		display: inline-block; 
      		background-color: GoldenRod; 
      		border: none; 
      		border-radius: 4px; 
      		color: white; 
      		padding: 14px 30px; 
      		text-decoration: none; 
      		font-size: 20px; 
      		margin: 4px; 
      		cursor: pointer;
      		width: 120px;
      	}
      	.button2
      	{
      		background-color: RoyalBlue;
      	}
      	.switch
      	{
      		position:relative;
      		display:inline-block;
      		width:84px;
      		height:48px
      	}
      	.switch input
      	{
      		display:none
      	}
      	.slider
      	{
      		position:absolute;
      		top:0;
      		left:0;
      		right:0;
      		bottom:0;
      		background-color:#ccc;
      		border-radius:34px
      	}
      	.slider:before
      	{
      		position:absolute;
      		content:"";
      		height:36px;
      		width:36px;
      		left:6px;
      		bottom:6px;
      		background-color:#fff;
      		-webkit-transition:.4s;
      		transition:.4s;
      		border-radius:68px
      	}
      	input:checked+.slider
      	{
      		background-color:#2196F3
      	}
      	input:checked+.slider:before
      	{
      		-webkit-transform:translateX(36px);
      		-ms-transform:translateX(36px);
      		transform:translateX(36px)
      	}
      	.slidecontainer {
			width: 280px;
		}

		.slider_range {
			-webkit-appearance: none;
			width: 280px;
			height: 25px;
			background: #d3d3d3;
			outline: none;
			opacity: 0.7;
			-webkit-transition: .2s;
			transition: opacity .2s;
		}

		.slider_range:hover {
			opacity: 1;
		}

		.slider_range::-webkit-slider-thumb {
			-webkit-appearance: none;
			appearance: none;
			width: 25px;
			height: 25px;
			background: #04AA6D;
			cursor: pointer;
		}

		.slider_range::-moz-range-thumb {
			width: 25px;
			height: 25px;
			background: #04AA6D;
			cursor: pointer;
		}
		input[type=text], select 
		{
			width: 300px;
			padding: 12px 20px;
			margin: 8px 0;
			display: inline-block;
			border: 1px solid #ccc;
			border-radius: 4px;
			box-sizing: border-box;
		}

	</style>
	<title>Sistemas Embebidos</title>
</head>
<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/2.8.0/Chart.bundle.js"></script>
<body>
	<h1>Sistemas Embebidos</h1>
	<h2>Control Digital</h2>
		<p>LED 1</p>
			<button class="button" onclick="Encender_LED1()">ON</button>
			<button class="button button2" onclick="Apagar_LED1()">OFF</button>
		<p>LED 2</p>
			<button class="button" onclick="Encender_LED2()">ON</button>
			<button class="button button2" onclick="Apagar_LED2()">OFF</button>
	<h2>Indicadores</h2>
		<p>Switch 1</p> 
			<label class="switch"><input type="checkbox" id="Switch1_Label"><span class="slider"></span></label>
		<p>Switch 2</p>
			<label class="switch"><input type="checkbox" id="Switch2_Label"><span class="slider"></span></label>
	<h2>Control PWM</h2>
		<p>PWM 1</p> 
			<center>
			<div class="slidecontainer">
			<input type="range" id="PWMSlider1" min="1" max="99" step=1 class="slider_range" onchange="PWM1_Change(this.value)">
			</div>
			<p>Valor: <span id="Slider1_Value"></span></p>
			</center>
		<p>PWM 2</p> 
			<center>
			<div class="slidecontainer">
			<input type="range" id="PWMSlider2" min="1" max="99" step=1 class="slider_range" onchange="PWM2_Change(this.value)">
			</div>
			<p>Valor: <span id="Slider2_Value"></span></p>
			</center>
	<h2>ADCs</h2>
		<center>
		<div style="width: 380px">
		<canvas id="chart"></canvas>
		</div>
		</center>
	<h2>ADC1</h2>
		<p>Alarma Alta</p>
		<input type="text" id="AlarmaAlta_ADC1" placeholder="Alarma Alta ADC1" min="0" max="1">
		<br><br>
		<label class="switch"><input type="checkbox" id="Switch_AlarmaAlta_ADC1"><span class="slider"></span></label>
		<p>Alarma Baja</p>
		<input type="text" id="AlarmaBaja_ADC1" placeholder="Alarma Baja ADC1" min="0" max="1">
		<br><br>
		<label class="switch"><input type="checkbox" id="Switch_AlarmaBaja_ADC1"><span class="slider"></span></label>
		<br>
	<h2>ADC2</h2>
		<p>Alarma Alta</p>
		<input type="text" id="AlarmaAlta_ADC2" placeholder="Alarma Alta ADC2" min="0" max="1">
		<br><br>
		<label class="switch"><input type="checkbox" id="Switch_AlarmaAlta_ADC2"><span class="slider"></span></label>
		<p>Alarma Baja</p>
		<input type="text" id="AlarmaBaja_ADC2" placeholder="Alarma Baja ADC2" min="0" max="1">
		<br><br>
		<label class="switch"><input type="checkbox" id="Switch_AlarmaBaja_ADC2"><span class="slider"></span></label>
		<br><br><br>

<script type="text/javascript">
	
	//-----------------------------------------------------------------------//

	var xhr = new XMLHttpRequest();

	var slider1 = document.getElementById("PWMSlider1");
	var output1 = document.getElementById("Slider1_Value");

	var slider2 = document.getElementById("PWMSlider2");
	var output2 = document.getElementById("Slider2_Value");

	let numberOfDataCounter = -1
	const numberOfDataAtBeginning = 0
	const x = [];
	const y1 = [];
	const  y2 = [];
	
	let chartData = 
	{
		label: [],  
		data: []
	}

	let data = {
		labels: x, 
		datasets: 
		[
	    	{
		        label: "ADC1",
		        borderColor: 'GoldenRod',
		        data: y1   
	    	},
	    	{
		        label: "ADC2",
		        borderColor: 'RoyalBlue',
		        data: y2   
	    	} 
	    ]
	}

	let chart = new Chart(document.getElementById("chart"), 
	{
		type: 'line',
		data: data,
		options: 
		{
	    	scales: 
	    	{
	      		yAxes: 
	      		[
		      		{
		        		ticks: 
		        		{
		          			min: 0,
		          			max: 1
		        		}
		      		}		
	      		]
	    	}
	  	}
	});

	//-----------------------------------------------------------------------//

	output1.innerHTML = slider1.value;

	slider1.oninput = function() 
	{
  		output1.innerHTML = this.value;
	}


	output2.innerHTML = slider2.value;

	slider2.oninput = function() 
	{
  		output2.innerHTML = this.value;
	}

	function Encender_LED1()
	{
		console.log("Estoy en la funcion Encender_LED1");
		xhr.open("GET","/?LED1=on",true);
		xhr.send();
	}

	function Encender_LED2()
	{
		console.log("Estoy en la funcion Encender_LED2");
		xhr.open("GET","/?LED2=on",true);
		xhr.send();
	}

	function Apagar_LED1()
	{
		console.log("Estoy en la funcion Apagar_LED1");
		xhr.open("GET","/?LED1=off",true);
		xhr.send();
	}

	function Apagar_LED2()
	{
		console.log("Estoy en la funcion Apagar_LED2");
		xhr.open("GET","/?LED2=off",true);
		xhr.send();
	}

	function PWM1_Change(newPWM1)
	{
		console.log("Estoy en la funcion PWM1_Change");
		xhr.open("GET","/?PWM1="+String(newPWM1),true);
		xhr.send(); 
	}

	function PWM2_Change(newPWM2)
	{
		console.log("Estoy en la funcion PWM2_Change");		
		xhr.open("GET","/?PWM2="+String(newPWM2),true);
		xhr.send(); 
	}

	//-----------------------------------------------------------------------//

	function Reload_Function(requestURL)  
	{  
		var Value_AlarmaAlta_ADC1 = parseFloat(document.getElementById('AlarmaAlta_ADC1').value);
		var Value_AlarmaBaja_ADC1 = parseFloat(document.getElementById('AlarmaBaja_ADC1').value);
		var Value_AlarmaAlta_ADC2 = parseFloat(document.getElementById('AlarmaAlta_ADC2').value);
		var Value_AlarmaBaja_ADC2 = parseFloat(document.getElementById('AlarmaBaja_ADC2').value);

		xhr.open('GET',requestURL,true);  
		xhr.onreadystatechange = function()  
		{  
			if(xhr.readyState == 4 && xhr.status == 200)  
			{  
				var receivedResult = xhr.responseText;  
				var tmpArray = receivedResult.split("|");  
				var boolean_Switch1 = (tmpArray[0] === 'true');
				var boolean_Switch2 = (tmpArray[1] === 'true');
				document.getElementById('Switch1_Label').checked = boolean_Switch1;  
				//console.log(boolean_Switch1);
				document.getElementById('Switch2_Label').checked = boolean_Switch2; 
				//console.log(boolean_Switch2); 
				console.log(tmpArray);
				addData(tmpArray)
  				chart.update()

  				console.log(Value_AlarmaAlta_ADC1);
				console.log(Value_AlarmaBaja_ADC1);
				console.log(Value_AlarmaAlta_ADC2);
				console.log(Value_AlarmaBaja_ADC2);

				if (parseFloat(tmpArray[2]) > Value_AlarmaAlta_ADC1) 
				{
					document.getElementById('Switch_AlarmaAlta_ADC1').checked = true;
					document.getElementById('Switch_AlarmaBaja_ADC1').checked = false;
				}
				if (parseFloat(tmpArray[2]) < Value_AlarmaBaja_ADC1) 
				{
					document.getElementById('Switch_AlarmaAlta_ADC1').checked = false;
					document.getElementById('Switch_AlarmaBaja_ADC1').checked = true;
				}
				if (parseFloat(tmpArray[2]) < Value_AlarmaAlta_ADC1 && parseFloat(tmpArray[2]) > Value_AlarmaBaja_ADC1)
				{
					document.getElementById('Switch_AlarmaAlta_ADC1').checked = false;
					document.getElementById('Switch_AlarmaBaja_ADC1').checked = false;
				}

				if (parseFloat(tmpArray[3]) > Value_AlarmaAlta_ADC2)
				{
					document.getElementById('Switch_AlarmaAlta_ADC2').checked = true;
					document.getElementById('Switch_AlarmaBaja_ADC2').checked = false;
				}
				if (parseFloat(tmpArray[3]) < Value_AlarmaBaja_ADC2) 
				{
					document.getElementById('Switch_AlarmaAlta_ADC2').checked = false;
					document.getElementById('Switch_AlarmaBaja_ADC2').checked = true;
				}
				if (parseFloat(tmpArray[3]) < Value_AlarmaAlta_ADC2 && parseFloat(tmpArray[3]) > Value_AlarmaBaja_ADC2)
				{
					document.getElementById('Switch_AlarmaAlta_ADC2').checked = false;
					document.getElementById('Switch_AlarmaBaja_ADC2').checked = false;
				}
			}  
		}  
		xhr.send();  
	}

	function updatePage()   
	{   
		Reload_Function('getUpdate');   
	}  
     
	setInterval(updatePage, 200);

	//-----------------------------------------------------------------------//
	
	while (numberOfDataAtBeginning > numberOfDataCounter) 
	{
		addData()
	}


	function addData(tmpArray)
	{
		numberOfDataCounter++;
		x.push(numberOfDataCounter);
		y1.push(tmpArray[2])
		y2.push(tmpArray[3])

		if(numberOfDataCounter > 40)
		{
			x.shift();
			y1.shift();
			y2.shift();
		}
	}

	//-----------------------------------------------------------------------//

</script>

</body>
</html>""" 
	return html

#---------------------------------------------------------------------------#
#									Main									#
#---------------------------------------------------------------------------#

while True:
    # Socket accept() 
    conn, addr = mysocket.accept()
    print('Conexión del Cliente..:', str(addr))
    # Socket receive()
    data = conn.recv(1024)
    
    # Socket send()
    datosCliente = str(data)
    
    print('Content', str(data))
    
    Index_Encender_LED1 = datosCliente.find('/?LED1=on')
    if(Index_Encender_LED1 != -1):
        print("LED 1 On")
        LED21.value(1)
        
    Index_Encender_LED2 = datosCliente.find('/?LED2=on')
    if(Index_Encender_LED2 != -1):
        print("LED 2 On")
        LED19.value(1)
        
    Index_Apagar_LED1 = datosCliente.find('/?LED1=off')
    if(Index_Apagar_LED1 != -1):
        print("LED 1 Off")
        LED21.value(0)
        
    Index_Apagar_LED2 = datosCliente.find('/?LED2=off')
    if(Index_Apagar_LED2 != -1):
        print("LED 1 Off")
        LED19.value(0)
    
    IndexPWM1 = datosCliente.find('/?PWM1=')
    if(IndexPWM1 != -1):
        print("PWM 1")
        PWMValue1 = int(datosCliente[IndexPWM1+7:IndexPWM1+9])
        print(PWMValue1)
        Duty1 = int(PWMValue1 * 10.23)
        PWM_23.duty(int(Duty1))
        
    IndexPWM2 = datosCliente.find('/?PWM2=')
    if(IndexPWM2 != -1):
        print("PWM 2")
        PWMValue2 = int(datosCliente[IndexPWM2+7:IndexPWM2+9])
        print(PWMValue2)
        Duty2 = int(PWMValue2 * 10.23)
        PWM_22.duty(int(Duty2)) 
        
    update = datosCliente.find('/getUpdate')
    if(update != -1):
		if Switch18.value() == 0:
			t = 'true'
			#print("Switch18 On")
		if Switch18.value() == 1:
			t = 'false'
			#print("Switch18 Off")
		if Switch5.value() == 0:
			h = 'true'
			#print("Switch18 On")
		if Switch5.value() == 1:
			h = 'false'
			#print("Switch18 Off")
		
		digitalCode35 = ADC35.read()	
		ADCValue35 = digitalCode35 * RES
		
		digitalCode34 = ADC34.read()	
		ADCValue34 = digitalCode34 * RES
		
		response = str(t) + "|" + str(h) + "|" + str(ADCValue35) + "|" + str(ADCValue34)
		print(response)
		
    else:
        response = web_page()
    
    # Create a socket reply
    try:
        conn.send('HTTP/1.1 200 OK\n')
        conn.send('Content-Type: text/html\n')
        conn.send('Connection: close\n\n')
        conn.sendall(response)        
        
        # Socket close()
        conn.close()
    except:
        pass

#---------------------------------------------------------------------------#
#									Close									#
#---------------------------------------------------------------------------#

print('Bye')
mysocket.close()
station.active(False)
#station.disconnect()

    





