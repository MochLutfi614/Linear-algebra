import streamlit as st

st.set_page_config(page_title="Linear Algebra Learning", page_icon="📘", layout="wide")

# ------------------- STYLE -------------------
st.markdown(
    """
<style>
[data-testid="stSidebar"] { background: #14284b; }
[data-testid="stSidebar"] * { color: #ffffff !important; }
.hero { background: #2b62a8; padding: 2rem 2.2rem; border-radius: 14px; margin-bottom: 1.2rem; }
.hero h1 { color: #ffffff; margin: 0 0 .4rem 0; font-size: 2.2rem; }
.hero p { color: #e6eefb; margin: 0; font-size: 1.05rem; }
.card { background: #ffffff; border: 1px solid #e3e8ef; border-radius: 12px; padding: 1rem 1.2rem; }
.card .tag { font-size: .75rem; letter-spacing: .08em; color: #2b62a8; font-weight: 700; }
.card .ttl { font-size: 1.15rem; font-weight: 700; color: #14284b; margin: .2rem 0; }
.card .dsc { color: #4a5568; font-size: .92rem; }
</style>
""",
    unsafe_allow_html=True,
)

# ------------------- CONTENT -------------------
TOPICS = [
    {
        "title": "Vectors and Operations",
        "short": "Vectors as elements of a set with addition and scalar multiplication.",
        "body": """
In elementary geometry, a vector is drawn as an arrow. Linear algebra gives the word a broader meaning:
a **vector is an element of a set equipped with addition and scalar multiplication** that obey specific rules.
Coordinates, matrices, polynomials, and functions can all be vectors.

In Rⁿ the operations are done **componentwise**. The zero vector plays the same role for addition that zero
plays for ordinary numbers, and the additive inverse −u satisfies u + (−u) = 0.

Geometrically, addition composes displacements, while scalar multiplication changes length and possibly direction.
""",
        "latex": [
            r"u + v = (u_1 + v_1, \dots, u_n + v_n)",
            r"cu = (cu_1, \dots, cu_n)",
        ],
        "points": [
            "A vector is defined by the rules it follows, not by looking like an arrow.",
            "Operations in Rⁿ act component by component.",
            "Results of the operations must stay inside the same set.",
        ],
    },
    {
        "title": "Vector Space Axioms",
        "short": "The ten properties that define a real vector space.",
        "body": """
A **real vector space** is a nonempty set V with an addition V × V → V and a scalar multiplication R × V → V
satisfying ten properties for all u, v, w in V and all real scalars a, b. These rules guarantee that the
algebra we know from Rⁿ keeps working in V.

To **disprove** that a set is a vector space, one counterexample to a required axiom is enough.
To **prove** it from first principles, all ten axioms must hold. For subsets of a known vector space,
the shorter subspace test is preferable.
""",
        "latex": [],
        "points": [
            "Closure under addition and scalar multiplication are the first things to check.",
            "The operations are part of the definition, not only the set.",
            "One failed axiom settles the question.",
        ],
    },
    {
        "title": "Examples and Non-Examples",
        "short": "Where vector spaces appear, and where they fail.",
        "body": """
A vector space is determined by its **elements and operations**. R² is a plane through the origin,
R³ is ordinary three-dimensional space, and the zero space {0} has only one vector.

A line shifted away from the origin cannot be a vector space under the usual operations because it does
not contain the zero vector.

Vectors need not live in physical space: in economics a vector can be a timeline of cash flows,
in engineering a production plan, in mathematics a polynomial or a function.
""",
        "latex": [],
        "points": [
            "Lines and planes through the origin are vector spaces.",
            "Shifted lines and planes are not.",
            "Matrices and polynomials form vector spaces too.",
        ],
    },
    {
        "title": "Subspaces and the Subspace Test",
        "short": "A subset that is itself a vector space under the same operations.",
        "body": """
A subset W of a vector space V is a **subspace** if W is itself a vector space under the same operations as V.
Instead of rechecking all ten axioms, V supplies most of them automatically.

**Subspace test.** A nonempty subset W of V is a subspace if it is closed under addition and scalar multiplication.
A one-step version: for all u, v in W and all real a, b, the combination au + bv is in W.

**Why 0 is in W:** take any w in W. Closure gives 0w = 0 in W, and (−1)w = −w in W as well.

**Solution template:**
1. State the ambient space and define W.
2. Verify W is nonempty, usually by checking 0.
3. Take arbitrary u, v in W and verify closure under addition.
4. Take an arbitrary scalar c and verify closure under multiplication.
5. Conclude. To prove failure, construct one explicit counterexample.
""",
        "latex": [
            r"u, v \in W \Rightarrow u + v \in W",
            r"u \in W,\ c \in \mathbb{R} \Rightarrow cu \in W",
        ],
        "points": [
            "Always check that the zero vector belongs to W first.",
            "Closure must hold for arbitrary members, not just a few numbers.",
            "A constant that is not zero in the constraint usually means it is not a subspace.",
        ],
    },
    {
        "title": "Structural Results and Proof Thinking",
        "short": "Homogeneous systems, intersections, and unions of subspaces.",
        "body": """
The solution set of a homogeneous system Ax = 0 is **always a subspace** of Rⁿ. By contrast, Ax = b with b ≠ 0
does not contain the zero vector, so it is not a subspace.

The **intersection** of any collection of subspaces is a subspace. The **union** of two subspaces, however,
need not be a subspace.

**Common logical errors:**
- Inferring a subspace from a few successful numerical checks.
- Forgetting that a set can contain 0 and still fail closure.
- Ignoring the operations: familiar coordinates with unusual operations may not satisfy the axioms.
""",
        "latex": [
            r"A(au + bv) = aAu + bAv = 0",
        ],
        "points": [
            "Null space of a matrix is a subspace.",
            "Intersection of subspaces is a subspace.",
            "Union of subspaces usually is not.",
        ],
    },
]

AXIOMS = [
    (1, "Closure under addition", r"u + v \in V"),
    (2, "Commutativity", r"u + v = v + u"),
    (3, "Associativity of addition", r"(u + v) + w = u + (v + w)"),
    (4, "Additive identity", r"\exists\, 0 \in V:\ u + 0 = u"),
    (5, "Additive inverse", r"-u \in V,\ u + (-u) = 0"),
    (6, "Closure under scalar multiplication", r"au \in V"),
    (7, "Distributivity over vectors", r"a(u + v) = au + av"),
    (8, "Distributivity over scalars", r"(a + b)u = au + bu"),
    (9, "Compatibility", r"a(bu) = (ab)u"),
    (10, "Scalar identity", r"1u = u"),
]

FORMULAS = [
    {
        "title": "Operations in Rⁿ",
        "items": [
            ("Addition", r"u + v = (u_1 + v_1, \dots, u_n + v_n)"),
            ("Scalar multiplication", r"cu = (cu_1, \dots, cu_n)"),
            ("Zero vector", r"0 = (0, \dots, 0)"),
            ("Additive inverse", r"u + (-u) = 0"),
        ],
    },
    {
        "title": "Ten Vector Space Axioms",
        "items": [(f"{n}. {name}", f) for n, name, f in AXIOMS],
    },
    {
        "title": "Subspace Test",
        "items": [
            ("Closure under addition", r"u, v \in W \Rightarrow u + v \in W"),
            ("Closure under scalar multiplication", r"u \in W,\ c \in \mathbb{R} \Rightarrow cu \in W"),
            ("One-step version", r"u, v \in W,\ a, b \in \mathbb{R} \Rightarrow au + bv \in W"),
            ("Zero vector from closure", r"0w = 0 \in W"),
        ],
    },
    {
        "title": "Homogeneous Systems and Intersections",
        "items": [
            ("Null space is a subspace", r"\{x : Ax = 0\} \le \mathbb{R}^n"),
            ("Linearity check", r"A(au + bv) = aAu + bAv = 0"),
            ("Intersection", r"W_1, W_2 \text{ subspaces} \Rightarrow W_1 \cap W_2 \text{ subspace}"),
            ("Union (warning)", r"W_1 \cup W_2 \text{ need not be a subspace}"),
        ],
    },
    {
        "title": "Standard Examples",
        "items": [
            ("Polynomials of degree at most 2", r"P_2 = \{a + bx + cx^2 : a, b, c \in \mathbb{R}\}"),
            ("Symmetric 2×2 matrices", r"A = \begin{pmatrix} a & b \\ b & c \end{pmatrix}"),
            ("Homogeneous plane in R³", r"W = \{(x,y,z) : x + 2y - z = 0\}"),
            ("Affine set (not a subspace)", r"W = \{(x,y,z) : x + 2y - z = 5\}"),
        ],
    },
]

EXAMPLES = [
    {
        "topic": "Vectors and Operations",
        "title": "Coordinate operations in R³",
        "problem": "Let u = (2, −1, 3), v = (−4, 5, 1), and c = −2. Compute u + v and cu.",
        "steps": [
            r"u + v = (2 - 4,\ -1 + 5,\ 3 + 1) = (-2, 4, 4)",
            r"-2u = (-4, 2, -6)",
        ],
        "note": "Components are combined independently, and all results remain in R³.",
    },
    {
        "topic": "Vectors and Operations",
        "title": "A financial cash-flow vector",
        "problem": "Project 1 has cash flows u = (−100, 60, 70) and project 2 has v = (−50, 40, 30), in thousand currency units over periods 0, 1, 2. Find the combined cash flow of holding one unit of each.",
        "steps": [
            r"u + v = (-150, 100, 100)",
            r"2u = (-200, 120, 140)",
        ],
        "note": "These are linear operations on cash-flow sequences; they do not yet determine present value.",
    },
    {
        "topic": "Vectors and Operations",
        "title": "Matrices as vectors",
        "problem": "Let A = [[1, 2], [0, −1]] and B = [[3, −2], [4, 5]]. Compute A + B and 3A.",
        "steps": [
            r"A + B = \begin{pmatrix} 4 & 0 \\ 4 & 4 \end{pmatrix}",
            r"3A = \begin{pmatrix} 3 & 6 \\ 0 & -3 \end{pmatrix}",
        ],
        "note": "The results are still 2×2 real matrices, showing closure under the standard operations.",
    },
    {
        "topic": "Vector Space Axioms",
        "title": "A vector space of polynomials",
        "problem": "Consider P₂ = {a + bx + cx² : a, b, c in R} with ordinary polynomial operations. Verify closure and identify the zero and inverse.",
        "steps": [
            r"(a + bx + cx^2) + (d + ex + fx^2) = (a+d) + (b+e)x + (c+f)x^2",
            r"r(a + bx + cx^2) = ra + rbx + rcx^2",
        ],
        "note": "Sums and scalar multiples stay of degree at most 2. The zero vector is the zero polynomial, and the inverse of a + bx + cx² is −a − bx − cx². The remaining axioms follow from real-number arithmetic coefficient by coefficient, so P₂ is a vector space.",
    },
    {
        "topic": "Vector Space Axioms",
        "title": "Positive coordinates are not a vector space",
        "problem": "Let V = {(x, y) in R² : x > 0 and y > 0} with ordinary operations. Is V a vector space?",
        "steps": [
            r"u = (1, 1) \in V,\ \text{but}\ (-1)u = (-1, -1) \notin V",
        ],
        "note": "Scalar multiplication is not closed, and (0, 0) is not in V either. One failed axiom already settles the question.",
    },
    {
        "topic": "Vector Space Axioms",
        "title": "Nonstandard operations can violate an axiom",
        "problem": "On R define x ⊕ y = x + y + 1 and a ⊙ x = ax. Test the distributive axiom for a = 2, x = 0, y = 0.",
        "steps": [
            r"2 \odot (0 \oplus 0) = 2 \odot 1 = 2",
            r"(2 \odot 0) \oplus (2 \odot 0) = 0 \oplus 0 = 1",
        ],
        "note": "The two sides differ, so these operations do not define a vector space even though the set is R. The operations are part of the definition.",
    },
    {
        "topic": "Examples and Non-Examples",
        "title": "A line through the origin",
        "problem": "Consider L = {(x, y) in R² : y = 2x}. Express its elements with one parameter.",
        "steps": [
            r"(x, y) = (t, 2t) = t(1, 2),\quad t \in \mathbb{R}",
        ],
        "note": "The line passes through the origin and is closed under adding and scaling such vectors. This leads naturally to the subspace concept.",
    },
    {
        "topic": "Examples and Non-Examples",
        "title": "A shifted line",
        "problem": "Consider S = {(x, y) in R² : y = 2x + 1}. Does the origin belong to S?",
        "steps": [
            r"(0, 0):\quad 0 \neq 2(0) + 1",
        ],
        "note": "The origin is excluded, so S cannot be a vector space under ordinary coordinate operations.",
    },
    {
        "topic": "Examples and Non-Examples",
        "title": "A space of symmetric matrices",
        "problem": "Take all real symmetric 2×2 matrices. Write a generic member and show a sum is still symmetric.",
        "steps": [
            r"A = \begin{pmatrix} a & b \\ b & c \end{pmatrix},\quad B = \begin{pmatrix} d & e \\ e & f \end{pmatrix}",
            r"A + B = \begin{pmatrix} a+d & b+e \\ b+e & c+f \end{pmatrix}",
        ],
        "note": "The off-diagonal entries remain equal. Scalar multiplication preserves symmetry too, so this set is a vector space under standard matrix operations.",
    },
    {
        "topic": "Subspaces and the Subspace Test",
        "title": "A homogeneous plane in R³",
        "problem": "Let W = {(x, y, z) in R³ : x + 2y − z = 0}. Prove W is a subspace.",
        "steps": [
            r"\text{Step 1: } 0 + 2(0) - 0 = 0 \Rightarrow (0,0,0) \in W",
            r"\text{Step 2: } (x_1 + x_2) + 2(y_1 + y_2) - (z_1 + z_2) = 0 + 0 = 0",
            r"\text{Step 3: } cx_1 + 2cy_1 - cz_1 = c(x_1 + 2y_1 - z_1) = 0",
        ],
        "note": "Nonempty, closed under addition, and closed under scalar multiplication, so W is a subspace of R³.",
    },
    {
        "topic": "Subspaces and the Subspace Test",
        "title": "An affine constraint is not a subspace",
        "problem": "Let W = {(x, y, z) in R³ : x + 2y − z = 5}. Is W a subspace?",
        "steps": [
            r"(0,0,0):\quad 0 + 2(0) - 0 = 0 \neq 5",
        ],
        "note": "The zero vector is not in W, so W is not a subspace. Compare with the homogeneous equation in the previous example.",
    },
    {
        "topic": "Subspaces and the Subspace Test",
        "title": "Industrial engineering: feasible production balances",
        "problem": "A factory has a production-change vector x = (x₁, x₂, x₃) with the balance requirement x₁ + x₂ − 2x₃ = 0. Show that all balancing changes form a subspace of R³.",
        "steps": [
            r"W = \{x \in \mathbb{R}^3 : x_1 + x_2 - 2x_3 = 0\}",
        ],
        "note": "Zero production change meets the balance. If u and v satisfy the equation, so does u + v because the left side is linear; likewise for cu. Note that if actual production must be nonnegative, that extra constraint generally destroys closure under negative scalars.",
    },
    {
        "topic": "Structural Results and Proof Thinking",
        "title": "Null space of a matrix",
        "problem": "For A = [[1, 2, −1], [0, 1, 1]], describe the solutions of Ax = 0 and verify they form a subspace.",
        "steps": [
            r"x_1 + 2x_2 - x_3 = 0,\quad x_2 + x_3 = 0",
            r"x_3 = t,\ x_2 = -t,\ x_1 = 3t",
            r"x = t(3, -1, 1),\quad t \in \mathbb{R}",
        ],
        "note": "Every solution is a scalar multiple of one vector. Closure also follows from the linearity of matrix multiplication.",
    },
    {
        "topic": "Structural Results and Proof Thinking",
        "title": "Intersection of two planes",
        "problem": "Let W₁ = {(x, y, z) : x + y = 0} and W₂ = {(x, y, z) : y + z = 0}. Find the intersection and show it is a subspace.",
        "steps": [
            r"x = -y,\quad z = -y",
            r"W_1 \cap W_2 = \{t(-1, 1, -1) : t \in \mathbb{R}\}",
        ],
        "note": "Both defining equations are homogeneous. Their common solution set contains zero and is closed under linear combinations, so it is a subspace.",
    },
    {
        "topic": "Structural Results and Proof Thinking",
        "title": "Why the union may fail",
        "problem": "Let U = {(x, 0) : x in R} and W = {(0, y) : y in R}. Is U ∪ W a subspace of R²?",
        "steps": [
            r"(1,0) \in U \cup W,\quad (0,1) \in U \cup W",
            r"(1,0) + (0,1) = (1,1) \notin U \cup W",
        ],
        "note": "Closure under addition fails, so the union is not a subspace, although both axes individually are subspaces.",
    },
]

PRACTICE = [
    "For u = (3, −2) and v = (−1, 4), compute u + v, 2u − v, and −3v.",
    "Given u = (1, −1, 2) and v = (0, 3, −2), verify numerically that 2(u + v) = 2u + 2v.",
    "Find the sum (2 + 3x − x²) + (−5 + x + 4x²), and compute −2(2 + 3x − x²).",
    "Identify the zero vector and additive inverse of a generic matrix in M₂ₓ₂(R).",
    "Decide whether {(x, y) in R² : x ≥ 0} is a vector space with usual operations. Exhibit a failed axiom.",
    "Determine whether {(x, y) in R² : y = −3x} is a subspace. Use the full subspace test.",
    "Determine whether {(x, y) in R² : x + y = 7} is a subspace. Explain the decisive condition.",
    "Test W = {(x, y, z) in R³ : 2x − y + 4z = 0} for the subspace property.",
    "Decide whether the set of 2×2 diagonal matrices is a subspace of M₂ₓ₂(R). Prove your claim.",
    "Decide whether the set of polynomials p in P₂ with p(1) = 0 is a subspace. Show closure rigorously.",
    "Consider W = {(x, y, z) in R³ : x + y = 0 and y − z = 0}. Prove W is a subspace and parameterize its elements.",
    "Let A = [[1, −2, 1], [2, −4, 2]]. Solve Ax = 0 and prove the solution set is a subspace of R³.",
    "Let W₁ = {x = 0} and W₂ = {y = 0} in R³. Determine W₁ ∩ W₂ and analyze whether W₁ ∪ W₂ is a subspace.",
    "An industrial process has adjustments (x₁, x₂, x₃, x₄) with x₁ + x₂ − x₃ = 0 and x₂ − 2x₄ = 0. Prove the feasible set is a subspace and express all solutions with free parameters.",
    "A finance team considers excess-return vectors r = (r₁, r₂, r₃) with r₁ + r₂ + r₃ = 0 and r₁ − r₃ = 0. Prove the set is a subspace, parameterize it, and explain why imposing r₁ ≥ 0 would generally destroy the subspace property.",
]

# ------------------- SIDEBAR -------------------
with st.sidebar:
    st.markdown("## 📘 Linear Algebra")
    st.caption("STUDENT LEARNING PLATFORM")
    st.divider()
    page = st.radio(
        "Navigation",
        ["Dashboard", "Learning Materials", "Important Formulas", "Worked Examples", "Practice Problems"],
    )
    st.divider()
    st.markdown("**Course Overview**")
    st.write(f"{len(TOPICS)} Learning Topics")
    st.write(f"{len(FORMULAS)} Formula Sections")
    st.write(f"{len(EXAMPLES)} Worked Examples")
    st.write(f"{len(PRACTICE)} Practice Problems")
    st.divider()
    st.caption("Lecture Note 1 · Vector Spaces and Subspaces")

# ------------------- PAGES -------------------
if page == "Dashboard":
    st.markdown(
        """
<div class="hero">
<h1>Linear Algebra Learning</h1>
<p>Build your understanding of Linear Algebra, one concept at a time.</p>
</div>
""",
        unsafe_allow_html=True,
    )
    st.header("Welcome to Your Learning Space")
    st.write(
        "Explore the fundamentals of vector spaces and subspaces through clear explanations, "
        "important formulas, worked examples, and practice problems."
    )

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Learning Topics", f"{len(TOPICS):02d}")
    c2.metric("Formula Sections", f"{len(FORMULAS):02d}")
    c3.metric("Worked Examples", f"{len(EXAMPLES):02d}")
    c4.metric("Practice Problems", f"{len(PRACTICE):02d}")

    st.divider()
    st.subheader("Explore Learning Topics")
    cols = st.columns(2)
    for i, t in enumerate(TOPICS):
        with cols[i % 2]:
            st.markdown(
                f"""
<div class="card">
<div class="tag">TOPIC {i + 1:02d}</div>
<div class="ttl">{t['title']}</div>
<div class="dsc">{t['short']}</div>
</div>
""",
                unsafe_allow_html=True,
            )
            st.write("")

    st.subheader("Learning Objectives")
    st.markdown(
        """
After studying this material you should be able to:
1. Distinguish vectors from their geometric representations.
2. Define vector spaces over the real numbers.
3. Explain the ten axioms and use them to recognize valid and invalid examples.
4. Apply the subspace test rigorously.
5. Interpret subspaces in coordinate geometry and applications.
6. Present mathematical proofs with clear assumptions and conclusions.
"""
    )

elif page == "Learning Materials":
    st.title("Learning Materials")
    names = [f"{i + 1}. {t['title']}" for i, t in enumerate(TOPICS)]
    choice = st.selectbox("Choose a topic", names)
    t = TOPICS[names.index(choice)]

    st.header(t["title"])
    st.markdown(t["body"])

    if t["title"] == "Vector Space Axioms":
        st.subheader("The Ten Axioms")
        for n, name, f in AXIOMS:
            a, b = st.columns([2, 3])
            a.write(f"**{n}. {name}**")
            b.latex(f)
    else:
        for f in t["latex"]:
            st.latex(f)

    st.subheader("Key Points")
    for p in t["points"]:
        st.markdown(f"- {p}")

    rel = [e for e in EXAMPLES if e["topic"] == t["title"]]
    if rel:
        st.info(f"This topic has {len(rel)} worked example(s). Open the Worked Examples page to see them.")

elif page == "Important Formulas":
    st.title("Important Formulas")
    for sec in FORMULAS:
        st.subheader(sec["title"])
        for label, f in sec["items"]:
            a, b = st.columns([2, 3])
            a.write(f"**{label}**")
            b.latex(f)
        st.divider()

elif page == "Worked Examples":
    st.title("Worked Examples")
    filt = st.selectbox("Filter by topic", ["All topics"] + [t["title"] for t in TOPICS])
    shown = 0
    for i, e in enumerate(EXAMPLES, start=1):
        if filt != "All topics" and e["topic"] != filt:
            continue
        shown += 1
        with st.expander(f"Example {i}. {e['title']}"):
            st.markdown(f"**Problem.** {e['problem']}")
            st.markdown("**Solution.**")
            for s in e["steps"]:
                st.latex(s)
            st.markdown(f"**Interpretation.** {e['note']}")
    if shown == 0:
        st.write("No examples for this topic.")

elif page == "Practice Problems":
    st.title("Practice Problems")
    st.write(
        "Solve without software. Justify each conclusion by an axiom, a counterexample, "
        "or a complete subspace proof. Problems get harder as you go."
    )
    for i, p in enumerate(PRACTICE, start=1):
        st.markdown(f"**{i}.** {p}")

st.divider()
st.caption("Linear Algebra Learning · Based on Lecture Note 1: Vector Spaces and Subspaces")