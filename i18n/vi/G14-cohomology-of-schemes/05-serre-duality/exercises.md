---
title: "Bài tập"
source: content/G14-cohomology-of-schemes/05-serre-duality/exercises.md
source_hash: "b8c99257"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $k$ là một trường, và $h^i(\mathcal{F})$ là số chiều của $H^i(X, \mathcal{F})$ trên $k$.

::: exercise exr:sdua-quintic {level=1}
Cho $C \subset \mathbb{P}^2_k$ là một đường cong phẳng bậc $5$.

1. Tìm $\omega^\circ_C$, và tìm số $m'$ đứng đối diện với $m$ trong đối ngẫu của các bó $\mathcal{O}_C(m)$.
2. Tìm $h^0(\mathcal{O}_C(m))$ và $h^1(\mathcal{O}_C(m))$ với mọi $m$. Viết $h^0(\mathcal{O}_C(m))$ thành một đa thức với $m \geq 3$.
:::

::: exercise exr:sdua-point-extension {level=1}
Cho $C$ là một đường cong xạ ảnh trơn nguyên trên một trường đóng đại số $k$, và $P$ là một điểm đóng.

1. Tìm số chiều của các $\operatorname{Ext}^i(k(P), \omega_C)$ nhờ @thm:sdua-duality.
2. Tìm $\mathcal{E}xt^i(k(P), \mathcal{O}_C)$ từ dãy $0 \to \mathcal{O}_C(-P) \to \mathcal{O}_C \to k(P) \to 0$, rồi tìm số chiều của các $\operatorname{Ext}^i(k(P), \mathcal{O}_C)$.
3. Nêu một mở rộng của $k(P)$ bởi $\mathcal{O}_C$ không chẻ ra.
:::

::: exercise exr:sdua-quadric {level=1}
Cho $Q \subset \mathbb{P}^3_k$ là một mặt bậc hai, tức là lược đồ không điểm của một dạng bậc $2$.

1. Tìm $\omega^\circ_Q$, và tìm $h^i(\mathcal{O}_Q(m))$ với mọi $i$ và $m$.
2. Với $Q = V_+(x_0x_3 - x_1x_2)$, ảnh của $\mathbb{P}^1_k \times \mathbb{P}^1_k$ qua phép nhúng Segre, tìm $\omega_Q$ dưới dạng $\mathcal{O}(a, b)$, và tính lại các số của phần 1 một lần nữa.
3. Những kết quả nào của phần 1 thay đổi đối với nón $x_0x_1 = x_2^2$ và đối với hợp của hai mặt phẳng?
:::

::: exercise exr:sdua-dimension-zero {level=1}
Cho $B \neq 0$ là một $k$-đại số có số chiều hữu hạn và $X = \operatorname{Spec} B$.

1. Chỉ ra rằng $B$-môđun $B^\vee = \operatorname{Hom}_k(B, k)$ với $(b\lambda)(c) = \lambda(bc)$ và với vết $\lambda \mapsto \lambda(1)$ cho ta bó đối ngẫu hóa của $X$.
2. Chỉ ra rằng $B^\vee \cong B$ với $B = k[x]/(x^e)$.
3. Chỉ ra rằng $B^\vee$ không đẳng cấu với $B$ khi $B = k[x, y]/(x^2, xy, y^2)$.
:::

::: exercise exr:sdua-simple-poles {level=1}
Cho $k$ là đóng đại số.

1. Tìm mọi thặng dư của $\frac{dz}{z}$ và, với $k = \mathbb{C}$, của $\frac{dz}{z^2 + 1}$ trên $\mathbb{P}^1$.
2. Cho $P_1, \dots, P_s$ là các điểm khác nhau của $\mathbb{P}^1_k$ và $c_1, \dots, c_s \in k$. Chỉ ra rằng tồn tại một dạng hữu tỉ có nhiều nhất là cực điểm đơn tại các $P_i$, với $\operatorname{Res}_{P_i} = c_i$ và không có cực điểm nào khác, khi và chỉ khi $\sum_i c_i = 0$. Chỉ ra rằng dạng đó là duy nhất.
:::

::: exercise exr:sdua-splitting {level=2}

1. Cho $\mathcal{E}$ là một bó tự do địa phương hạng hữu hạn trên $\mathbb{P}^1_k$. Chứng minh $h^1(\mathcal{E}) = h^0(\mathcal{E}^\vee(-2))$ từ @thm:cpsp-splitting, không dùng đối ngẫu.
2. Cho $k$ là đóng đại số, $a \geq 0$ và $D = a \cdot \infty$ trên $\mathbb{P}^1_k$. Chỉ ra rằng các phần chính $z^{-j-1}dz$ tại điểm $0$, với $0 \leq j \leq a$, cho ta một cơ sở của $H^1(\mathbb{P}^1, \Omega(-D))$. Tìm cơ sở đối ngẫu của $H^0(\mathbb{P}^1, \mathcal{O}(D))$ đối với phép ghép cặp @eq:sdua-residue-pairing.
:::

::: exercise exr:sdua-embedded-point {level=2}
Cho $X \subset \mathbb{P}^2_k$ là lược đồ con đóng với iđêan $(x_0^2, x_0x_1)$, đặt $L = V_+(x_0)$ và $P = (0 : 0 : 1)$.

1. Xây dựng một dãy khớp $0 \to k(P) \to \mathcal{O}_X \to \mathcal{O}_L \to 0$.
2. Chỉ ra rằng $h^0(\mathcal{O}_X(-q)) = 1$ với mọi $q \geq 1$. @thm:sdua-duality nói gì về vành $k[x, y]/(x^2, xy)$ tại gốc tọa độ?
3. Tìm mọi bó $\mathcal{E}xt^i(\mathcal{O}_X, \omega_{\mathbb{P}^2})$. Những hàm nào trên $X$ tác động như $0$ trên $\omega^\circ_X$?
:::

::: exercise exr:sdua-quartic-cone {level=2}
Đặt $B = k[s^4, s^3t, st^3, t^4] \subset k[s, t]$. Đây là vành của nón afin trên đường cong $C_4$ của Mục 4.1. Gọi $\mathfrak{n}$ là iđêan gồm mọi phần tử có số hạng tự do bằng $0$.

1. Chỉ ra rằng $B/(s^4, t^4)$ có số chiều hữu hạn trên $k$.
2. Chỉ ra rằng $t^4 \cdot (s^3t)^2 \in s^4B$, nhưng $(s^3t)^2 \notin s^4B$. Suy ra rằng $B_\mathfrak{n}$ không là Cohen-Macaulay.
3. Chỉ ra rằng $B_\mathfrak{p}$ là Cohen-Macaulay với mỗi iđêan tối đại còn lại $\mathfrak{p}$ của $B$.
:::

::: exercise exr:sdua-product {level=2}
Cho $X$ và $Y$ là các lược đồ xạ ảnh khác rỗng, trơn trên $k$ với các số chiều tương đối $m$ và $n$, và $Z = X \times_k Y$ với các phép chiếu $p$ và $q$.

1. Chỉ ra rằng $\omega_Z \cong p^\ast\omega_X \otimes q^\ast\omega_Y$.
2. Gọi $\operatorname{tr}_X$ và $\operatorname{tr}_Y$ là các vết của các bó đối ngẫu hóa $\omega_X$ và $\omega_Y$. Dùng công thức Künneth, chỉ ra rằng $\alpha \otimes \beta \mapsto \operatorname{tr}_X(\alpha)\operatorname{tr}_Y(\beta)$ là một dạng tuyến tính trên $H^{m+n}(Z, \omega_Z)$. Cho $\mathcal{F} = p^\ast\mathcal{E} \otimes q^\ast\mathcal{E}'$ với $\mathcal{E}$ và $\mathcal{E}'$ là các bó tự do địa phương hạng hữu hạn. Chỉ ra rằng dạng tuyến tính này cho ta một phép ghép cặp hoàn hảo giữa $\operatorname{Hom}(\mathcal{F}, \omega_Z)$ và $H^{m+n}(Z, \mathcal{F})$.
3. Tìm các số Hodge $h^q(\Omega^p_Z)$ của $Z = \mathbb{P}^1_k \times \mathbb{P}^1_k$.
:::

::: exercise exr:sdua-omega-endomorphisms {level=2}
Cho $X$ là một lược đồ Cohen-Macaulay xạ ảnh trên $k$ mà mọi thành phần đều có số chiều $n$.

1. Chỉ ra rằng $H^0(X, \mathcal{O}_X)$ và $\operatorname{Hom}(\omega^\circ_X, \omega^\circ_X)$ có cùng số chiều.
2. Chỉ ra rằng phép nhân $H^0(X, \mathcal{O}_X) \to \operatorname{Hom}(\omega^\circ_X, \omega^\circ_X)$ là một đẳng cấu.
3. Chỉ ra rằng phần 2 là sai đối với lược đồ của @exr:sdua-embedded-point.
:::

::: exercise exr:sdua-torsion-free {level=2}
Cho $X$ là một lược đồ xạ ảnh nguyên có số chiều $n$ trên $k$, với trường hàm $K$.

1. Chỉ ra rằng $\omega^\circ_X$ là không xoắn: nếu $U \subseteq X$ là mở và afin, $a \in \mathcal{O}_X(U)$ và $s \in \omega^\circ_X(U)$ với $as = 0$, thì $a = 0$ hoặc $s = 0$.
2. Cho $f : X \to \mathbb{P}^n_k$ là một cấu xạ hữu hạn. Chỉ ra rằng thớ của $\omega^\circ_X$ tại điểm tổng quát của $X$ có số chiều $1$ trên $K$.
:::

::: exercise exr:sdua-divisors-quadric {level=2}
Đặt $X = \mathbb{P}^1_k \times \mathbb{P}^1_k$, và cho $D$ là một ước Cartier hữu hiệu khác rỗng trên $X$ với $\mathcal{O}_X(D) \cong \mathcal{O}(a, b)$, nên $a, b \geq 0$.

1. Tìm $h^0(\mathcal{O}_D)$ từ $h^1(\mathcal{O}(-a, -b))$.
2. Với những kiểu $(a, b)$ và $(a', b')$ nào thì có các ước hữu hiệu khác rỗng $D$ và $D'$ không gặp nhau?
3. @cor:sdua-connected áp dụng được cho những ước nào trên $X$? Điều kiện của hệ quả này có cần thiết để một ước là liên thông không?
:::

::: exercise exr:sdua-monomial-ideals {level=2 compute=true}
Cho $A$ là một vành đa thức trên $k$ theo các biến xuất hiện, $I$ là một trong các iđêan
$$ (x^2, xy) , \quad (x^2, xy, y^2) , \quad (xy, yz, zx) , \quad (xz, xw, yz, yw) , \quad (ab, bc, cd, de, ea) , $$
và $B = A/I$. *Giải thức Taylor* của $B$ đối với các đơn thức $m_1, \dots, m_r$ là giải thức tự do có một vectơ cơ sở $e_T$ cho mỗi $T \subseteq \{1, \dots, r\}$, ở bậc của bội chung nhỏ nhất $m_T$ của các $m_i$ với $i \in T$. Vi phân của nó là vi phân của phức Koszul, với hệ số $m_T/m_{T \setminus i}$ tại $e_{T \setminus i}$.

1. Cho $a \in \mathbb{Z}^n$ là một số mũ. Mô tả phần bậc $a$ của phức $\operatorname{Hom}_A(-, A)$ của giải thức này.
2. Tính số chiều của các phần phân bậc của $\operatorname{Ext}^i_A(B, A)$ cho năm iđêan này.
3. Những vành $B$ nào là Cohen-Macaulay tại gốc tọa độ?
:::

::: exercise exr:sdua-finite-free {level=3}
Cho $X$ là một lược đồ xạ ảnh trên $k$ mà mọi thành phần đều có số chiều $n \geq 1$, và cho $\pi : X \to P = \mathbb{P}^n_k$ là một cấu xạ hữu hạn.

1. Cho $A$ là một vành địa phương chính quy và $M$ là một $A$-môđun hữu hạn sinh sao cho $\operatorname{Ext}^j_A(M, A) = 0$ với mọi $j > 0$. Chỉ ra rằng $M$ là tự do.
2. Chỉ ra rằng $X$ là Cohen-Macaulay khi và chỉ khi $\pi_\ast\mathcal{O}_X$ là tự do địa phương. Dùng bó khả nghịch $\pi^\ast\mathcal{O}(1)$ và điều kiện 2 của @thm:sdua-duality.
3. Cho $X \subset \mathbb{P}^{n+1}_k$ là một siêu mặt bậc $d$ không chứa điểm $(0 : \dots : 0 : 1)$, và cho $\pi$ là phép chiếu từ điểm này. Chỉ ra rằng $\pi_\ast\mathcal{O}_X \cong \bigoplus_{j=0}^{d-1}\mathcal{O}(-j)$.
:::

::: exercise exr:sdua-normal-surface {level=3}
Cho $X$ là một mặt xạ ảnh chuẩn tắc trên $k$, với mọi thành phần có số chiều $2$, và $\mathcal{L}$ là một bó khả nghịch dồi dào trên $X$.

1. Chỉ ra rằng $H^i(X, \mathcal{L}^{-q}) = 0$ với $i \leq 1$ và mọi $q$ đủ lớn.
2. Cho $D_q$ là một ước Cartier hữu hiệu trên $X$ với $\mathcal{O}_X(D_q) \cong \mathcal{L}^q$. Chỉ ra rằng phép thu hẹp $H^1(X, \mathcal{O}_X) \to H^1(D_q, \mathcal{O}_{D_q})$ là đơn ánh với mọi $q$ đủ lớn.
3. Chỉ ra rằng phần 1 là sai đối với hợp của hai mặt phẳng trong $\mathbb{P}^4_k$ có một điểm chung. Giả thiết nào bị thiếu?
:::

::: exercise exr:sdua-double-cover {level=3}
Cho $k$ là đóng đại số với $\operatorname{char} k \neq 2$, cho $f \in k[x]$ là một đa thức không là bình phương trong $k(x)$, và $K = k(x)(y)$ với $y^2 = f$. Gọi $C$ là đường cong xạ ảnh trơn nguyên với trường hàm $K$, và $\pi : C \to \mathbb{P}^1_k$ là cấu xạ cho bởi $x$. Chứng minh phần 1 của @thm:sdua-residues cho $C$ mà không dùng @lem:sdua-trace-residue, theo các bước sau. Với một tham số $u$ tại $Q$ và một điểm $P$ nằm trên $Q$, gọi $e_P$ là cấp của $u$ tại $P$. Bạn có thể dùng kết quả rằng các số $e_P$ của các điểm nằm trên $Q$ có tổng bằng $2$.

1. Cho $\theta$ là một dạng hữu tỉ trên $\mathbb{P}^1_k$ và $Q \in \mathbb{P}^1$. Chỉ ra rằng $\sum_{\pi(P) = Q}\operatorname{Res}_P\pi^\ast\theta = 2\operatorname{Res}_Q\theta$.
2. Dùng tự đẳng cấu $\sigma$ của $C$ với $\sigma(y) = -y$ để chỉ ra rằng $\sum_P\operatorname{Res}_P\omega = 0$ với mọi dạng hữu tỉ $\omega$ trên $C$.
3. Cho $f(a) = b^2 \neq 0$. Tìm các thặng dư của $\frac{dx}{(x - a)y}$ tại mọi điểm có $x = a$.
:::

::: exercise exr:sdua-gap-surface {level=3}
Cho $i : \mathbb{P}^1_k \to \mathbb{P}^3_k$ là phép nhúng đóng với ảnh $C_4$ của Mục 4.1. Cho $X \subset \mathbb{P}^7_k$ là ảnh của $\mathbb{P}^1_k \times \mathbb{P}^1_k$ qua $i \times \operatorname{id}$, tiếp theo là phép nhúng Segre của $\mathbb{P}^3_k \times \mathbb{P}^1_k$. Gọi $\mathcal{I}$ là bó iđêan của $X$.

1. Chỉ ra rằng $X$ là trơn và Cohen-Macaulay, rằng $\mathcal{O}_X(m)$ là $\mathcal{O}(4m, m)$ trên $\mathbb{P}^1_k \times \mathbb{P}^1_k$, và rằng $H^1(X, \mathcal{O}_X(m)) = 0$ với mọi $m$.
2. Tìm $h^1(\mathcal{I}(m))$ với mọi $m \in \mathbb{Z}$.
3. Gọi $T$ là vành các dạng trên $\mathbb{P}^7_k$ modulo iđêan bão hòa của $X$, và $\mathfrak{n}$ là iđêan của $T$ sinh bởi các tọa độ. Chỉ ra rằng $T_\mathfrak{n}$ không là Cohen-Macaulay. Vậy nón trên một mặt trơn có thể không là Cohen-Macaulay tại đỉnh của nó.
:::

::: exercise exr:sdua-linkage {level=4 source=migliorenagel2002}
Cho $C \subset P = \mathbb{P}^3_k$ là một lược đồ con đóng Cohen-Macaulay mà mọi thành phần đều có số chiều $1$. Cho $X$ là một giao đầy đủ kiểu $(a, b)$ chứa $C$, với $X \neq C$. Gọi $\mathcal{J} \subset \mathcal{O}_X$ là bó iđêan của $C$ trong $X$, và đặt $\mathcal{J}' = \mathcal{H}om_X(\mathcal{O}_C, \mathcal{O}_X)$. Đây là bó các hàm trên $X$ triệt tiêu $\mathcal{J}$. Lược đồ con đóng $C'$ của $X$ với bó iđêan $\mathcal{J}'$ được gọi là *liên kết* (linked) với $C$ qua $X$. Đặt $e = a + b - 4$. Bạn có thể dùng công thức $\chi(\mathcal{O}_C(m)) = m \deg C + 1 - p_a(C)$ với mọi $m$, trong đó $\deg C$ là một số nguyên dương.

1. Chỉ ra rằng $\mathcal{J}' \cong \omega^\circ_C(-e)$.
2. Chỉ ra rằng $C'$ là Cohen-Macaulay và mọi thành phần của nó có số chiều $1$. Chỉ ra rằng $C$ liên kết với $C'$ qua $X$.
3. Chỉ ra rằng $\deg C + \deg C' = ab$ và $p_a(C) - p_a(C') = \frac{e}{2}(\deg C - \deg C')$.
4. Chỉ ra rằng với mọi $m$, $H^1(P, \mathcal{I}_C(m))$ và $H^1(P, \mathcal{I}_{C'}(e - m))$ đối ngẫu với nhau.
5. Cho $C = C_4$ và $(a, b) = (2, 3)$. Tìm $\deg C'$, $p_a(C')$ và $h^1(\mathcal{I}_{C'}(m))$ với mọi $m$. Nêu một đường cong bậc $2$ có các số này.
:::

::: exercise exr:sdua-lean {level=2 lean=true}
Chứng minh trong Lean rằng phức Koszul $0 \to R \to R^2 \to R$ của hai phần tử $f, g$ là khớp ở hai vị trí đầu nếu $f, g$ là một dãy chính quy. Sau đó chỉ ra rằng $x_0, x_1$ là một dãy như vậy trong một vành đa thức. Mathlib dùng tên `IsWeaklyRegular` khi không đòi hỏi $(f, g) \neq R$.

```lean
import Mathlib.RingTheory.Regular.RegularSequence
import Mathlib.Algebra.MvPolynomial.Division
import Mathlib.Algebra.Exact.Basic
import Mathlib.Tactic.LinearCombination

open RingTheory.Sequence MvPolynomial

theorem weaklyRegular_pair {R : Type*} [CommRing R] {f g : R} :
    IsWeaklyRegular R [f, g] ↔
      (∀ a, f * a = 0 → a = 0) ∧ ∀ a b, g * a = f * b → ∃ c, a = f * c := by
  sorry

theorem koszul_exact {R : Type*} [CommRing R] {f g : R}
    (h : IsWeaklyRegular R [f, g]) :
    Function.Injective (fun c : R => (-(g * c), f * c)) ∧
      Function.Exact (fun c : R => (-(g * c), f * c))
        (fun p : R × R => f * p.1 + g * p.2) := by
  sorry

theorem X_X_weaklyRegular (K : Type*) [Field K] :
    IsWeaklyRegular (MvPolynomial (Fin 2) K) [(X 0 : MvPolynomial (Fin 2) K), X 1] := by
  sorry
```

Trước hết hãy làm trên giấy. Với định lý thứ nhất, hãy khai triển định nghĩa bằng `isWeaklyRegular_cons_iff`. Với định lý cuối cùng, hãy dùng tính chất `X 0` là nguyên tố (`prime_X`).
:::

## Cùng trao đổi

1. Hai mặt phẳng có một điểm chung trông có vẻ vô hại. Trong ba phép kiểm tra của chương này, phép nào cho thấy rõ nhất điều gì không ổn tại điểm đó, và vì sao?
2. Bó đối ngẫu hóa được định nghĩa bằng một tính chất, và nó được xây dựng từ một phép nhúng. Ở đâu trong chương này bạn cần đến tính chất đó, và ở đâu bạn cần đến cách xây dựng?
3. Trong đặc số $0$, định lý thặng dư trên một mặt Riemann compact suy ra từ định lý Stokes. Trong chứng minh của ta, cái gì thay thế cho định lý Stokes?

Dự án: lấy sáu đỉnh của mặt phẳng xạ ảnh được tam giác phân, và iđêan của các đơn thức ứng với các tập đỉnh không phải là mặt của phép tam giác phân này. Dùng chương trình để chỉ ra rằng vành thương theo iđêan đó là Cohen-Macaulay trên $\mathbb{F}_3$, nhưng không là Cohen-Macaulay trên $\mathbb{F}_2$. Sau đó tìm các mặt và các không gian khác được tam giác phân, và phỏng đoán tính chất nào của không gian quyết định điều đó.
