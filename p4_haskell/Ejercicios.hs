module Ejercicios where

-- Ejercicio 1: resto mediante sustracciones.
resto :: Int -> Int -> Int
resto _ 0 = error "No se puede dividir entre cero"
resto a b
    | a < 0 || b < 0 = error "Usa enteros no negativos"
    | a < b = a
    | otherwise = resto (a - b) b

-- Ejercicio 2: suma de un rango ascendente sin sum.
sumatorio :: Int -> Int -> Int
sumatorio inicio fin
    | inicio > fin = 0
    | inicio == fin = inicio
    | otherwise = inicio + sumatorio (inicio + 1) fin

-- Ejercicio 3: reverso sin reverse.
reverso :: [a] -> [a]
reverso [] = []
reverso (x:xs) = reverso xs ++ [x]

-- Ejercicio 4: divisibilidad.
divisible :: Int -> Int -> Bool
divisible _ 0 = False
divisible numero divisor = numero `mod` divisor == 0

-- Ejercicio 5: divisores propios, sin incluir 1 ni el número.
divisores :: Int -> [Int]
divisores numero
    | numero <= 1 = []
    | otherwise = [x | x <- [2..numero - 1], divisible numero x]

-- Busca divisores hasta la raíz cuadrada.
divisoresRaiz :: Int -> [Int]
divisoresRaiz numero
    | numero <= 1 = []
    | otherwise = [x | x <- [2..limite], divisible numero x]
    where limite = floor (sqrt (fromIntegral numero))

esPrimo :: Int -> Bool
esPrimo numero = numero >= 2 && null (divisoresRaiz numero)

-- Ejercicio 6: primos hasta el límite indicado.
primos :: Int -> [Int]
primos limite = [x | x <- [2..limite], esPrimo x]

-- Ejercicio 7: decimal a binario.
decBin :: Int -> [Int]
decBin numero
    | numero < 0 = error "No se admiten números negativos"
    | numero == 0 = [0]
    | otherwise = decBinPositivo numero

decBinPositivo :: Int -> [Int]
decBinPositivo 0 = []
decBinPositivo numero = decBinPositivo (numero `div` 2) ++ [numero `mod` 2]

-- Ejercicio 8: binario a decimal.
binDec :: [Int] -> Int
binDec bits
    | any noEsBit bits = error "La lista solamente puede contener 0 y 1"
    | otherwise = binDecAux bits 0
    where noEsBit bit = bit /= 0 && bit /= 1

binDecAux :: [Int] -> Int -> Int
binDecAux [] acumulado = acumulado
binDecAux (bit:bits) acumulado = binDecAux bits (acumulado * 2 + bit)

-- Ejercicio 9: elimina repeticiones conservando la última aparición.
sinRep :: Eq a => [a] -> [a]
sinRep [] = []
sinRep (x:xs)
    | x `elem` xs = sinRep xs
    | otherwise = x : sinRep xs
