---
title: Bài tập
source: content/F14-monoidal-categories/01-monoidal-categories/exercises.md
source_hash: "3b61d3ea"
translator: agent
reviewed_by: ""
---

::: exercise exr:mnct-pentagon-sets {level=1}
Cho $X$, $Y$, $Z$ và $T$ là các tập hợp. Theo dõi phần tử $(((x, y), z), t)$ dọc theo cả hai đường đi của ngũ giác cho tích của các tập hợp. Sau đó theo dõi $((x, \ast), y)$ dọc theo cả hai phía của tam giác.
:::

::: exercise exr:mnct-rho-unit {level=1}
Chứng minh rằng $\rho_{A \otimes I} = \rho_A \otimes 1_I$ và $\lambda_{I \otimes A} = 1_I \otimes \lambda_A$ với mỗi vật $A$ của một phạm trù monoidal. Bạn cần tiên đề nào?
:::

::: exercise exr:mnct-end-unit {level=1}
Tìm $\operatorname{End}(I)$ cho các tập hợp với tích $X \times Y$, cho các tập hợp với hợp rời, cho các $K$-không gian, và cho các không gian $G$-phân bậc. Trong mỗi trường hợp, nó có bao nhiêu phần tử nếu $K$ có $q$ phần tử?
:::

::: exercise exr:mnct-power-set {level=1}
Cho $P(X)$ là tập các tập con của $X$, với $\varphi(S, T) = S \times T$ và $\varphi_0(\ast) = \{\ast\}$ như trong @ex:mnct-functors.

1. Kiểm tra @eq:mnct-lax-assoc và @eq:mnct-lax-unit trên các phần tử.
2. Chứng minh rằng không có lựa chọn nào của $\varphi$ và $\varphi_0$ làm cho $P$ thành một hàm tử monoidal mạnh.
3. Với $M \subseteq X \times Y$, cho $\psi(M) = (p(M), q(M))$, trong đó $p$ và $q$ là các phép chiếu tới $X$ và $Y$. Tính $\psi(\varphi(S, T))$. Chú ý tới tập rỗng.
:::

::: exercise exr:mnct-topological-group {level=2}
Dành cho bạn đọc của G1. Cho $G$ là một nhóm tôpô với phần tử trung hòa $e$. Nhóm cơ bản $\pi_1(G, e)$ có tích $[f] \cdot [g] = [f * g]$, đi theo vòng lặp $f$ trước rồi theo vòng lặp $g$. Cho $[f] \star [g]$ là lớp của vòng lặp $t \mapsto f(t) g(t)$.

1. Chứng minh rằng tích $\star$ được định nghĩa tốt, và cả hai tích có đơn vị là lớp của vòng lặp hằng.
2. Từ @thm:mnct-eckmann-hilton, suy ra rằng $\pi_1(G, e)$ giao hoán và $f * g$ đồng luân với $t \mapsto f(t) g(t)$.
3. Bạn đã dùng những tính chất nào của một nhóm cho tích của $G$?
:::

::: exercise exr:mnct-invariants {level=2}
Với một biểu diễn $V$ của $G$, cho $V^G$ là không gian các vectơ $v$ có $gv = v$ với mọi $g \in G$. Chứng minh rằng $V \mapsto V^G$ là một hàm tử monoidal lỏng từ $\operatorname{Rep}_K(G)$ tới $\mathsf{Vect}_K$, và mỗi ánh xạ $\varphi_{V, W} \colon V^G \otimes W^G \to (V \otimes W)^G$ là đơn ánh. Cho $V$ và $W$ có số chiều $1$ với các đồng cấu $\chi, \psi \colon G \to K^\times$. Khi nào $\varphi_{V, W}$ là một đẳng cấu?
:::

::: exercise exr:mnct-graded-characters {level=2}
Lấy hàm tử đồng nhất của $\mathsf{Vect}_K(G)$ với cấu trúc monoidal là các ánh xạ đồng nhất. Chứng minh rằng các phép biến đổi tự nhiên monoidal từ nó tới chính nó tương ứng với các đồng cấu $\chi \colon G \to K^\times$. Có bao nhiêu phép như thế với $G = \mathbb{Z}/2$?
:::

::: exercise exr:mnct-one-object {level=2}
Một vị nhóm $M$ cho một phạm trù với một vật $\ast$, với các phần tử của $M$ là các cấu xạ và tích của $M$ là phép hợp thành.

1. Chứng minh rằng phạm trù này có một cấu trúc monoidal khi và chỉ khi $M$ giao hoán.
2. Cho $M$ giao hoán, và cho $\otimes$ là tích của $M$ trên các cấu xạ. Chứng minh rằng $\alpha = 1$ và $\lambda = \rho$, và mỗi phần tử khả nghịch của $M$ có thể là $\lambda$ này.
:::

::: exercise exr:mnct-equivalence-compose {level=2}
Chứng minh rằng hợp thành của hai tương đương monoidal là một tương đương monoidal. Suy ra rằng "tương đương monoidal" là một quan hệ tương đương trên các phạm trù monoidal.
:::

::: exercise exr:mnct-identity-endomorphisms {level=3}
1. Tìm các phép biến đổi tự nhiên từ hàm tử đồng nhất của $\mathsf{Mod}_R$ tới chính nó với $R = \mathbb{Z}$, với vành $M_n(K)$ và với đại số nhóm $K[S_3]$.
2. Chứng minh rằng với phạm trù các nhóm abel hữu hạn, chúng tương ứng với các họ $(c_n)_{n \ge 1}$ có $c_n \in \mathbb{Z}/n$ sao cho $\mathbb{Z}/n \to \mathbb{Z}/m$ gửi $c_n$ tới $c_m$ với mỗi ước $m$ của $n$. Tìm một phép biến đổi không phải là phép nhân với một số nguyên.
:::

::: exercise exr:mnct-normalize {level=3}
Cho $\omega \colon G^3 \to K^\times$ là một 3-đối chu trình.

1. Chứng minh rằng mỗi đối bờ là một 3-đối chu trình.
2. Chứng minh rằng $\omega(1, 1, 1) = 1$.
3. Tìm một ánh xạ $\beta \colon G^2 \to K^\times$ sao cho $\omega \cdot \partial \beta$ là chuẩn hóa. Gợi ý: $\omega(a, 1, b) = \omega(a, 1, 1) \, \omega(1, 1, b)$.
:::

::: exercise exr:mnct-z3 {level=3}
Cho $n \ge 2$. Với $0 \le b, c < n$, cho $\kappa(b, c) = 1$ nếu $b + c \ge n$, và $0$ trong trường hợp khác. Đây là số nhớ khi ta cộng $b$ và $c$ modulo $n$. Với $\zeta \in K$ có $\zeta^n = 1$, cho
$$ \omega_\zeta(a, b, c) = \zeta^{a \kappa(b, c)} \qquad (0 \le a, b, c < n) . $$ {#eq:mnct-cyclic}

1. Chứng minh rằng $\omega_\zeta$ là một 3-đối chu trình chuẩn hóa của $\mathbb{Z}/n$. Gợi ý: $\kappa(b, c) = (b + c - [b + c])/n$, trong đó $[x]$ là số dư của $x$ modulo $n$.
2. Với một 3-đối chu trình $\omega$ của $\mathbb{Z}/n$, cho $N(\omega) = \prod_{j = 0}^{n - 1} \omega(1, j, 1)$. Chứng minh rằng $N(\partial \beta) = 1$ với mỗi $\beta$ và $N(\omega_\zeta) = \zeta$.
3. Cho $n = 3$, $K = \mathbb{C}$ và $\zeta, \xi \in \{1, e^{2 \pi i/3}, e^{4 \pi i/3}\}$. Chứng minh rằng hàm tử đồng nhất chỉ mở rộng được thành một hàm tử monoidal mạnh $\mathsf{Vect}_{\mathbb{C}}(\mathbb{Z}/3, \omega_\zeta) \to \mathsf{Vect}_{\mathbb{C}}(\mathbb{Z}/3, \omega_\xi)$ khi $\zeta = \xi$.
:::

::: exercise exr:mnct-cyclic-classes {level=4 source=etingof2015}
Hai 3-đối chu trình thuộc cùng một lớp nếu thương của chúng là một đối bờ. Chứng minh rằng với $n \ge 2$, nhóm cyclic $\mathbb{Z}/n$ có đúng $n$ lớp 3-đối chu trình với giá trị trong $\mathbb{C}^\times$. Gợi ý: với một đối chu trình $\omega$, cho $F(a) = \prod_{j} \omega(a, j, 1)$, và nhân các phương trình @eq:mnct-cocycle cho $(a, b, j, 1)$ trên mọi $j$.
:::

::: exercise exr:mnct-compute-z4 {level=2 compute=true}
Dùng gói `cocycle` cho $G = \mathbb{Z}/4$. Hàm `Carry(4, k)` là đối chu trình @eq:mnct-cyclic với $\zeta = i^k$, và `Invariant` tính số mũ của $N(\omega)$.

1. Kiểm tra ngũ giác với $k = 0, 1, 2, 3$, và tính `Invariant`. Mỗi lần kiểm tra có $256$ phương trình.
2. Nhân giá trị của `Carry(4, 1)` tại $(1, 1, 1)$ với thừa số $i$. Bây giờ có bao nhiêu trong số $256$ phương trình không đúng?
:::

::: exercise exr:mnct-lean-units {level=2 lean=true}
Trong Mathlib, `λ_ X` và `ρ_ X` là các phép đơn vị của vật `X`, `𝟙_ C` là vật đơn vị, còn `f ▷ X` và `X ◁ f` là $f \otimes 1_X$ và $1_X \otimes f$. Chứng minh @eq:mnct-kelly-unit trong Lean mà không dùng bổ đề `unitors_equal`.

```lean
import Mathlib.CategoryTheory.Monoidal.Category
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] :
    (λ_ (𝟙_ C)).hom = (ρ_ (𝟙_ C)).hom := by
  sorry
```
:::

## Cùng trao đổi

- *Hãy dạy lại.* Giải thích cho một người bạn vì sao ngũ giác cần bốn nhân tử chứ không phải ba. Dùng ánh xạ $-\alpha$ trên các không gian vectơ, và để bạn ấy đếm các dấu.
- Một cuốn sách viết $(A \times B) \times C = A \times (B \times C)$ cho các tập hợp, "sai khác phép đồng nhất hóa thông thường". Những phát biểu nào của chương này bị mất nếu bạn đọc mọi đẳng cấu như đẳng thức?
- Dự án: chọn một nhóm cấp $4$ hoặc $6$ và viết một chương trình liệt kê các 3-đối chu trình chuẩn hóa của nó với giá trị $\pm 1$. Tìm xem những đối chu trình nào trong số đó khác nhau một đối bờ.
