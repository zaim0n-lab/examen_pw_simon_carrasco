from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        #OBTENEMOS LA EDAD 
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['tarros_comprar'])
        
        #ESTABLECEMOS EL PRECIO FIJO DE CADA TARRO DE PINTURA
        precio_unitario = 9000

        #ESTABLECEMOS EL PRECIO BASE EN 0 ANTES DEL CALCULO
        # LO MISMO CON EL DESCUENTO
        descuento_aplicado = 0
        total = 0

        if edad <18:
            descuento = 0
            precio_final=cantidad*precio_unitario
            return render_template(
                'ejercicio1.html', 
                nombre_comprador=nombre, 
                descuento_aplicado = f"{descuento}%",
                total_sin_desc=precio_final, 
                total_pagar= precio_final
            )
            
        elif edad >=18 and edad <= 30:
            descuento = 0.15
            precio_neto = cantidad * precio_unitario
            precio_final =  precio_neto - (precio_neto*descuento)
            return render_template(
                'ejercicio1.html',
                nombre_comprador = nombre,
                descuento_aplicado = f"{descuento*100}%",
                total_sin_desc = precio_neto,
                total_pagar = precio_final

            )
            

        elif edad >30:
            descuento = 0.25
            precio_neto = cantidad * precio_unitario
            precio_final =  precio_neto - (precio_neto*descuento)
            return render_template(
                'ejercicio1.html',
                nombre_comprador = nombre,
                descuento_aplicado = f"{descuento*100}%",
                total_sin_desc = precio_neto,
                total_pagar = precio_final
            )
    elif request.method == 'GET':
        return render_template('ejercicio1.html')


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicios2():
    if request.method =='POST':
        usuario = request.form['user']
        password = request.form['pass']
        if usuario == 'juan' and password == 'admin':
            return render_template(
                'ejercicio2.html', 
                nombre_usuario = usuario, 
                rol='Administrador', 
                estado_sesion = True
            )
        elif usuario == 'pepe' and password == 'user':
            return render_template(
                'ejercicio2.html',
                nombre_usuario=usuario,
                rol='Usuario',
                estado_sesion=True
            )
        else:
            return render_template(
                'ejercicio2.html',
                estado_sesion=False
            )
    elif request.method == 'GET':
        return render_template('ejercicio2.html')

if __name__ =='__main__':
    app.run(debug=True,
    port=5001)


    """ CONDICIONES

    PRECIO DEL TARRO -> 9000

    DESCUENTO < 18 AÑOS -> SIN DESCUENTO
    
    DESCUENTO >= 18 AÑOS AND <= 30 AÑOS -> DESC 15%

    DESCUENTO > 30 AÑOS -> 25%

    
    SE DEBE IMPRIMIR
    -> NOMBRE DEL CLIENTE:
    -> TOTAL SIN DESCUENTO:
    -> EL DESCUENTO ES: 
    -> EL TOTAL A PAGAR ES: 

    """
