---
title: "Bài tập"
source: content/A14-lattices-universal-algebra/09-congruence-distributivity-jonsson/exercises.md
source_hash: "27f3c5ac"
translator: agent
reviewed_by: ""
---

::: exercise exr:jns-s4 {level=1}
Cho $A$ là một đại số có tương đẳng phân phối và $\theta \in \operatorname{Con} A$. Hãy dùng @prop:alc-correspondence để chứng minh rằng $A/\theta$ có tương đẳng phân phối. Sau đó hãy dùng @exr:alc-group-class để chứng minh rằng nhóm đối xứng $S_4$ có tương đẳng phân phối, còn nhóm con $V = \{1, (12)(34), (13)(24), (14)(23)\}$ của nó thì không. Vậy một đại số con của một đại số có tương đẳng phân phối không nhất thiết có tương đẳng phân phối.
:::

::: exercise exr:jns-rings-not-cd {level=1}
Cho $R = \mathbb{F}_2[x, y]/(x^2, xy, y^2)$, và cho $M$ là iđêan của $R$ sinh bởi các lớp $\bar{x}$ và $\bar{y}$. Chứng minh rằng mỗi nhóm con cộng của $M$ là một iđêan của $R$. Suy ra rằng các iđêan của $R$ chứa trong $M$ lập thành một dàn đẳng cấu với $M_3$. Hãy dùng @prop:alc-rings-ideals để chứng minh rằng $R$ không có tương đẳng phân phối.
:::

::: exercise exr:jns-median-majority {level=1}
Cho $m$ là trung vị của @prop:jns-majority-cd, và cho $m' = (x \vee y) \wedge (x \vee z) \wedge (y \vee z)$. Chứng minh rằng $m'$ là một hạng thức đa số cho các dàn, và $m \le m'$ trong mỗi dàn. Hãy tìm các phần tử của $M_3$ và của $N_5$ tại đó $m$ và $m'$ nhận các giá trị khác nhau. Sau đó hãy dùng @exr:mdi-median và @thm:mdi-birkhoff-criterion để chứng minh rằng một dàn thỏa mãn $m \approx m'$ khi và chỉ khi nó phân phối.
:::

::: exercise exr:jns-principal-filter {level=1}
Cho $(A_i)_{i \in I}$ là các đại số của cùng một ngôn ngữ, cho $J_0$ là một tập con khác rỗng của $I$, và cho $\mathcal{F} = \{ J \subseteq I : J_0 \subseteq J \}$. Chứng minh rằng $\mathcal{F}$ là một bộ lọc và $\theta_{\mathcal{F}} = \theta_{J_0}$. Suy ra rằng $\prod_{i \in I} A_i / \mathcal{F} \cong \prod_{i \in J_0} A_i$. Chứng minh rằng $\mathcal{F}$ là một siêu lọc khi $J_0 = \{i_0\}$, và suy ra rằng $\mathcal{K} \subseteq \mathsf{P}_{\mathrm{u}}(\mathcal{K})$ với mỗi lớp $\mathcal{K}$.
:::

::: exercise exr:jns-finitely-many-subvarieties {level=2}
Cho $\mathcal{K}$ là một tập hữu hạn các đại số hữu hạn sao cho $\mathsf{V}(\mathcal{K})$ có tương đẳng phân phối. Cho $C_1, \dots, C_r$ là các thành viên bất khả quy trực tiếp con của $\mathsf{HS}(\mathcal{K})$, mỗi lớp đẳng cấu một thành viên. Chứng minh rằng mỗi đa tạp con $\mathcal{W}$ của $\mathsf{V}(\mathcal{K})$ là đa tạp sinh bởi các $C_j$ nằm trong $\mathcal{W}$. Suy ra rằng $\mathsf{V}(\mathcal{K})$ có nhiều nhất $2^r$ đa tạp con. Hãy tìm mọi đa tạp con của $\mathsf{V}(N_5)$.
:::

::: exercise exr:jns-bounded-size {level=2}
Cho $N \ge 1$. Cho $\mathcal{K}$ là một lớp các đại số của cùng một ngôn ngữ, mỗi đại số có nhiều nhất $N$ phần tử, sao cho $\mathsf{V}(\mathcal{K})$ có tương đẳng phân phối.

1. Chứng minh rằng mỗi siêu tích của các thành viên của $\mathcal{K}$ có nhiều nhất $N$ phần tử. Hãy dùng sự kiện: nếu $\lVert a = b \rVert \notin \mathcal{U}$ thì phần bù của $\lVert a = b \rVert$ nằm trong $\mathcal{U}$.
2. Suy ra rằng mỗi thành viên bất khả quy trực tiếp con của $\mathsf{V}(\mathcal{K})$ có nhiều nhất $N$ phần tử.
3. Giả sử ngôn ngữ hữu hạn. Chứng minh rằng, sai khác một đẳng cấu, $\mathsf{V}(\mathcal{K})$ chỉ có hữu hạn thành viên bất khả quy trực tiếp con.
:::

::: exercise exr:jns-subvariety-lattice {level=3 source=jonsson1967}
Cho $\mathcal{V}$ là một đa tạp có tương đẳng phân phối, và cho $\mathcal{W}_1$ và $\mathcal{W}_2$ là các đa tạp con của $\mathcal{V}$. Viết $\mathcal{W}_1 \vee \mathcal{W}_2$ thay cho $\mathsf{V}(\mathcal{W}_1 \cup \mathcal{W}_2)$.

1. Cho $C = \prod_{i \in I} A_i / \mathcal{U}$ với mỗi $A_i$ nằm trong $\mathcal{W}_1 \cup \mathcal{W}_2$. Cho $J \in \mathcal{U}$. Chứng minh rằng $\mathcal{U}_J = \{ K \in \mathcal{U} : K \subseteq J \}$ là một siêu lọc trên $J$ và $C \cong \prod_{i \in J} A_i / \mathcal{U}_J$. Suy ra rằng $C \in \mathcal{W}_1$ hoặc $C \in \mathcal{W}_2$.
2. Chứng minh rằng mỗi thành viên bất khả quy trực tiếp con của $\mathcal{W}_1 \vee \mathcal{W}_2$ nằm trong $\mathcal{W}_1$ hoặc trong $\mathcal{W}_2$.
3. Với một đa tạp con $\mathcal{W}$, cho $\operatorname{Si}(\mathcal{W})$ là lớp các thành viên bất khả quy trực tiếp con của nó. Chứng minh rằng $\mathcal{W} = \mathsf{V}(\operatorname{Si}(\mathcal{W}))$, rằng $\operatorname{Si}(\mathcal{W}_1 \vee \mathcal{W}_2) = \operatorname{Si}(\mathcal{W}_1) \cup \operatorname{Si}(\mathcal{W}_2)$, và rằng $\operatorname{Si}(\mathcal{W}_1 \cap \mathcal{W}_2) = \operatorname{Si}(\mathcal{W}_1) \cap \operatorname{Si}(\mathcal{W}_2)$.
4. Suy ra rằng các đa tạp con của $\mathcal{V}$ lập thành một dàn phân phối.
:::

::: exercise exr:jns-two-covers {level=2}
Chứng minh rằng các đa tạp dàn chứa trong $\mathsf{V}(\{M_3, N_5\})$ là đa tạp tầm thường, $\mathsf{V}(\mathbf{2})$, $\mathsf{V}(M_3)$, $\mathsf{V}(N_5)$ và $\mathsf{V}(\{M_3, N_5\})$. Hãy vẽ dàn mà chúng lập thành. Hãy dùng @ex:jns-n5 và @exr:jns-finitely-many-subvarieties.
:::

::: exercise exr:jns-m4 {level=2}
Cho $M_4$ là dàn có một phần tử nhỏ nhất $0$, một phần tử lớn nhất $1$ và bốn nguyên tử. Chứng minh rằng $M_4$ là đại số đơn. Chứng minh rằng, sai khác một đẳng cấu, các thành viên bất khả quy trực tiếp con của $\mathsf{V}(M_4)$ là $\mathbf{2}$, $M_3$ và $M_4$. Suy ra rằng các đa tạp con của $\mathsf{V}(M_4)$ lập thành một xích có bốn phần tử.
:::

::: exercise exr:jns-m3-n5-identity {level=2}
Xét đồng nhất thức dàn
$$ x \wedge (y \vee z) \approx \bigl( x \wedge (y \vee (x \wedge z)) \bigr) \vee \bigl( x \wedge (z \vee (x \wedge y)) \bigr) . $$
Chứng minh rằng vế phải nhỏ hơn hoặc bằng vế trái trong mỗi dàn. Chứng minh rằng đồng nhất thức đúng trong mỗi dàn không có ba phần tử đôi một không so sánh được, và do đó đúng trong $\mathsf{V}(N_5)$. Chứng minh rằng nó không đúng trong $M_3$, và suy ra một lần nữa rằng $M_3 \notin \mathsf{V}(N_5)$.
:::

::: exercise exr:jns-compute {level=2 compute=true}
Hãy viết một chương trình nhận một dàn hữu hạn $L$ qua các bảng của nó và liệt kê các thành viên của $\mathsf{HS}(L)$, sai khác một đẳng cấu. Chương trình cần đánh dấu các thành viên bất khả quy trực tiếp con. Hãy chạy nó trên $N_5$, $M_3$ và $M_4$, và so sánh với @ex:jns-n5 và @exr:jns-m4. Sau đó hãy cho nó kiểm tra đồng nhất thức của @exr:jns-m3-n5-identity trên $N_5$ và trên $M_3$.
:::

::: exercise exr:jns-pixley-from-two {level=2 source=burrissankappanavar1981}
Cho $p$ là một hạng thức Mal'cev và $m$ là một hạng thức đa số cho một đa tạp $\mathcal{V}$.

1. Chứng minh rằng $p(x, m(x, y, z), z)$ và $m(x, p(x, y, z), z)$ là các hạng thức Pixley cho $\mathcal{V}$.
2. Chứng minh rằng $(x \wedge z) \vee (x \wedge y' \wedge z') \vee (x' \wedge y' \wedge z)$ là một hạng thức Pixley cho các đại số Boole.
:::

::: exercise exr:jns-ring-crt {level=2}
Trong vành $\mathbb{Z}[x]$, cho $I_1 = (2)$, $I_2 = (x + 2)$ và $I_3 = (x)$, và cho $a_1 = 0$, $a_2 = x$ và $a_3 = 0$. Chứng minh rằng $a_i - a_j \in I_i + I_j$ với mọi $i, j$. Chứng minh rằng không có $b \in \mathbb{Z}[x]$ nào có $b - a_i \in I_i$ với $i = 1, 2, 3$. Suy ra rằng $\mathbb{Z}[x]$ không là số học, và hãy tìm ba iđêan của $\mathbb{Z}[x]$ mà luật phân phối không đúng cho chúng.
:::

::: exercise exr:jns-majority-nu {level=2}
1. Cho $x$, $t_1$ và $z$ là các hạng thức Jónsson cho $\mathcal{V}$ với $n = 2$. Chứng minh rằng $t_1$ là một hạng thức đa số cho $\mathcal{V}$. Đoạn văn sau @def:jns-jonsson-terms chứng minh chiều đảo.
2. Cho $t$ là một hạng thức gần nhất trí có số ngôi $k = d + 1$ cho $\mathcal{V}$, với $u_j$ và $v_j$ như trong chứng minh của @prop:jns-nu-cd. Đặt $t_{2i} = u_{k-i}$ với $0 \le i \le k$ và $t_{2i+1} = v_{k-1-i}$ với $0 \le i < k$. Chứng minh rằng $t_0, \dots, t_{2k}$ là các hạng thức Jónsson cho $\mathcal{V}$, bằng cách kiểm tra trực tiếp @eq:jns-jonsson-identities.
:::

::: exercise exr:jns-nu-not-majority {level=2}
Cho $A = (\{0, 1\}, f)$, trong đó $f(a_1, a_2, a_3, a_4) = 1$ khi và chỉ khi ít nhất hai trong các $a_j$ bằng $1$.

1. Chứng minh rằng $f$ là một hạng thức gần nhất trí có số ngôi $4$ cho $A$, nên $\mathsf{V}(A)$ có tương đẳng phân phối.
2. Chứng minh rằng $f$ bảo toàn $R = \{0, 1\}^3 \setminus \{(0, 0, 0)\}$, nên $R$ là một tập con đóng của $A^3$.
3. Chứng minh rằng chỉ có đúng một phép toán đa số trên $\{0, 1\}$, và nó không bảo toàn $R$. Suy ra rằng $\mathsf{V}(A)$ không có hạng thức đa số nào.
:::

::: exercise exr:jns-zp-primal {level=2}
Cho $p$ là một số nguyên tố. Hãy chứng minh @prop:jns-primal (3) theo một cách khác. Với $a \in \mathbb{Z}/p$, hãy dùng @thm:rcrt-interpolation để tìm một đa thức $l_a$ với $l_a(a) = 1$ và $l_a(b) = 0$ với $b \ne a$. Sau đó hãy chứng minh bằng quy nạp theo $n$ rằng mỗi $f \colon (\mathbb{Z}/p)^n \to \mathbb{Z}/p$ là một hàm đa thức có hệ số trong $\mathbb{Z}/p$, và do đó là một phép toán hạng thức.
:::

::: exercise exr:jns-lattice-two-clone {level=2}
1. Chứng minh rằng mỗi phép toán hạng thức $f$ của một dàn $L$ là đơn điệu và thỏa mãn $f(a, \dots, a) = a$ với mỗi $a \in L$.
2. Cho $f \colon \{0, 1\}^n \to \{0, 1\}$ đơn điệu với $f(0, \dots, 0) = 0$ và $f(1, \dots, 1) = 1$. Chứng minh rằng $f$ là một phép toán hạng thức của dàn $\mathbf{2}$. Hãy dùng các hội của các giao của các biến.
3. Chứng minh rằng dàn $\mathbf{2}$ có đúng $18$ phép toán hạng thức ba ngôi.
4. Trên xích $\{0, 1, 2\}$, cho $f(a, b) = a \wedge b$, trừ $f(0, 2) = f(2, 0) = 1$. Chứng minh rằng $f$ đơn điệu với $f(a, a) = a$, nhưng không là một phép toán hạng thức. Hãy tìm một dàn con của $\{0, 1, 2\}^2$ mà $f$ không bảo toàn.
:::

::: exercise exr:jns-majority-count {level=4}
Một phép toán ba ngôi $f$ trên một dàn $L$ là một *phép toán đa số* khi $f(a, a, b) = f(a, b, a) = f(b, a, a) = a$ với mọi $a, b \in L$. Theo @exr:jns-majority-nu (1) và đoạn văn sau @def:jns-jonsson-terms, $x, t_1, z$ là các hạng thức Jónsson cho $\mathsf{V}(L)$ khi và chỉ khi $t_1^L$ là một phép toán đa số. Cho $m$ và $m'$ như trong @exr:jns-median-majority.

1. Cho $f$ là một phép toán đa số của $L$ và là một phép toán hạng thức. Hãy dùng @exr:jns-lattice-two-clone (1) để chứng minh rằng $m \le f \le m'$ tại mỗi điểm của $L^3$.
2. Suy ra rằng một dàn phân phối chỉ có đúng một phép toán hạng thức đa số.
3. Chứng minh rằng $M_3$ có đúng $5$ phép toán hạng thức đa số. Hãy dùng @prop:hsp-term-preserved (1) với các tự đẳng cấu của $M_3$.
4. Chứng minh rằng $N_5$ có đúng $64$ phép toán hạng thức đa số. Hãy dùng hạng thức $m \vee (x \wedge m' \wedge (y \vee (x \wedge z)))$.
5. Hãy liệt kê các dàn có nhiều nhất năm phần tử, sai khác một đẳng cấu, và cho số các phép toán hạng thức đa số của mỗi dàn.
:::

::: exercise exr:jns-lean {level=2 lean=true}
Trong Lean, trung vị của @prop:jns-majority-cd là hàm `median` dưới đây. Hãy chứng minh ba đồng nhất thức của @eq:jns-majority cho hàm này.

```lean
import Mathlib.Order.Lattice

/-- The median term of lattices. -/
def median {α : Type*} [Lattice α] (x y z : α) : α := (x ⊓ y) ⊔ (y ⊓ z) ⊔ (z ⊓ x)

example {α : Type*} [Lattice α] (x y : α) : median x x y = x := by
  sorry

example {α : Type*} [Lattice α] (x y : α) : median x y x = x := by
  sorry

example {α : Type*} [Lattice α] (x y : α) : median y x x = x := by
  sorry
```
:::

## Cùng trao đổi

- @exr:jns-s4 cho một nhóm có tương đẳng phân phối với một nhóm con không có tương đẳng phân phối. Vì sao @def:jns-cd-variety đòi hỏi tính phân phối trong mọi thành viên của đa tạp?
- Bổ đề Jónsson đặt các siêu tích vào chỗ mà định lý Birkhoff có các tích. Những bước nào trong chứng minh của bổ đề sẽ không đúng cho một đa tạp chỉ có tương đẳng môđula?
- *Dạy lại cho người khác.* Hãy vẽ @fig:jns-jonsson-chain cho các hạng thức đa số của @exr:jns-majority-nu, và hãy giải thích cách mỗi bước của xích trở thành một đồng nhất thức.
- Dự án: Mở rộng gói của @exr:jns-compute để nó tìm trong các phép toán hạng thức ba ngôi của một đại số hữu hạn các phép toán đa số và các phép toán Pixley. Hãy chạy nó trên dàn $\mathbf{2}$, trên $\mathbb{Z}/3$ và trên đại số của @exr:jns-nu-not-majority.
