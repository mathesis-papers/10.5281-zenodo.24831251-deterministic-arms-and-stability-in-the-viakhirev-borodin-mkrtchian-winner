from fractions import Fraction
from itertools import product
from math import prod


def binary(up_value, up_probability):
    down_probability = 1 - up_probability
    return ((up_value, up_probability),
            (-up_value * up_probability / down_probability, down_probability))


def moments(arms):
    assert all(sum(value * weight for value, weight in arm) == 0 for arm in arms)
    variance = sum(weight * value**2 for arm in arms for value, weight in arm)
    maximum = sum(max(value for value, _ in configuration) *
                  prod(weight for _, weight in configuration)
                  for configuration in product(*arms))
    return maximum, variance


def cascade(size, scale):
    return tuple(binary(index * scale, Fraction(1, index + 1))
                 for index in range(1, size))


def main():
    zero = ((Fraction(0), Fraction(1)),)
    binary_grid = tuple(binary(Fraction(up), probability)
                        for up in (1, 2)
                        for probability in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)))
    strict_cases = 0
    for size in range(2, 6):
        for arms in product(binary_grid, repeat=size):
            maximum, variance = moments(arms)
            assert 0 <= maximum and maximum**2 < Fraction(size - 1, 2 * size) * variance
            strict_cases += 1
    equality_cases = 0
    floor_cases = 0
    perturbations = 0
    for size in range(2, 11):
        for scale in (Fraction(1, 3), Fraction(1), Fraction(7, 5)):
            family = cascade(size, scale)
            maximum, variance = moments((zero,) + family)
            assert maximum == (size - 1) * scale / 2
            assert variance == size * (size - 1) * scale**2 / 2
            assert maximum**2 == Fraction(size - 1, 2 * size) * variance
            equality_cases += 1
            for fraction in (Fraction(1, 2), Fraction(1, 4), Fraction(1, 16)):
                epsilon = fraction * scale
                perturbed_maximum, perturbed_variance = moments(
                    (binary(epsilon, Fraction(1, 2)),) + family)
                assert perturbed_maximum == maximum
                assert perturbed_variance == variance + epsilon**2
                assert perturbed_maximum**2 < Fraction(size - 1, 2 * size) * perturbed_variance
                perturbations += 1
            if size >= 3:
                maximum, variance = moments((zero, zero) + family[:-1])
                assert maximum**2 == Fraction(size - 2, 2 * (size - 1)) * variance
                assert maximum**2 < Fraction(size - 1, 2 * size) * variance
                floor_cases += 1
    print(f'Strict inequality for {strict_cases} ordered nondegenerate binary families (2–5 arms).')
    print(f'Equality for {equality_cases} cascades with one zero arm (2–10 arms).')
    print(f'Strict inequality for {floor_cases} shortened cascades with two zero arms (3–10 arms).')
    print(f'Unchanged expected maximum and increased variance in {perturbations} perturbed cascades (2–10 arms).')


if __name__ == '__main__':
    main()
