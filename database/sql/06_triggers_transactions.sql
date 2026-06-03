-- Projet Bloc 1 : Olist Data Platform
-- Exemple de transaction et de trigger


-- 1. Table d'audit


DROP TABLE IF EXISTS audit_orders_status;

CREATE TABLE audit_orders_status (
    audit_id SERIAL PRIMARY KEY,
    order_id VARCHAR(50),
    old_status VARCHAR(50),
    new_status VARCHAR(50),
    changed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- 2. Fonction trigger

CREATE OR REPLACE FUNCTION log_order_status_change()
RETURNS TRIGGER AS $$
BEGIN
    IF OLD.order_status IS DISTINCT FROM NEW.order_status THEN
        INSERT INTO audit_orders_status (
            order_id,
            old_status,
            new_status
        )
        VALUES (
            OLD.order_id,
            OLD.order_status,
            NEW.order_status
        );
    END IF;

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;


-- 3. Trigger sur la table orders


DROP TRIGGER IF EXISTS trg_order_status_change ON orders;

CREATE TRIGGER trg_order_status_change
AFTER UPDATE OF order_status
ON orders
FOR EACH ROW
EXECUTE FUNCTION log_order_status_change();


-- 4. Exemple de transaction contrôlée


BEGIN;

UPDATE orders
SET order_status = 'delivered'
WHERE order_id = (
    SELECT order_id
    FROM orders
    WHERE order_status IS NOT NULL
    LIMIT 1
);

-- Vérification de l'audit
SELECT *
FROM audit_orders_status
ORDER BY changed_at DESC
LIMIT 5;

ROLLBACK;

-- Le ROLLBACK permet de démontrer la transaction
-- sans modifier durablement les données du projet.