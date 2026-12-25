---
title: "Bài tập"
source: content/A8-representations-of-finite-groups/07-burnside-paqb/exercises.md
source_hash: "d5027699"
translator: agent
reviewed_by: ""
---

::: exercise exr:bpq-golden {level=1}
Chứng minh rằng $(1 + \sqrt 5)/2$ là một số nguyên đại số, còn $\frac12$ và $(1 + \sqrt 5)/4$ thì không.
:::

::: exercise exr:bpq-order-15 {level=1}
Dùng các bậc để chứng minh rằng một nhóm cấp $15$ có $15$ đặc trưng tuyến tính, nên nó là nhóm abel.
:::

::: exercise exr:bpq-order-8 {level=1}
Tìm bậc của các đặc trưng bất khả quy của một nhóm cấp $8$ không abel bằng @cor:bpq-order-p2, và so sánh chúng với các bảng của $D_4$ và $Q_8$ trong Chương 4.
:::

::: exercise exr:bpq-determinant {level=2}
Chứng minh rằng phần 3 của @prop:bpq-module-criterion kéo theo phần 1 mà không dùng lý thuyết môđun trên $\mathbb{Z}$. Cho $m_1, \dots, m_r$ sinh ra $M$, viết $\alpha m_i = \sum_j a_{ij}m_j$ với $a_{ij} \in \mathbb{Z}$, và dùng định thức của $\alpha I - A$.
:::

::: exercise exr:bpq-rational-root {level=2}
Chứng minh trực tiếp phần 2 của @prop:bpq-rational. Viết nghiệm hữu tỉ dưới dạng tối giản $a/b$ và nhân phương trình với $b^n$.
:::

::: exercise exr:bpq-order-p3 {level=2}
Cho $G$ là một nhóm cấp $p^3$ không abel. Chứng minh rằng $|Z(G)| = p$. Sau đó chứng minh rằng $\chi(1)^2 \le [G : Z(G)]$ với mỗi $\chi \in \operatorname{Irr}(G)$, và dùng @cor:bpq-center-degree để đưa ra chứng minh thứ hai rằng mỗi bậc bằng $1$ hoặc $p$.
:::

::: exercise exr:bpq-mobius {level=2}
Chứng minh rằng $r_n(1)$ của @prop:bpq-primitive-sums bằng $0$ nếu $p^2 \mid n$ với một số nguyên tố $p$ nào đó, và bằng $(-1)^r$ nếu $n$ là tích của $r$ số nguyên tố phân biệt. Trước hết chứng minh rằng $r_{ab}(1) = r_a(1)r_b(1)$ khi $\gcd(a, b) = 1$.
:::

::: exercise exr:bpq-pq {level=2}
Cho $p < q$ là các số nguyên tố với $p \nmid q - 1$. Dùng các đặc trưng để chứng minh rằng mỗi nhóm cấp $pq$ là nhóm abel, và do đó là nhóm cyclic.
:::

::: exercise exr:bpq-half-sums {level=2}
Cho $\varepsilon$ và $\eta$ là các căn bậc $n$ của đơn vị. Chứng minh rằng $(\varepsilon + \eta)/2$ là một số nguyên đại số đúng khi $\eta = \pm\varepsilon$. Viết nó dưới dạng $\eta\beta$ với $\beta = (1 + \xi)/2$, và chứng minh rằng mỗi số đồng hành của $\beta$ nằm trong $\mathbb{Z}[\beta]$.
:::

::: exercise exr:bpq-frobenius-count {level=2}
Cho $G$ là một nhóm Frobenius với phần bù $H$ và hạt nhân $N$. Chứng minh rằng không có phần tử nào của $H$ khác $1$ giao hoán với một phần tử của $N$ khác $1$. Suy ra rằng $|H|$ chia hết $|N| - 1$, và kiểm tra điều này cho $S_3$, $A_4$ và $F_{20}$.
:::

::: exercise exr:bpq-compute {level=2 compute=true}
Với gói `examples/A8/algint`, tính các đặc trưng trung tâm của $S_5$ và của $\mathrm{GL}_2(\mathbb{F}_3)$, và liệt kê các ô trong bảng của chúng mà tại đó @thm:bpq-class-lemma áp dụng được, không kể lớp của $1$ và các đặc trưng tuyến tính. Kiểm tra rằng tổng lớp của các $5$-chu trình của $S_5$ tác động như phép nhân với $4$ trong biểu diễn bậc $6$.
:::

::: exercise exr:bpq-lean {level=2 lean=true}
Mathlib chứng minh @prop:bpq-character-values dưới tên `Representation.isIntegral_character`, và @thm:bpq-ring dưới tên `IsIntegral.add` và `IsIntegral.mul`. Chứng minh rằng $\chi(g)\chi(h) + \chi(gh)$ là một số nguyên đại số.

```lean
import Mathlib.RepresentationTheory.Character

example {k G V : Type*} [Field k] [Group G] [Finite G] [AddCommGroup V] [Module k V]
    [FiniteDimensional k V] (ρ : Representation k G V) (g h : G) :
    IsIntegral ℤ (ρ.character g * ρ.character h + ρ.character (g * h)) := by
  sorry
```
:::

::: lean exr:bpq-lean
:::

::: exercise exr:bpq-kronecker {level=3}
Cho $\alpha = c(\zeta)$ với $c \in \mathbb{Q}[x]$ và $\zeta = e^{2\pi i/n}$, trong đó $\alpha \ne 0$. Giả sử mỗi $c(\zeta^j)$ với $j$ nguyên tố cùng nhau với $n$ là một số nguyên đại số có giá trị tuyệt đối không quá $1$. Chứng minh rằng $\alpha$ là một căn của đơn vị. Dùng các đa thức $\prod_j (x - c(\zeta^j)^m)$ với $m \ge 1$.
:::

::: exercise exr:bpq-class-center {level=3}
Cho $\chi \in \operatorname{Irr}(G)$ với hạt nhân $K$, và cho $C$ là một lớp với $\gcd(|C|, \chi(1)) = 1$ và $\chi(g) \ne 0$ với $g \in C$. Chứng minh rằng $gK$ nằm trong tâm của $G/K$. Suy ra rằng trong một nhóm đơn không abel, $\chi(g) = 0$ mỗi khi $\chi \ne 1$, $g \ne 1$ và $\gcd(|C|, \chi(1)) = 1$. Kiểm tra điều này trên bảng của $A_5$.
:::

::: exercise exr:bpq-minimal-normal {level=3}
Cho $G$ có cấp $p^aq^b$, và cho $N$ là một nhóm con chuẩn tắc tối tiểu của $G$. Chứng minh rằng $N$ là nhóm abel, rằng $N$ là một $p$-nhóm hoặc một $q$-nhóm, và rằng mỗi phần tử của $N$ khác $1$ có cấp nguyên tố.
:::

::: exercise exr:bpq-frobenius-abelian {level=3}
Cho $G$ là một nhóm Frobenius với phần bù abel $H$ và hạt nhân $N$. Chứng minh rằng mỗi $\theta_\psi$ của @thm:bpq-frobenius-kernel là tuyến tính, rằng $\psi \mapsto \theta_\psi$ bảo toàn tích, và rằng $G/N \cong H$. Tìm bốn $\theta_\psi$ cho $F_{20}$.
:::

::: exercise exr:bpq-tate {level=4 source=serre1977}
Chứng minh @cor:bpq-center-degree. Cho $\rho$ có đặc trưng $\chi$ bậc $d$, và đặt $Z = Z(G)$. Với $m \ge 1$, cho $G^m$ tác động lên $V^{\otimes m}$ bởi $\rho(g_1) \otimes \dots \otimes \rho(g_m)$. Chứng minh rằng biểu diễn này bất khả quy, rằng nhóm con gồm các $(z_1, \dots, z_m) \in Z^m$ với $z_1 \cdots z_m = 1$ tác động như ánh xạ đồng nhất, và suy ra rằng $d^m$ chia hết $[G : Z]^m|Z|$ với mỗi $m$.
:::

::: exercise exr:bpq-matsuyama {level=4 source=matsuyama1973}
Bài tập này mở đầu một chứng minh của @thm:bpq-burnside không dùng đặc trưng, như trong [@goldschmidt1970] và [@matsuyama1973]. Cho $G$ là một nhóm cấp $p^aq^b$ không giải được, có cấp nhỏ nhất.

1. Chứng minh rằng mỗi nhóm con thực sự của $G$ là nhóm giải được, và rằng $G$ là nhóm đơn, không abel, với $a, b \ge 1$.
2. Cho $P$ và $Q$ là một $p$-nhóm con Sylow và một $q$-nhóm con Sylow. Chứng minh rằng $G = PQ$ như một tập hợp.
3. Cho $g \in Z(Q)$ với $g \ne 1$, có lớp $C$. Chứng minh rằng $|C| = p^k$ với $k \ge 1$, và rằng $P$ tác động bắc cầu lên $C$ bằng phép liên hợp.
4. Chứng minh rằng $G$ được sinh bởi các liên hợp $xgx^{-1}$ với $x \in P$, và rằng $C_G(g)$ là một nhóm con thực sự giải được chứa $Q$.

Sau đó các bài báo chứng minh rằng một nhóm như vậy không thể tồn tại.
:::
