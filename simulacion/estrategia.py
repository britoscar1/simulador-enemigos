class Estrategia:
    @staticmethod
    def optimizar_ataque(enemigos, capacidad_riesgo):
        """
        Aplica Programacion Dinamica (Problema de la Mochila 0/1).
        Retorna indices de los enemigos seleccionados.
        """
        n = len(enemigos)
        pesos = []
        valores = []

        # 1. Desglosar datos
        for e in enemigos:
            p, v = e.obtener_datos_estrategia()
            pesos.append(p)
            valores.append(v)

        # 2. Crear Tabla DP
        dp = [[0 for _ in range(capacidad_riesgo + 1)] for _ in range(n + 1)]

        # 3. Llenar la tabla
        for i in range(1, n + 1):
            peso_item = pesos[i-1]
            valor_item = valores[i-1]

            for w in range(capacidad_riesgo + 1):
                if peso_item <= w:
                    opcion_no = dp[i-1][w]
                    opcion_si = valor_item + dp[i-1][w - peso_item]
                    dp[i][w] = max(opcion_no, opcion_si)
                else:
                    dp[i][w] = dp[i-1][w]

        # 4. Recuperar la seleccion
        seleccionados_indices = []
        w_actual = capacidad_riesgo
        
        for i in range(n, 0, -1):
            # Si el valor cambio respecto a la fila superior, fue seleccionado
            if dp[i][w_actual] != dp[i-1][w_actual]:
                seleccionados_indices.append(i-1)
                w_actual -= pesos[i-1]

        return seleccionados_indices