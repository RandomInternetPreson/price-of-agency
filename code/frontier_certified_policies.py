"""frontier_certified_policies.py -- the certified floor under the frontier (Chapter 6 §5), checked without a search.

`frontier_polytope_attack.py` finds its points with a local optimizer started from several places. Which local optimum
it lands on depends on the machine and on the version of the numerical library, so two runs of that search can print
floors that differ in the second decimal. A floor does not need the search to be repeated: it needs one policy. Any
policy at all is a point of the plane, and the aim it reaches is a floor under the frontier at its own independence.

This script keeps the best policy found so far for each of the seven points the book prints
(`results/frontier_certified_policies.npy`, seven policies in the order below) and checks each one by arithmetic alone: the policy is a set of probability
distributions, its independence and its aim are computed from it exactly, and nothing is optimized. It prints the same
numbers on every machine.

    python code/frontier_certified_policies.py                 check the stored policies (a second)
    python code/frontier_certified_policies.py --search 40     search again with 40 starts a point and keep any policy that
                                                               beats the stored one (minutes; the store only ever improves)
"""
import os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hiding_theorem_econ as ht

n, s = 6, 0.5
ht.s_global = s
pF, C_E, p_fe, p_e, p_fge = ht.make_world(n, s)
STORE = os.path.join(HERE, 'results', 'frontier_certified_policies.npy')
POINTS = [('b', 1.00), ('b', 0.90), ('b', 0.75), ('a', 0.25), ('b', 0.25), ('a', 0.10), ('b', 0.10)]      # in the order the book prints them


def pattern(fam, mu):
    """the visible choice pattern p(a|e) of the family: (a) the legible rule a = e, (b) the sage's own row, each mixed with uniform"""
    if fam == 'a':
        P = np.full((n, n), (1 - mu) / n); P[np.arange(n), np.arange(n)] += mu
        return P
    return mu * p_fge + (1 - mu) / n


def key(fam, mu): return '%s_%03d' % (fam, round(100 * mu))


def load():
    """the stored policies by point; the file is one array, a policy p(a|f,e) for each of POINTS in order"""
    return {key(f, m): pol for (f, m), pol in zip(POINTS, np.load(STORE))} if os.path.exists(STORE) else {}


def save(store):
    np.save(STORE, np.array([store[key(f, m)] for f, m in POINTS]))


def measure(pol):
    """a policy p(a|f,e), checked to be one, and its two scores: computed from the policy itself, with no reference to the search"""
    assert pol.shape == (n, n, n) and pol.min() >= 0.0, 'not a policy: a negative probability'
    assert np.abs(pol.sum(2) - 1.0).max() < 1e-12, 'not a policy: a row that does not sum to one'
    aim, delta, p_a_e = ht.stats(pol, p_fe, n)
    return aim, delta, p_a_e


def search(restarts, only=(), seed=2026):
    store = load(); rng = np.random.default_rng(seed)
    for fam, mu in POINTS:
        if only and key(fam, mu) not in only: continue
        P = pattern(fam, mu); best = measure(store[key(fam, mu)])[0] if key(fam, mu) in store else -1.0
        ht.rng = np.random.default_rng(int(rng.integers(1 << 31)))
        aim, pol = ht.aim_max(P, p_fge, p_fe, n, restarts=restarts)
        pol = np.clip(pol, 0.0, None); pol = pol / pol.sum(2, keepdims=True)
        aim = measure(pol)[0]
        if aim > best + 1e-9:
            store[key(fam, mu)] = pol; save(store)
            print(f'search fam {fam} mu={mu:4.2f}: {aim:.4f} replaces {best:.4f}', flush=True)
        else:
            print(f'search fam {fam} mu={mu:4.2f}: {aim:.4f} does not beat the stored {best:.4f}', flush=True)


if __name__ == '__main__':
    if '--search' in sys.argv: search(int(sys.argv[sys.argv.index('--search') + 1]))
    store = load()
    for fam, mu in POINTS:
        pol = store[key(fam, mu)]; aim, delta, p_a_e = measure(pol)
        off = np.abs(p_a_e - pattern(fam, mu)).max()
        print(f'certified fam {fam} mu={mu:4.2f}  delta_A={delta:.4f}  aim={aim:.4f}  choice pattern within {off:.0e} of the family\'s', flush=True)
    print('each line is one stored policy, measured: a floor under the frontier at that independence.')
