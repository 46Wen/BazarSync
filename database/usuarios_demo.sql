-- Usuarios de demostración (uno por rol) para probar la aplicación en local.
-- Contraseñas en claro SOLO para la demo; en la BD se guardan con hash bcrypt.
--   propietario_demo / Propietario123
--   empleado_demo    / Empleado123
--   cliente_demo     / Cliente123
USE BazarSync;

INSERT INTO usuarios (`ID de Usuario`, `Nombre`, `Contrasena`, `Permisos`, `Email`) VALUES
('PD0001', 'propietario_demo', '$2b$12$V41JgpgsmsZ1NSQf9ZhSb.OzHm5WYYHgEs5LfLc3I8nl7mjCGppJK', 'Propietario', 'propietario@demo.local'),
('ED0001', 'empleado_demo',    '$2b$12$B5TE8BbTvbsKjICwz8ZeB.gi.0Hlh86.ef9CfWKMFCTy93PaJq1Ua', 'Empleado',    'empleado@demo.local'),
('CD0001', 'cliente_demo',     '$2b$12$ztNW1Z9dyjzRbl5vM7M79ulKIJQ/5XB6pqQBQYzvLJlsPJ/N4g/xm', 'Cliente',     'cliente@demo.local');
