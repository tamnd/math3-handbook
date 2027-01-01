---
title: "Bài tập"
source: content/G11-characteristic-classes/01-classifying-spaces/exercises.md
source_hash: "a18fa181"
translator: agent
reviewed_by: ""
---

::: exercise exr:clsp-mobius-rp1 {level=1}
Hãy chứng tỏ rằng vòng $g$ của @eq:clsp-mobius-loop là một phép đồng phôi $S^1 \to \mathbb{R}P^1$. Từ đó suy ra rằng phân thớ tự nhiên $\gamma_1(\mathbb{R}^2)$ trên $\mathbb{R}P^1$ đẳng cấu với một dải Möbius.
:::

::: exercise exr:clsp-hom-line {level=1}
Cho $L$ là một phân thớ đường trên một không gian $B$. Hãy chứng tỏ rằng $\operatorname{Hom}(L, L)$ là tầm thường.
:::

::: exercise exr:clsp-square-line {level=1}
Cho $L$ là một phân thớ đường thực có một mêtric. Hãy chứng tỏ rằng $L \otimes L$ là tầm thường. *Gợi ý:* dùng phần 2 của @prop:clsp-metric.
:::

::: exercise exr:clsp-gr24-complex {level=1}
Hãy liệt kê các ô Schubert của $\operatorname{Gr}_2(\mathbb{C}^4)$ cùng với số chiều của chúng, theo thứ tự $(1, 2)$, $(1, 3)$, $(2, 3)$, $(1, 4)$, $(2, 4)$, $(3, 4)$. So sánh với @ex:clsp-gr24.
:::

::: exercise exr:clsp-cone {level=1}
Cho $Y$ là một không gian Hausdorff compact, và cho $CY$ là nón nhận được từ $Y \times I$ khi co $Y \times \{ 1 \}$ thành một điểm. Hãy chứng tỏ rằng $CY$ là compact, Hausdorff và co rút được. Từ đó suy ra rằng mỗi phân thớ trên $CY$ là tầm thường.
:::

::: exercise exr:clsp-gr37 {level=2 compute=true}
Hãy viết một chương trình liệt kê các ký hiệu Schubert của $\operatorname{Gr}_3(\mathbb{R}^7)$, hoặc dùng gói `examples/G11/schubert`. Gọi $c_r$ là số ô có số chiều $r$, và gọi $P(t) = \sum_r c_r t^r$ là *đa thức đếm ô*. Hãy tìm mọi $c_r$, tổng số ô và $P(-1)$. So sánh các số này với @cor:clsp-cell-count.
:::

::: exercise exr:clsp-tangent-gr {level=2}
Cho $\mathbb{F} = \mathbb{R}$, và xem $\operatorname{Gr}_k(\mathbb{R}^N)$ là đa tạp con $\mathcal{P}$ của phần 1 của @prop:clsp-smooth.

(a) Cho $P \in \mathcal{P}$. Hãy chứng tỏ rằng không gian tiếp xúc $T_P \mathcal{P}$ là không gian các ma trận đối xứng $X$ thỏa mãn $X = P X (I - P) + (I - P) X P$.

(b) Hãy chứng tỏ rằng $X \mapsto X|_{P \mathbb{R}^N}$ cho một đẳng cấu phân thớ từ $T \mathcal{P}$ lên $\operatorname{Hom}(\gamma_k, \gamma_k^\perp)$, trong đó $\gamma_k^\perp$ là phân thớ bù của $\gamma_k$ trong $\varepsilon^N$.
:::

::: exercise exr:clsp-clutching-sum {level=2}
Cho $f \colon S^{n-1} \to \mathrm{U}(k)$ và $g \colon S^{n-1} \to \mathrm{U}(l)$ là các ánh xạ. Hãy chứng tỏ rằng $E_f \oplus E_g \cong E_{f \oplus g}$ và rằng phân thớ đối ngẫu $E_f^*$ đẳng cấu với $E_{\bar{f}}$. Trên $S^2$, nếu $E_f$ có số $m$, thì $E_f^*$ có số nào?
:::

::: exercise exr:clsp-rp2-bundles {level=3}
Bài tập này dựng vô hạn phân thớ thực hạng $2$ trên $\mathbb{R}P^2$. Đặt $a(x) = -x$ trên $S^2$ và $\rho = \operatorname{diag}(1, -1)$. Với một số nguyên chẵn $m$, đặt $f(x) = R(m \theta)$ tại điểm $x = (\cos \theta, \sin \theta, 0)$ của đường xích đạo, trong đó $R(\alpha)$ là phép quay một góc $\alpha$.

(a) Hãy chứng tỏ rằng $f(-x) \rho f(x) = \rho$.

(b) Hãy chứng tỏ rằng $\tilde{a}(x, v)_\pm = (-x, \rho v)_\mp$ là một ánh xạ $E_f \to E_f$ được định nghĩa tốt, tuyến tính trên các thớ, với $\tilde{a} \circ \tilde{a} = \mathrm{id}$.

(c) Gọi $E$ là thương của $E_f$ theo $\tilde{a}$. Hãy chứng tỏ rằng $E$ là một phân thớ hạng $2$ trên $\mathbb{R}P^2$ có phân thớ kéo lùi lên $S^2$ là $E_f$.

(d) Dùng @prop:clsp-over-s2, hãy suy ra rằng các phân thớ ứng với $m = 0, 2, 4, \dots$ đôi một không đẳng cấu.
:::

::: exercise exr:clsp-lean {level=2 lean=true}
Đây là trường hợp tích của @def:vbd-pullback trong Lean, không có cấu trúc tuyến tính. Tập `pullbackSet f` là phân thớ kéo lùi của tích $B \times F$ qua $f$. Hãy chứng tỏ rằng nó đồng phôi với $X \times F$.

```lean
import Mathlib.Topology.Constructions
import Mathlib.Topology.Constructions.SumProd
import Mathlib.Topology.Homeomorph.Defs

def pullbackSet {X B F : Type*} (f : X → B) : Set (X × (B × F)) :=
  {p | f p.1 = p.2.1}

theorem pullback_trivial {X B F : Type*} [TopologicalSpace X] [TopologicalSpace B]
    [TopologicalSpace F] (f : X → B) (hf : Continuous f) :
    Nonempty (pullbackSet (F := F) f ≃ₜ X × F) := by
  sorry
```
:::

::: exercise exr:clsp-sphere-infinity {level=2}
Đặt $S^\infty = V_1(\mathbb{R}^\infty)$, và cho $X$ là một phức CW. Hãy chứng tỏ rằng $[X, S^\infty]$ có đúng một phần tử. Từ đó suy ra rằng nếu một ánh xạ $X \to \mathbb{R}P^\infty$ có dạng $q \circ h$ với một ánh xạ $h \colon X \to S^\infty$ nào đó, thì nó là ánh xạ phân loại của một phân thớ đường tầm thường. Ở đây $q$ là ánh xạ của @prop:clsp-frames.
:::

::: exercise exr:clsp-tangent-sphere {level=2}
Cho $n \geq 1$ và $\mathbf{e} = \mathbf{e}_{n+1}$. Đồng nhất $\mathbb{R}^n$ với $\mathbf{e}^\perp$, và với một vectơ đơn vị $u$, gọi $r_u(y) = y - 2 \langle y, u \rangle u$ là phép phản xạ ứng với $u$. Dùng ánh xạ $R$ của @lem:clsp-rotation.

(a) Hãy chứng tỏ rằng $h_+(x, v) = R(\mathbf{e}, x) v$ trên $D_+$ và $h_-(x, v) = R(-\mathbf{e}, x) r_{\mathbf{e}_1} v$ trên $D_-$ là các khung của $TS^n$. Hãy chứng tỏ rằng hàm dán là $f(x) = r_x r_{\mathbf{e}_1}$, một ánh xạ $S^{n-1} \to SO(n)$.

(b) Hãy chứng tỏ rằng $f \oplus 1 \colon S^{n-1} \to SO(n + 1)$ đồng luân với một ánh xạ hằng. Dùng @thm:clsp-clutching, hãy suy ra rằng $TS^n \oplus \varepsilon^1 \cong \varepsilon^{n+1}$. Đây là một chứng minh thứ hai của @ex:clsp-spheres-stable.
:::

::: exercise exr:clsp-hopf-cp {level=2}
Cho $n \geq 1$, đặt $\mathbb{C}P^n = \operatorname{Gr}_1(\mathbb{C}^{n+1})$, và cho $p \colon S^{2n+1} \to \mathbb{C}P^n$ biến $z$ thành đường thẳng $\mathbb{C} z$.

(a) Hãy chứng tỏ rằng $p$ là một phân thớ với thớ $S^1$.

(b) Hãy chứng tỏ rằng $\pi_i(S^1) = 0$ với $i \geq 2$.

(c) Hãy suy ra rằng $\pi_i(S^{2n+1}) \cong \pi_i(\mathbb{C}P^n)$ với $i \geq 3$ và rằng $\pi_2(\mathbb{C}P^n) \cong \mathbb{Z}$.
:::

::: exercise exr:clsp-projections {level=2}
Cho $X$ là compact và Hausdorff. Cho $P \colon X \to M_N(\mathbb{F})$ là một ánh xạ liên tục, với $P(x)^2 = P(x) = P(x)^*$ và $\operatorname{tr} P(x) = k$ với mọi $x$.

(a) Hãy chứng tỏ rằng $E(P) = \{ (x, v) \in X \times \mathbb{F}^N : P(x) v = v \}$ là một phân thớ hạng $k$, và rằng $E(P) \oplus E(I - P) \cong \varepsilon^N$.

(b) Hãy chứng tỏ rằng mỗi phân thớ hạng $k$ trên $X$ đẳng cấu với $E(P)$ với một số $N$ nào đó và một ánh xạ $P$ như vậy nào đó.
:::

::: exercise exr:clsp-dual-grassmannian {level=3}
Gọi $J$ là ma trận với $J \mathbf{e}_i = \mathbf{e}_{N+1-i}$. Với một ký hiệu $\sigma$ của $\operatorname{Gr}_k(\mathbb{R}^N)$, gọi $\sigma^*$ là dãy các số $N + 1 - m$ với $m \notin \sigma$, xếp theo thứ tự tăng dần.

(a) Hãy chứng tỏ rằng $P \mapsto J (I - P) J$ là một phép đồng phôi $\operatorname{Gr}_k(\mathbb{R}^N) \to \operatorname{Gr}_{N-k}(\mathbb{R}^N)$. Trên các phẳng, nó biến $Q$ thành $J(Q^\perp)$.

(b) Hãy chứng tỏ rằng nó biến $e(\sigma)$ lên $e(\sigma^*)$, và rằng $n(\sigma^*) = n(\sigma)$. *Gợi ý:* tổng $\sum_i (\sigma_i - i)$ đếm các cặp $(m, s)$ với $s \in \sigma$, $m \notin \sigma$ và $m < s$.
:::

::: exercise exr:clsp-so4 {level=3}
Đồng nhất $\mathbb{R}^4$ với các quaternion $\mathbb{H}$. Khi đó $S^3$ là nhóm các quaternion đơn vị, và nhóm này là $SU(2)$. Với $p \in S^3$, đặt $L_p x = p x$.

(a) Hãy chứng tỏ rằng $(p, B) \mapsto L_p (1 \oplus B)$ là một phép đồng phôi $S^3 \times SO(3) \to SO(4)$.

(b) Dùng @prop:covr-so3, hãy suy ra $\pi_3(SO(4)) \cong \pi_3(S^3) \times \pi_3(S^3)$.

(c) Dùng phần 2 của @thm:oint-hopf-degree, hãy chứng tỏ $\pi_3(S^3) \cong \mathbb{Z}$. Chuyển từ các ánh xạ tự do sang các ánh xạ có điểm gốc như trong nhận xét sau @lem:clsp-groups, và chứng tỏ rằng bậc có tính cộng. Vậy $\pi_3(SO(4)) \cong \mathbb{Z}^2$.
:::

::: exercise exr:clsp-rank2-low {level=3}
Cho $X$ là một phức CW có số chiều nhiều nhất $3$, và cho $E$ là một phân thớ phức hạng $2$ trên $X$. Hãy chứng tỏ rằng $E \cong L \oplus \varepsilon^1$ với một phân thớ đường $L$ nào đó, và rằng $L \cong \Lambda^2 E$. Vậy hai phân thớ như vậy đẳng cấu khi và chỉ khi các phân thớ đường định thức của chúng đẳng cấu.
:::

::: exercise exr:clsp-stiefel {level=4 source=hatcher2002}
Cho $1 \leq k < N$, và gọi $V_k(\mathbb{R}^N)$ là không gian các danh sách trực chuẩn gồm $k$ vectơ trong $\mathbb{R}^N$.

(a) Hãy chứng tỏ rằng $(x_1, \dots, x_k) \mapsto x_1$ là một phân thớ $V_k(\mathbb{R}^N) \to S^{N-1}$ với thớ $V_{k-1}(\mathbb{R}^{N-1})$. *Gợi ý:* dùng $R(\mathbf{e}_1, x)$ của @lem:clsp-rotation trên $S^{N-1} \setminus \{ -\mathbf{e}_1 \}$.

(b) Hãy chứng tỏ rằng $\pi_i(V_k(\mathbb{R}^N)) = 0$ với $0 \leq i \leq N - k - 1$.

(c) Cho $1 \leq k \leq N$. Hãy chứng tỏ rằng $\pi_i(V_k(\mathbb{C}^N)) = 0$ với $0 \leq i \leq 2N - 2k$.
:::

## Cùng trao đổi

- Một phân thớ trên $X$ là một ánh xạ vào $\operatorname{Gr}_k$, sai khác đồng luân. Ở dạng này, những câu hỏi nào về phân thớ trở nên dễ hơn, và những câu hỏi nào trở nên khó hơn?
- Trên $S^1$ có hai phân thớ đường thực, nhưng $\mathbb{R}P^1$ có một vòng cho mỗi số nguyên. Vì sao chương này cần $\mathbb{R}P^\infty$ chứ không phải $\mathbb{R}P^1$?
- Chương này chứng minh rằng mỗi đa tạp là một đáy tốt bằng các hình lập phương, không bằng một công cụ trơn. Một chứng minh bằng một hàm Morse sẽ cần những gì?

*Dự án.* Hãy làm một dải giấy với một nửa vòng xoắn và một dải với hai nửa vòng xoắn, và vẽ tám đoạn thẳng cắt ngang dải tại tám chỗ. Đặt mỗi dải quanh một đường tròn trên mặt bàn, và đọc các đoạn thẳng như các phương. Khi đi hết một vòng, phương này quay bao nhiêu lần? So sánh với @fig:clsp-mobius và với vòng của @eq:clsp-mobius-loop. Sau đó hãy cắt dải có một nửa vòng xoắn dọc theo đường tròn giữa của nó. Kết quả có phải là một dải Möbius không? Hãy đếm số nửa vòng xoắn của nó, và so sánh với @exr:clsp-square-line.
