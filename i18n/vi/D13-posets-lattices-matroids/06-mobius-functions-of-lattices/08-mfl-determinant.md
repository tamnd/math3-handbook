---
title: "Một định thức trên một dàn"
source: content/D13-posets-lattices-matroids/06-mobius-functions-of-lattices/08-mfl-determinant.md
source_hash: "1a8c0ed0"
translator: agent
reviewed_by: ""
---

Năm 1875, H. J. S. Smith tính định thức của ma trận gồm các ước chung lớn nhất $\gcd(i, j)$ với $1 \le i, j \le n$ [@smith1875b]. Hàm Möbius biến việc này thành một phép tính ngắn, và phép tính đó đúng trong mọi dàn hữu hạn. Không mục nào sau này dùng mục này.

::: proposition prop:mfl-determinant (Định thức của một ma trận giao) {lean="none: Mathlib has `Matrix.det` and `IncidenceAlgebra.mu`, but not this result; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Cho $L$ là một dàn hữu hạn, cho $S \subseteq L$ là một tập dưới, và cho $f : L \to \mathbb{Q}$. Với $x \in L$, đặt $g(x) = \sum_{y \le x} \mu(y, x) \, f(y)$. Khi đó

$$ \det \bigl[ f(x \wedge y) \bigr]_{x, y \in S} = \prod_{x \in S} g(x) . $$ {#eq:mfl-determinant}
:::

::: proof
Theo @thm:mob-inversion-below, $f(z) = \sum_{w \le z} g(w)$ với mỗi $z$. Với $x, y \in S$, một phần tử $w$ nằm dưới $x \wedge y$ khi và chỉ khi $w \le x$ và $w \le y$, và khi đó $w \in S$. Vậy

$$ f(x \wedge y) = \sum_{w \in S} \zeta(w, x) \, g(w) \, \zeta(w, y) . $$

Đẳng thức này nói rằng ma trận là $Z^{\mathsf{T}} D Z$, trong đó $Z = [\zeta(w, x)]_{w, x \in S}$ và $D$ là ma trận đường chéo với các phần tử $g(w)$. Liệt kê $S$ theo một mở rộng tuyến tính. Khi đó $Z$ là ma trận tam giác trên với các số một trên đường chéo, nên $\det Z = 1$, và $\det D = \prod_{w \in S} g(w)$.
:::

Tập rỗng $S$ cho ma trận rỗng, có định thức bằng $1$, và một tích rỗng. Thêm vào một nửa dàn giao hữu hạn một phần tử trên cùng mới, ta được một dàn, và các phần tử cũ lập thành một tập dưới của dàn đó. Vậy @prop:mfl-determinant đúng cho mọi nửa dàn giao hữu hạn. Với trường hợp của Smith, sắp các số nguyên dương theo quan hệ chia hết, sao cho $x \wedge y = \gcd(x, y)$. Tập $S = [n]$ là một tập dưới của dàn các ước của $n!$. Lấy $f(k) = k$. Theo @prop:mob-totient-sum, $k = \sum_{d \mid k} \varphi(d)$, trong đó $\varphi$ là hàm phi Euler. Theo @thm:mob-inversion-below, $g = \varphi$, và

$$ \det \bigl[ \gcd(i, j) \bigr]_{i, j = 1}^{n} = \varphi(1) \, \varphi(2) \cdots \varphi(n) . $$ {#eq:mfl-smith}

Với $n = 5$, giá trị này là $1 \cdot 1 \cdot 2 \cdot 2 \cdot 4 = 16$. Hàm `MeetDet` của `examples/D13/mobiuslat` tính trực tiếp định thức, và các phép thử so sánh nó với @eq:mfl-determinant trên mỗi dàn có nhiều nhất 6 phần tử, và với @eq:mfl-smith khi $n \le 12$.

::: check chk:mfl-determinant

1. Tính trực tiếp $\det [\gcd(i, j)]_{i, j = 1}^{3}$, và so sánh với @eq:mfl-smith.
2. Với xích $0 < 1 < 2$, viết ma trận của @eq:mfl-determinant và ba giá trị $g(x)$.
:::
