---
title: "Bài tập"
source: content/G14-cohomology-of-schemes/02-cech-cohomology/exercises.md
source_hash: "e79715e4"
translator: agent
reviewed_by: ""
---

::: exercise exr:cech-one-set {level=1}
Cho $\mathfrak{U}$ gồm một tập, $U_1 = X$, và cho $\mathcal{G}$ là một tiền bó. Viết phức có thứ tự và phức đầy đủ, cùng với các vi phân của chúng. Tính đối đồng điều của cả hai phức.
:::

::: exercise exr:cech-degree-zero {level=1}

1. Cho $\mathcal{F}$ là một bó. Chỉ ra rằng $\check{H}^0(\mathfrak{U}, \mathcal{F}) = \Gamma(X, \mathcal{F})$ với mọi phủ mở.
2. Cho $X$ có hai điểm và có tôpô rời rạc. Tính $\check{H}^0$ đối với phủ gồm hai điểm đó và hai tiền bó có $\mathcal{G}(U) = \mathbb{Z}$ với $U \neq \varnothing$: một tiền bó có $\mathcal{G}(\varnothing) = 0$, tiền bó kia có $\mathcal{G}(\varnothing) = \mathbb{Z}$, với các phép thu hẹp là các ánh xạ đồng nhất.
:::

::: exercise exr:cech-minus-four {level=1}
Nêu cơ sở gồm các đơn thức của $H^1(\mathbb{P}^1_k, \mathcal{O}(-4))$. Viết lớp của $\frac{(x+y)^2}{x^3y^3}$ theo cơ sở này. Tìm ma trận và hạt nhân của phép nhân với $x + y$ từ $H^1(\mathbb{P}^1_k, \mathcal{O}(-4))$ đến $H^1(\mathbb{P}^1_k, \mathcal{O}(-3))$.
:::

::: exercise exr:cech-punctured-module {level=1}
Cho $X = \mathbb{A}^2_k \setminus \{0\}$ và $N = H^1(X, \mathcal{O}_X)$, một môđun trên $k[x, y]$. Mô tả tác động của $x$ và $y$ trên cơ sở. Chỉ ra rằng mỗi phần tử của $N$ bị một lũy thừa của iđêan $(x, y)$ triệt tiêu, và $N$ không hữu hạn sinh. Chỉ ra rằng các phần tử bị cả $x$ và $y$ triệt tiêu là các bội của $\frac{1}{xy}$.
:::

::: exercise exr:cech-two-sets {level=1}
Những lược đồ nào sau đây trên $k$ có thể được phủ bởi hai tập mở afin: $\mathbb{P}^1$, $\mathbb{A}^2 \setminus \{0\}$, $\mathbb{A}^3 \setminus \{0\}$, đường cong bậc ba $y^2z = x^3 + xz^2$, $\mathbb{P}^1 \times \mathbb{P}^1$?
:::

::: exercise exr:cech-three-sets {level=2}
Phủ $\mathbb{P}^1_k$ bởi $V_1 = D(x)$, $V_2 = D(y)$ và $V_3 = D(x + y)$. Dùng @thm:cech-compare để chỉ ra rằng phủ này và phủ gồm $V_1, V_2$ có cùng các nhóm $\check{H}^p$ với mỗi $\mathcal{O}(m)$, qua ánh xạ bỏ đi chỉ số $3$. Vì sao @prop:cech-refinement không đủ? Tìm một đối chu trình $(c_{12}, c_{13}, c_{23})$ của $\mathcal{O}(-2)$ có $c_{12} = \frac{1}{xy}$.
:::

::: exercise exr:cech-own-cover {level=2}
Cho $X = \mathbb{A}^2_k \setminus \{0\}$, và gọi $\mathfrak{V}$ là phủ của $X$ gồm một tập $X$. Tính $\check{H}^1(\mathfrak{V}, \mathcal{O}_X)$ và so sánh nó với $H^1(X, \mathcal{O}_X)$. Giả thiết nào của @thm:cech-compare không đúng? Bây giờ lấy phủ $\mathfrak{W}$ gồm $X$ và $D(x)$. Tính cả $\check{H}^1(\mathfrak{W}, \mathcal{O}_X)$.
:::

::: exercise exr:cech-punctured-space {level=2}
Cho $n \geq 2$, $X = \mathbb{A}^n_k \setminus \{0\}$ và $S = k[x_1, \dots, x_n]$. Chỉ ra rằng $H^0(X, \mathcal{O}_X) = S$, rằng $H^i(X, \mathcal{O}_X) = 0$ với $i \neq 0, n - 1$, và rằng $H^{n-1}(X, \mathcal{O}_X)$ có cơ sở $x_1^{-a_1} \cdots x_n^{-a_n}$ với mọi $a_i \geq 1$. Ta cần bao nhiêu tập mở afin để phủ $X$?
:::

::: exercise exr:cech-complements {level=2}

1. Cho $F \in k[x, y, z]$ là thuần nhất bậc $d \geq 1$. Chỉ ra rằng $\mathbb{P}^2_k \setminus V_+(F)$ là afin. Dùng các hàm $m/F$ với các đơn thức $m$ bậc $d$.
2. Chỉ ra rằng $\mathbb{P}^2_k \setminus \{[1 : 0 : 0]\}$ không afin. Hãy xét lớp của $\frac{x^2}{yz}$.
:::

::: exercise exr:cech-closed {level=2}
Cho $X$ là một lược đồ afin. Dùng @thm:cech-serre-criterion cho cả hai phần.

1. Chỉ ra lại rằng một lược đồ con đóng $Z$ của $X$ là afin.
2. Cho $f : Z \to X$ là một cấu xạ, và giả sử $X$ có một phủ gồm các tập mở afin $V_j$ sao cho mọi $f^{-1}(V_j)$ là afin. Chỉ ra lại (@thm:mph-affine-local) rằng $Z$ là afin.
:::

::: exercise exr:cech-quadric-cup {level=2}
Cho $Q = \mathbb{P}^1_k \times \mathbb{P}^1_k$. Chỉ ra rằng tích cup $H^1(Q, \mathcal{O}(-2, 0)) \times H^1(Q, \mathcal{O}(0, -2)) \to H^2(Q, \mathcal{O}(-2, -2))$ là một ánh xạ khác không giữa các không gian có số chiều $1$. Nêu một đối xích cho tích đó trên phủ gồm bốn tập $U_i \times U_j$. Với $\alpha \in H^1(Q, \mathcal{O}(-2, 0))$, $\alpha \cup \alpha$ là gì?
:::

::: exercise exr:cech-projection-fails {level=2}
Cho $j : \mathbb{A}^2_k \setminus \{0\} \to \mathbb{A}^2_k$ là phép bao hàm, và cho $\mathcal{E}$ là bó chọc trời $\kappa(0)$ tại gốc tọa độ. Tính cả hai vế của @eq:cech-projection với $\mathcal{F} = \mathcal{O}$ và $i = 0, 1$. Với $i$ nào thì $\pi^i$ là một đẳng cấu?
:::

::: exercise exr:cech-curves {level=2 compute=true}
Cho $q$ có bậc $n$ với $3 \leq n \leq 8$ trong @ex:cech-double-cover, và gọi $g$ là số nguyên nhỏ nhất có $n \leq 2g + 2$. Viết một chương trình tính $h^0$ và $h^1$ của $f^\ast\mathcal{O}(m)$ từ hạng của một ma trận trên hữu hạn đơn thức $t^e$ và $wt^e$. Vì sao hữu hạn đơn thức là đủ, và đa thức $q$ có mặt ở đâu? Nêu các số với $m = 0$ và mọi $n$, và với $-3 \leq m \leq 5$ và $n = 5$.
:::

::: exercise exr:cech-chevalley {level=3}
Cho $f : X \to Y$ là một cấu xạ hữu hạn và toàn ánh, trong đó $X$ là afin và $Y$ là Noether. Chỉ ra rằng $Y$ là afin.

1. Theo quy nạp Noether, ta có thể giả sử rằng mọi lược đồ con đóng của $Y$ có tập nền nhỏ hơn đều là afin. Dùng @cor:cech-reduced để đưa về trường hợp $Y$ rút gọn, rồi dùng iđêan $\mathcal{I}_1$ của một thành phần để đưa về trường hợp $Y$ bất khả quy.
2. Cho $Y$ là nguyên. Đưa về trường hợp $X$ nguyên. Tìm một cấu xạ đơn ánh $u : \mathcal{O}_Y^r \to f_\ast\mathcal{O}_X$ với $r \geq 1$ sao cho $u$ là một đẳng cấu tại điểm tổng quát.
3. Cho $\mathcal{F}$ là mạch lạc trên $Y$. Chỉ ra rằng $H^i(Y, \mathcal{H}om(f_\ast\mathcal{O}_X, \mathcal{F})) = 0$ với $i > 0$. So sánh bó này với $\mathcal{F}^r$ và kết luận rằng $H^1(Y, \mathcal{F}) = 0$.
:::

::: exercise exr:cech-codimension-two {level=3}
Cho $A$ là một miền nguyên Noether chuẩn tắc và $Z \subseteq \operatorname{Spec} A$ là một tập đóng khác rỗng sao cho mỗi iđêan nguyên tố thuộc $Z$ có độ cao ít nhất là $2$. Cho $U = \operatorname{Spec} A \setminus Z$. Chỉ ra rằng $\Gamma(U, \mathcal{O}_U) = A$ và $U$ không afin. Với $A = k[x, y, z]/(xy - z^2)$ và $Z$ là gốc tọa độ, nêu một lớp khác $0$ trong $H^1(U, \mathcal{O}_U)$.
:::

::: exercise exr:cech-affine-factor {level=3}
Cho $X$ là một lược đồ tách và tựa compact trên $k$, cho $B$ là một $k$-đại số, và gọi $p : X \times_k \operatorname{Spec} B \to X$ là phép chiếu.

1. Chỉ ra rằng $H^i(X \times_k \operatorname{Spec} B, \mathcal{F}) \cong H^i(X, p_\ast\mathcal{F})$ với $\mathcal{F}$ tựa mạch lạc. Điều này cho ta gì khi $\mathcal{F} = \mathcal{G} \boxtimes \widetilde{N}$?
2. Cho $X = \mathbb{P}^1_k$, $B = k[s]$, và gọi $D$ là lược đồ con đóng $x^2 = sy^2$ của $\mathbb{P}^1_k \times \mathbb{A}^1_k$. Tính $\Gamma(D, \mathcal{O}_D)$ như một $k[s]$-môđun từ dãy khớp của $D$, và so sánh với một mô tả trực tiếp của $D$.
:::

::: exercise exr:cech-two-planes {level=4}
Trong $\mathbb{A}^4_k$ với các tọa độ $x, y, z, w$, cho $P_1 = \{x = y = 0\}$, $P_2 = \{z = w = 0\}$ và $U = \mathbb{A}^4_k \setminus (P_1 \cup P_2)$.

1. Đặt $U_i = \mathbb{A}^4_k \setminus P_i$. Tìm $U_1 \cap U_2$ và $U_1 \cup U_2$, và chỉ ra rằng $H^i(U_1, \mathcal{O}) = H^i(U_2, \mathcal{O}) = 0$ với $i \geq 2$.
2. Chỉ ra rằng $H^2(U, \mathcal{O}) \cong H^3(\mathbb{A}^4_k \setminus \{0\}, \mathcal{O}) \neq 0$.
3. Kết luận rằng $P_1 \cup P_2$ không phải là tập các không điểm chung của hai hàm. Tìm ba hàm có tập các không điểm chung là tập đó.
:::

::: exercise exr:cech-lean {level=2 lean=true}
Giả sử $f$ và $g$ sinh ra iđêan $A$, và cho $F$, $G$ và $FG$ là các địa phương hóa của $A$ tại $f$, $g$ và $fg$. Chứng minh trong Lean 4 rằng $0 \to A \to F \times G \to FG$ là khớp.

```lean
import Mathlib.RingTheory.Localization.Away.Basic
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

variable {A F G FG : Type*} [CommRing A] [CommRing F] [CommRing G] [CommRing FG]
  [Algebra A F] [Algebra A G] [Algebra A FG] [Algebra F FG] [Algebra G FG]
  [IsScalarTower A F FG] [IsScalarTower A G FG]
  (f g : A) [IsLocalization.Away f F] [IsLocalization.Away g G]

include f g in
theorem standard_injective (h : IsCoprime f g) (a : A)
    (hf : algebraMap A F a = 0) (hg : algebraMap A G a = 0) : a = 0 := by sorry

theorem standard_exact [IsLocalization.Away (f * g) FG] (h : IsCoprime f g)
    (x : F) (y : G) (hxy : algebraMap F FG x = algebraMap G FG y) :
    ∃ a : A, algebraMap A F a = x ∧ algebraMap A G a = y := by sorry
```
:::

## Cùng trao đổi

1. Những kết quả nào của chương này đúng với mọi bó trên mọi không gian, những kết quả nào cần các bó tựa mạch lạc, và những kết quả nào cần một lược đồ tách?
2. “Để tính đối đồng điều, hãy chọn một phủ và làm đại số tuyến tính.” Điều gì phải đúng với phủ đó, và vì sao các ma trận là hữu hạn với $\mathbb{P}^1$ và vô hạn với mặt phẳng bỏ đi gốc tọa độ?
3. Số tập afin mà ta cần để phủ $X$ cho ta một cận cho đối đồng điều của nó. Các ví dụ $\mathbb{P}^n$, $\mathbb{A}^n \setminus \{0\}$ và một đường cong phẳng nói gì về số này?

Dự án: mở rộng chương trình của @exr:cech-curves cho các đường cong phẳng $F = 0$ như trong @ex:cech-plane-curve. Tính $h^0$ và $h^1$ của $\mathcal{O}_C(m)$ với các bậc đến $5$, so sánh $h^0 - h^1$ với các $m$ khác nhau, và dự đoán một công thức.
