# MATH151 formula and decision guide

Use after attempting problems. The complete lesson notes and original source PDFs supply worked derivations.

## Foundations
- Domain: exclude zero denominators and negative radicands of real even roots; logs require positive arguments. Range: achievable outputs. For an inverse, swap x and y, solve, restrict to a one-to-one domain.
- a^m a^n=a^(m+n); (a^m)^n=a^(mn); log_a(uv)=log_a u+log_a v for u,v>0; ln(e^x)=x. Radians: π radians=180°; sin²+cos²=1; 1+tan²=sec².

## Limits and derivatives
- Try substitution, then factor/conjugate; Squeeze if bounded oscillation. Two-sided finite limit requires matching one-sided limits. Continuous iff limit equals defined value. IVT: continuity on closed interval.
- L’Hôpital: for 0/0 or ∞/∞, differentiability nearby, g′≠0, derivative ratio has appropriate limit; transform other indeterminate forms first.
- Derivative definition lim(h→0)[f(x+h)−f(x)]/h. Power nx^(n−1), product u′v+uv′, quotient (u′v−uv′)/v², chain f′(g)g′. Differentiate again for acceleration/concavity.
- sin→cos; cos→−sin; tan→sec²; cot→−csc²; sec→sec tan; csc→−csc cot. e^u→e^u u′; a^u→a^u ln(a)u′; ln|u|→u′/u.
- arcsin u→u′/√(1−u²), arccos negative; arctan u→u′/(1+u²), arccot negative under decreasing convention; arcsec u→u′/(|u|√(u²−1)), arccsc negative. Respect domains.
- Related rates: differentiate relationship in time before substitution. MVT: continuity closed, differentiability open, f′(c)=(f(b)−f(a))/(b−a); Rolle additionally f(a)=f(b).
- Linearization L(x)=f(a)+f′(a)(x−a); dy=f′(x)dx. Newton x_next=x−f(x)/f′(x) where derivative nonzero.
- Curve sketch: domain, intercepts, symmetry, limits/asymptotes, critical numbers, first derivative sign, second derivative sign, extrema, inflections. Closed interval extrema: compare endpoints and critical values. Optimization: objective + constraint + feasible domain + compare candidates.

## Integration
- ∫x^n dx=x^(n+1)/(n+1)+C (n≠−1); ∫dx/x=ln|x|+C; ∫e^x dx=e^x+C; ∫a^x dx=a^x/ln a+C. ∫sin x=−cos x+C; ∫cos x=sin x+C; ∫sec²x=tan x+C; ∫csc²x=−cot x+C; ∫sec x tan x=sec x+C; ∫csc x cot x=−csc x+C. All integrands multiplied by dx.
- FTC: ∫_a^b f=F(b)−F(a); derivative of ∫_a^g(x) f(t)dt=f(g(x))g′(x) for continuous f. Average value=(1/(b−a))∫_a^b f. Riemann sum Σ f(x_i*)Δx_i. Area is nonnegative; split crossings and use upper−lower or right−left.
- Substitution u=g(x), du=g′(x)dx; replace all factors and change bounds if definite. ln x=∫_1^x dt/t. ∫du/(1+u²)=arctan u+C; ∫du/√(1−u²)=arcsin u+C.
- Parts ∫u dv=uv−∫v du. Repeat when polynomial degree decreases; isolate cyclic integral. Trig powers: save an odd sine/cosine factor; otherwise half-angle; tan/sec use 1+tan²=sec².
- Radical substitutions: √(a²−x²): x=a sinθ; √(a²+x²): x=a tanθ; √(x²−a²): x=a secθ, with valid branches and signs. Convert dx, back-substitute or change bounds.
- Rational integration: long division if improper; factor denominator; each linear power A_k/(x−r)^k; irreducible quadratic powers (B_k x+C_k)/q(x)^k; solve coefficient equations.
- Improper integrals: replace infinite bounds and singularities by limits, split interior singularities, each part finite. ∫_1^∞ x^(−p) converges iff p>1; ∫_0^1 x^(−p) converges iff p<1.

## Series
- Sequence limit finite means convergence. Bounded monotone sequence converges. Series is limit of partial sums. If a_n does not tend to 0, series diverges; zero limit alone does not imply convergence.
- Geometric Σ ar^n from n=0: a/(1−r) if |r|<1. p-series Σ1/n^p converges iff p>1. Direct comparison for nonnegative terms: smaller than convergent or larger than divergent; limit comparison ratio in (0,∞) gives same behavior.
- Alternating: magnitudes eventually decrease to zero; error ≤ next magnitude. Absolute convergence implies convergence; conditional convergence means convergent but absolute series divergent.
- Ratio L=lim|a_(n+1)/a_n|; root L=lim |a_n|^(1/n). L<1 absolute convergence, L>1 divergence, L=1 inconclusive. Check hypotheses before using any test.
