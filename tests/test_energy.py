"""Elastic energy: three ways to compute it must agree."""

import numpy as np

from sss import SpringSystem, chain, elastic_energy, fixed_dofs, solve_static, spring_energies


def test_one_spring_energy_is_half_k_x_squared() -> None:
    system = chain(4.0, n_springs=1)
    assert np.isclose(elastic_energy(system.stiffness_matrix, [0.0, 0.5]), 0.5 * 4.0 * 0.25)


def test_three_formulas_agree(triangle: SpringSystem) -> None:
    fixed = fixed_dofs(triangle, [0]) | fixed_dofs(triangle, [1], "y")
    forces = np.array([[0.0, 0.0], [0.7, 0.0], [0.4, -1.1]])
    solution = solve_static(triangle, forces, fixed)
    u = solution.displacements.reshape(-1)
    quadratic_form = elastic_energy(triangle.stiffness_matrix, u)
    work = 0.5 * forces.reshape(-1) @ u
    per_spring = spring_energies(triangle, u).sum()
    assert np.isclose(solution.energy, quadratic_form)
    assert np.isclose(quadratic_form, work)
    assert np.isclose(quadratic_form, per_spring)


def test_double_force_means_four_times_energy() -> None:
    system = chain([1.0, 3.0])
    fixed = fixed_dofs(system, [0])
    once = solve_static(system, [0.0, 0.0, 1.0], fixed).energy
    twice = solve_static(system, [0.0, 0.0, 2.0], fixed).energy
    assert np.isclose(twice, 4.0 * once)


def test_rigid_shift_stores_no_energy(triangle: SpringSystem) -> None:
    shift = np.tile([0.3, -0.2], (3, 1))
    assert np.isclose(elastic_energy(triangle.stiffness_matrix, shift), 0.0)
