---
title: "Bài tập"
source: content/G5-algebraic-topology/09-cohomology/exercises.md
source_hash: "c449ab23"
translator: agent
reviewed_by: ""
---

::: exercise exr:coh-tensor-zero {level=1}
Hãy chứng minh từ @def:coh-tensor rằng $\mathbb{Z}/2 \otimes \mathbb{Z}/3 = 0$: viết $a \otimes b = 3 (a \otimes b) - 2 (a \otimes b)$. Rồi chỉ ra rằng $\mathbb{Z}/m \otimes \mathbb{Z}/n = 0$ mỗi khi $\gcd(m, n) = 1$.
:::

::: exercise exr:coh-h0 {level=1}
Cho $X$ là một không gian và $G$ là một nhóm abel. Hãy chỉ ra rằng $H^0(X; G)$ là nhóm các hàm từ tập các thành phần liên thông đường của $X$ vào $G$. Với không gian con $X = \{ 0 \} \cup \{ 1/k : k \ge 1 \}$ của $\mathbb{R}$, hãy chỉ ra rằng $H^0(X; \mathbb{Z})$ không đếm được, trong khi $H_0(X)$ đếm được.
:::

::: exercise exr:coh-delta-squared {level=1}
Cho $f$ là một hàm trên các đỉnh của một tam giác $[0, 1, 2]$. Hãy tính $\delta f$ trên ba cạnh và $\delta \delta f$ trên tam giác, và kiểm tra rằng $\delta \delta f = 0$. Rồi chứng minh $\delta \delta = 0$ cho các đối xích của một phức xích bất kỳ.
:::

::: exercise exr:coh-lean-hom {level=1 lean=true}
Hãy chứng minh trong Lean rằng mọi đồng cấu từ $\mathbb{Z}/2$ vào $\mathbb{Z}$ đều bằng $0$. Trong Mathlib, một đồng cấu cộng tính là một hạng thức có kiểu `ZMod 2 →+ ℤ`.

```lean
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

example (f : ZMod 2 →+ ℤ) : f = 0 := by
  sorry
```
:::

::: lean exr:coh-lean-hom
:::

::: exercise exr:coh-sphere-wedge {level=1}
Hãy tính $H^n(S^2 \vee S^4)$ và $H^n(S^1 \times S^1)$ với mọi $n$ nhờ @prop:coh-free-case. Các nhóm này có phân biệt được $S^2 \vee S^4$ với $\mathbb{C}P^2$ không?
:::

::: exercise exr:coh-ext-tor-cyclic {level=2}
Cho $d = \gcd(m, n)$. Hãy chỉ ra rằng $\operatorname{Ext}(\mathbb{Z}/m, \mathbb{Z}/n)$ và $\operatorname{Tor}(\mathbb{Z}/m, \mathbb{Z}/n)$ là các nhóm cyclic cấp $d$, và cho một phần tử sinh của mỗi nhóm. Rồi chỉ ra rằng $\operatorname{Tor}(A, \mathbb{Q}/\mathbb{Z})$ là nhóm con xoắn của $A$ với mọi nhóm abel hữu hạn sinh $A$.
:::

::: exercise exr:coh-klein {level=2}
Hãy tính $H^n(K; \mathbb{Z}/2)$ cho chai Klein $K$ theo hai cách: từ phức Delta @eq:coh-klein-boundary với hệ số trong $\mathbb{Z}/2$, và từ $H_n(K)$ nhờ @thm:coh-uct. Hãy cho các đối chu trình đại diện cho các lớp của $H^1(K; \mathbb{Z}/2)$.
:::

::: exercise exr:coh-lens {level=2}
Cho $k \ge 2$ và $d = \gcd(m, k)$. Hãy chỉ ra rằng $H^n(L(m, r); \mathbb{Z}/k)$ là $\mathbb{Z}/k$ với $n = 0, 3$, và là $\mathbb{Z}/d$ với $n = 1, 2$. Hãy làm một lần từ các đối xích tế bào và một lần nhờ @thm:coh-uct.
:::

::: exercise exr:coh-hom-z2-z {level=2}
Hãy chỉ ra rằng $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) = 0$ và $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/2$. Hãy dùng nhóm thứ nhất và ánh xạ $\operatorname{ev}$ của @thm:coh-uct để chỉ ra rằng $H^1(\mathbb{R}P^2) = 0$. Hãy chỉ ra rằng $H^2(\mathbb{R}P^2) \cong \operatorname{Ext}(\mathbb{Z}/2, \mathbb{Z}) \cong \mathbb{Z}/2$. Hãy dùng nhóm thứ hai để tính $H^n(\mathbb{R}P^2; \mathbb{Q}/\mathbb{Z})$ với mọi $n$.
:::

::: exercise exr:coh-mv-torus {level=2}
Hãy phủ mặt xuyến $T$ bởi hai hình vành khăn mở $A$ và $B$ có giao là hai hình vành khăn rời nhau. Hãy dùng dãy Mayer-Vietoris của @thm:coh-cohomology-axioms để tính $H^n(T)$, và so sánh với @prop:coh-free-case.
:::

::: exercise exr:coh-ext-compute {level=2 compute=true}
Hãy viết một chương trình nhận một ma trận nguyên $P$ và trả về $A = \mathbb{Z}^m / P \mathbb{Z}^k$ và $\operatorname{Ext}(A, \mathbb{Z})$ nhờ dạng chuẩn Smith của $P$ và của $P^T$, và trả về $\operatorname{Ext}(A, \mathbb{Z}/q)$ và $\operatorname{Tor}(A, \mathbb{Z}/q)$ nhờ các quy tắc ước chung lớn nhất. Hãy kiểm thử nó với $q = 4$ trên ma trận có các hàng $(2, 4)$ và $(6, 8)$, và trên ma trận có các hàng $(2, 0)$, $(0, 3)$ và $(0, 0)$.
:::

::: exercise exr:coh-cohomology-compute {level=2 compute=true}
Hãy viết một chương trình tính $H^n(X; \mathbb{Z})$ và $H^n(X; \mathbb{Z}/p)$ cho một phức Delta hữu hạn từ các ma trận chuyển vị của các ma trận biên của nó (@alg:coh-coboundary), và tính cùng các nhóm đó từ $H_n(X)$ nhờ @alg:coh-uct. Hãy kiểm tra rằng hai phương pháp cho cùng kết quả trên mặt xuyến, $\mathbb{R}P^2$, chai Klein, $S^1 \vee S^1$ và các không gian xạ ảnh $\mathbb{R}P^n$ với $n \le 6$.
:::

::: exercise exr:coh-uct-proof {level=3}
Hãy chứng minh @thm:coh-uct theo một cách thứ hai, cho một phức xích $C$ gồm các nhóm abel tự do hạng hữu hạn và bằng $0$ ở mọi bậc trừ hữu hạn bậc. Hãy dùng dạng chuẩn Smith để viết $C$ thành một tổng trực tiếp của các phức thuộc hai loại: $\mathbb{Z}$ ở một bậc, và $\mathbb{Z} \xrightarrow{d} \mathbb{Z}$ ở hai bậc kề nhau với $d \ge 1$. Hãy kiểm tra định lý cho mỗi loại, và chỉ ra rằng cả hai vế của @eq:coh-uct biến tổng trực tiếp thành tổng trực tiếp.
:::

::: exercise exr:coh-hom-ext-sequence {level=3}
Cho $0 \to G' \to G \to G'' \to 0$ là một dãy khớp ngắn các nhóm abel, và cho $A$ là một nhóm abel. Hãy chứng minh rằng có một dãy khớp
$$ 0 \to \operatorname{Hom}(A, G') \to \operatorname{Hom}(A, G) \to \operatorname{Hom}(A, G'') \to \operatorname{Ext}(A, G') \to \operatorname{Ext}(A, G) \to \operatorname{Ext}(A, G'') \to 0 , $$
và rằng các ánh xạ của nó không phụ thuộc vào giải thức tự do của $A$ dùng để định nghĩa $\operatorname{Ext}$. Hãy dùng @thm:coh-ext-well-defined. Hãy áp dụng nó cho $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$.
:::

::: exercise exr:coh-h1-direct {level=3}
Hãy chứng minh @prop:coh-h1-hom với $G = \mathbb{Z}$ mà không dùng định lý hệ số phổ dụng. Với một đối chu trình bậc $1$ $\varphi$ của một không gian liên thông đường $X$, hãy chỉ ra rằng $[\gamma] \mapsto \varphi(\gamma)$ là một đồng cấu $\pi_1(X, x_0) \to \mathbb{Z}$ được định nghĩa tốt. Rồi chỉ ra rằng mỗi đồng cấu nảy sinh theo cách này từ đúng một lớp của $H^1(X)$.
:::

::: exercise exr:coh-circle-graphs {level=3}
Cho $X$ là một đồ thị hữu hạn liên thông với $V$ đỉnh và $E$ cạnh. Hãy chọn một cây tối đại $T$ và các vòng $\gamma_e$ của @thm:svk-graph-free, mỗi vòng cho một trong $E - V + 1$ cạnh $e$ nằm ngoài $T$. Hãy chứng minh trực tiếp rằng $f \mapsto (\deg (f \circ \gamma_e))_e$ là một đẳng cấu $[X, S^1] \to \mathbb{Z}^{E - V + 1}$. Hãy so sánh với @thm:coh-circle-maps và với $H^1(X)$ tính từ các đối xích của đồ thị.
:::

::: exercise exr:coh-alexander {level=4 source=alexander1936}
Alexander và Kolmogorov định nghĩa đối đồng điều bằng các hàm trên các bộ điểm. Với một không gian $X$ và một nhóm abel $G$, cho $\bar{C}^n(X; G)$ là nhóm mọi hàm $\varphi \colon X^{n+1} \to G$, với
$$ (\delta \varphi)(x_0, \dots, x_{n+1}) = \sum_{i=0}^{n+1} (-1)^i \varphi(x_0, \dots, \hat{x}_i, \dots, x_{n+1}) . $$
Ta gọi $\varphi$ là bằng không địa phương nếu có một phủ mở $\mathcal{U}$ của $X$ sao cho $\varphi$ triệt tiêu trên mỗi bộ nằm trong một tập của $\mathcal{U}$. Hãy chỉ ra rằng các hàm bằng không địa phương tạo thành một phức con, và cho $H^n_{AS}(X; G)$ là đối đồng điều của thương. Hãy chỉ ra rằng $H^0_{AS}(X; G)$ là nhóm các hàm hằng địa phương $X \to G$. Với không gian con $X = \{ 0 \} \cup \{ 1/k : k \ge 1 \}$ của $\mathbb{R}$, hãy so sánh $H^0_{AS}(X; \mathbb{Z})$ với $H^0(X; \mathbb{Z})$.
:::

::: exercise exr:coh-group-extensions {level=4 source=eilenbergmaclane1942}
Một mở rộng của $A$ bởi $G$ là một dãy khớp ngắn $0 \to G \to E \to A \to 0$ các nhóm abel. Hai mở rộng là tương đương nếu có một đẳng cấu giữa các nhóm ở giữa mà là ánh xạ đồng nhất trên $G$ và trên $A$. Cho $0 \to F_1 \xrightarrow{r} F_0 \to A \to 0$ là một giải thức tự do. Cho trước một mở rộng, hãy nâng ánh xạ $F_0 \to A$ thành $F_0 \to E$, và thu hẹp nó về $F_1$, nơi nó nhận giá trị trong $G$. Hãy chỉ ra rằng điều này cho một song ánh từ các lớp tương đương của các mở rộng lên $\operatorname{Ext}(A, G)$, và rằng mở rộng chẻ ra được đưa về $0$. Hãy liệt kê các mở rộng của $\mathbb{Z}/p$ bởi $\mathbb{Z}/p$ với một số nguyên tố $p$.
:::
