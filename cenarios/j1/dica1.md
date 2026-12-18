**Dica 1: onde olhar.** Compare o total por status: `SELECT status, SUM(valor) FROM dw.fato_pedido GROUP BY status;`. A view da IA soma **todos** os status; o glossário só conta um deles.
