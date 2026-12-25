---
title: "Bài tập"
source: content/G9-differential-topology/08-cobordism/exercises.md
source_hash: "135033d8"
translator: agent
reviewed_by: ""
---

::: exercise exr:cobd-three-two {level=1}
Hãy vẽ một mặt compact liên thông có định hướng là một cobordism có định hướng từ ba đường tròn đến hai đường tròn. Đặc trưng Euler của mặt này bằng bao nhiêu? Những số nào là đặc trưng Euler của một cobordism liên thông có định hướng từ ba đường tròn đến hai đường tròn?
:::

::: exercise exr:cobd-zero {level=1}
Cho $M$ gồm bốn điểm với các dấu $+, +, +, -$, và cho $M'$ gồm hai điểm với các dấu $+, +$.

(a) Hãy tìm $[M]$ và $[M']$ trong $\Omega_0 = \mathbb{Z}$.

(b) Một cobordism có định hướng $W$ từ $M$ đến $M'$ không có thành phần đóng là một hợp của các đoạn thẳng. Có bao nhiêu đoạn thẳng có cả hai đầu trong $M$, bao nhiêu đoạn thẳng đi từ $M$ đến $M'$, và bao nhiêu đoạn thẳng có cả hai đầu trong $M'$?

(c) Hãy làm như vậy với $M' = M$. Bây giờ có hai câu trả lời.
:::

::: exercise exr:cobd-sphere-two {level=1}
Giả sử $n \geq 1$. Hãy tìm hai đa tạp compact liên thông có định hướng không vi phôi với nhau và cùng có biên $S^n$. Có vô số đa tạp như vậy không?
:::

::: exercise exr:cobd-sphere-signature {level=1}
Hãy chứng tỏ bằng hai cách rằng $\sigma(S^{4k}) = 0$ với $k \geq 1$: từ định nghĩa, và từ @thm:cobd-signature. Hãy làm như vậy với $S^{2k} \times S^{2k}$.
:::

::: exercise exr:cobd-one {level=2}
(a) Hãy suy ra $\mathfrak{N}_1 = 0$ và $\Omega_1 = 0$ từ sự phân loại các đa tạp compact 1 chiều.

(b) Hãy tìm tất cả các cobordism liên thông từ $S^1$ đến $S^1$, sai khác một vi phôi. Hãy dùng sự phân loại các mặt đóng. Những cobordism nào trong số đó định hướng được? Cobordism nào có đặc trưng Euler lớn nhất?
:::

::: exercise exr:cobd-handlebody {level=2}
Cho $V_g$ là quả cầu $D^3$ có gắn $g$ quai định hướng được chỉ số $1$. Hãy chứng tỏ rằng $\partial V_g$ liên thông và định hướng được, với $\chi = 2 - 2g$. Hãy kết luận rằng mỗi mặt đóng liên thông có định hướng là biên của một đa tạp như vậy.
:::

::: exercise exr:cobd-rp-odd {level=2}
(a) Cho $M$ là một đa tạp đóng với một vi phôi $\tau$ không có điểm bất động sao cho $\tau \circ \tau = \mathrm{id}$. Hãy chứng tỏ rằng $M$ là biên.

(b) Hãy tìm một $\tau$ như vậy trên $\mathbb{R}P^{2k-1}$. *Gợi ý:* không gian $\mathbb{R}^{2k}$ là $\mathbb{C}^k$.
:::

::: exercise exr:cobd-double {level=2}
Hãy chứng minh khẳng định thứ nhất của @prop:cobd-euler mà không dùng @eq:hndl-euler-boundary. Cho $M = \partial W$ với $\dim M$ chẵn, và hãy dùng đa tạp nhân đôi của $W$ (@def:tubn-double).
:::

::: exercise exr:cobd-sum-signature {level=2}
(a) Hãy chứng tỏ rằng $\sigma(M \mathbin{\#} N) = \sigma(M) + \sigma(N)$ với các đa tạp đóng liên thông có định hướng có số chiều $4k$, $k \geq 1$.

(b) Cho $b \geq 0$ và $s$ là các số nguyên. Hãy chứng tỏ rằng có một đa tạp đóng liên thông có định hướng 4 chiều với $\dim H^2(M; \mathbb{R}) = b$ và $\sigma(M) = s$ khi và chỉ khi $|s| \leq b$ và $s \equiv b$ modulo $2$.
:::

::: exercise exr:cobd-cp-signature {level=2}
Hãy viết ra ma trận của các dạng của $\mathbb{C}P^2 \times \mathbb{C}P^2$ và của $\mathbb{C}P^4$ trên $H^4$, và tìm cả hai ký số từ các ma trận này. Sau đó hãy so sánh với phần 3 của @thm:cobd-signature. Ký số cho phép kết luận nào về $\mathbb{C}P^2 \times \mathbb{C}P^2 \sqcup (-\mathbb{C}P^4)$, và không cho phép kết luận nào?
:::

::: exercise exr:cobd-cube {level=2}
Cho $f \colon S^2 \to S^2$ là ánh xạ $z \mapsto z^3$ với $f(\infty) = \infty$.

(a) Hãy tìm tập có khung pháp $f^{-1}(1)$ ứng với cơ sở $b = (1, i)$ của $\mathbb{C} = T_1S^2$. Hãy vẽ tập này.

(b) Bây giờ cho giá trị $w = e^{is}$ đi một vòng quanh đường tròn, $0 \leq s \leq 2\pi$, với cơ sở $(1, i)$ tại mỗi $w$. Ta được một cobordism có khung pháp từ $f^{-1}(1)$ đến $f^{-1}(1)$. Hãy mô tả các thành phần liên thông của cobordism này. Khung pháp thay đổi như thế nào dọc theo chúng?
:::

::: exercise exr:cobd-sphere-bundle {level=3}
Cho $E \to B$ là một phân thớ vectơ trơn có hạng $r \geq 1$ trên một đa tạp đóng, với một độ dài trơn trên các thớ. Gọi $S(E)$ là đa tạp gồm các vectơ có độ dài $1$.

(a) Hãy chứng tỏ rằng $S(E)$ là biên.

(b) Hãy suy ra rằng phân thớ tiếp xúc đơn vị của mỗi đa tạp đóng là biên. Với $S^2$, bạn nhận được đa tạp 3 chiều nào?

(c) Cho $M \to B$ là một phủ kép của một đa tạp đóng. Hãy tìm một phân thớ đường thẳng $E$ với $M \cong S(E)$. Hãy so sánh đa tạp của phần (a) với đa tạp của @exr:cobd-rp-odd.
:::

::: exercise exr:cobd-points {level=3 source=milnor1965}
Cho $M$ là một đa tạp đóng liên thông có số chiều $n \geq 2$. Xét các đa tạp con có khung pháp với đối chiều $n$, tức là các tập hữu hạn gồm các điểm, với một cơ sở của không gian tiếp xúc tại mỗi điểm.

(a) Cho $x$ và $y$ là hai điểm và $c$ là một đường đi từ $x$ đến $y$. Hãy mô tả cách một cơ sở tại $x$ di chuyển dọc theo $c$ đến một cơ sở tại $y$, và chứng tỏ rằng việc này cho một cobordism có khung pháp giữa hai điểm có khung pháp đó. Sai khác một cobordism có khung pháp, kết quả chỉ phụ thuộc vào định hướng của cơ sở.

(b) Hãy chứng tỏ rằng hai điểm trong một bản đồ cùng nhau là biên nếu các cơ sở của chúng có định hướng ngược nhau trong bản đồ này.

(c) Giả sử $M$ có định hướng. Hãy suy ra rằng tập các lớp cobordism có khung pháp là $\mathbb{Z}$, theo tổng các dấu. Vậy $\pi_n(S^n) = \mathbb{Z}$ theo bậc.

(d) Giả sử $M$ không định hướng được. Hãy chứng tỏ rằng có đúng hai lớp.
:::

::: exercise exr:cobd-mapping-torus {level=3}
(a) Cho $M$ là một đa tạp đóng có định hướng. Hãy chứng tỏ rằng $M \times S^1$ là biên có định hướng của một đa tạp compact.

(b) Cho $F$ là một đa tạp đóng có định hướng có số chiều $4k - 1$, và cho $\varphi \colon F \to F$ là một vi phôi bảo toàn định hướng. *Xuyến ánh xạ* $T_\varphi$ là $[0, 1] \times F$ với $(1, x)$ được dán với $(0, \varphi(x))$. Hãy chứng tỏ rằng $\sigma(T_\varphi) = 0$. *Gợi ý:* gọi $L$ là ảnh của ánh xạ biên $\Delta \colon H^{2k-1}(F; \mathbb{R}) \to H^{2k}(T_\varphi; \mathbb{R})$, và dùng @lem:cobd-half.
:::

::: exercise exr:cobd-rp4 {level=3}
Với một đa tạp đóng $M$ có số chiều $n$, gọi $w_1(M) \in H^1(M; \mathbb{Z}/2)$ là lớp nhận giá trị $1$ trên một vòng khi và chỉ khi vòng này đảo ngược định hướng.

(a) Hãy chứng tỏ rằng số $\langle w_1(M)^n, [M] \rangle \in \mathbb{Z}/2$ bằng $0$ nếu $M$ là biên. Vậy số này là một bất biến của cobordism.

(b) Bạn có thể dùng $w_1(M \times N) = w_1(M) \times 1 + 1 \times w_1(N)$. Hãy tính số này với $\mathbb{R}P^4$ và với $\mathbb{R}P^2 \times \mathbb{R}P^2$. Hãy kết luận rằng $\mathfrak{N}_4$ có ít nhất bốn phần tử.
:::

::: exercise exr:cobd-arf {level=4 source=pontryagin1959}
Bài tập này chứng tỏ rằng $\pi_{n+2}(S^n) \cong \mathbb{Z}/2$ với $n \geq 4$. Cho $(S, v)$ là một mặt đóng có khung pháp trong $S^{n+2}$. Với một hợp hữu hạn $C$ của các đường tròn rời nhau được nhúng trong $S$, cho $\nu_C$ là một trường pháp tuyến của $C$ trong $S$. Khi đó $(v, \nu_C)$ là một khung pháp của $C$ trong $S^{n+2}$. Gọi $q(C) \in \mathbb{Z}/2$ là số $\delta$ của nó trong @eq:cobd-delta.

(a) Hãy chứng tỏ rằng $q(C) = 0$ nếu $C$ là biên của một miền compact $F$ của $S$.

(b) Giả sử $C$ và $C'$ hoành với nhau trong $S$. Hãy làm trơn mỗi giao điểm sao cho chiều của các đường tròn khớp với nhau. Hãy chứng tỏ rằng kết quả $C''$ có $q(C'') = q(C) + q(C') + \#(C \cap C')$. Hãy suy ra rằng $q$ là một hàm trên $H_1(S; \mathbb{Z}/2)$ với $q(x + y) = q(x) + q(y) + x \cdot y$.

(c) Giả sử $S$ liên thông, và cho $C \subset S$ là một đường tròn không tách $S$, với $q(C) = 0$. Hãy chứng tỏ rằng $S$ có một cobordism có khung pháp đến mặt nhận được bằng phẫu thuật dọc theo $C$. Giống của mặt này bằng giống của $S$ trừ đi $1$.

(d) Hãy chứng tỏ rằng mỗi mặt có khung pháp có một cobordism có khung pháp đến $\emptyset$ hoặc đến một mặt xuyến mà trên đó $q = 1$ với cả ba lớp khác không. Vậy có nhiều nhất hai phần tử.

(e) Cho $e_1, f_1, \dots, e_g, f_g$ là một cơ sở của $H_1(S; \mathbb{Z}/2)$ với $e_i \cdot f_i = 1$ và mọi tích khác bằng $0$. *Bất biến Arf* là $\sum_i q(e_i) q(f_i)$ [@arf1941]. Bạn có thể dùng sự kiện là bất biến này không phụ thuộc vào cơ sở. Hãy chứng tỏ rằng nó không thay đổi qua một cobordism có khung pháp. *Gợi ý:* cắt cobordism thành các mức.

(f) Lấy hai đường tròn có khung pháp quay thêm một vòng so với khung pháp $u_0$ của đĩa. Hãy chứng tỏ rằng tích của chúng là một mặt xuyến có khung pháp với bất biến Arf bằng $1$.
:::

::: exercise exr:cobd-even {level=2 compute=true}
Bắt đầu với các tổng trực giao của các bản sao của $E_8$, $-E_8$ và $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, với ít nhất một bản sao của dạng cuối. Hãy đổi cơ sở bằng 100 phép trượt ngẫu nhiên (thay vectơ cơ sở thứ $i$ bằng tổng hoặc hiệu của nó với vectơ cơ sở thứ $j$). Kết quả là một dạng có các phần tử nguyên, các phần tử chẵn trên đường chéo và định thức $\pm 1$.

(a) Hãy tính ký số của 1000 dạng như vậy từ các ma trận bằng @alg:cobd-signature. Những số dư nào modulo $8$ xuất hiện?

(b) Hãy làm như vậy với các tổng của $(1)$ và $(-1)$. Có gì khác?
:::

::: exercise exr:cobd-lean {level=2 lean=true}
Đây là @lem:cobd-half trong Lean. Dạng này dương trên $P$ và âm trên $N$, và $V$ là tổng trực tiếp của $P$ và $N$. Không gian con $L$ đẳng hướng và có số chiều bằng một nửa số chiều của $V$. Hãy chứng tỏ rằng $P$ và $N$ có cùng số chiều. Tính đối xứng của dạng được dùng ở đâu?

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

open Module

theorem half_isotropic {V : Type*} [AddCommGroup V] [Module ℝ V]
    [FiniteDimensional ℝ V] (B : LinearMap.BilinForm ℝ V)
    (L P N : Submodule ℝ V) (hL : ∀ x ∈ L, ∀ y ∈ L, B x y = 0)
    (hdim : 2 * finrank ℝ L = finrank ℝ V)
    (hP : ∀ x ∈ P, x ≠ 0 → 0 < B x x) (hN : ∀ x ∈ N, x ≠ 0 → B x x < 0)
    (h : IsCompl P N) : finrank ℝ P = finrank ℝ N := by
  sorry
```
:::

## Cùng trao đổi

- Hai người phân loại các mặt đóng. Một người dùng vi phôi, và người kia dùng cobordism. Mỗi người biết được điều gì, và danh sách nào dễ dùng hơn?
- Trong chương này, tập rỗng là một đa tạp với mọi số chiều. Những phát biểu nào của chương sẽ khó viết hơn nếu không có tập rỗng?
- Ký số được định nghĩa cho một đa tạp, không cần một $W$ nào. Tại sao ký số biết được một điều về mọi $W$ compact có biên $M$?

*Dự án.* Hãy làm một đường tròn tầm thường từ một dải giấy dài hoặc một chiếc thắt lưng, và đánh dấu một mép làm đường cong được đẩy $U^+$. Hãy xoay dải $0$, $1$, $2$ và $4$ nửa vòng trước khi dán hai đầu lại. Với những số nửa vòng nào thì mép này xác định một khung pháp? Hãy đếm số móc nối của hai mép từ một hình vẽ, và so sánh với phần 1 của @thm:cobd-hopf-classes. Sau đó hãy thử với chiếc thắt lưng: giữ cố định một đầu, xoay hai vòng trọn vẹn, và gỡ hai vòng này bằng cách đưa đầu kia đi vòng quanh mà không xoay nó. Cách này có thực hiện được với một vòng trọn vẹn không? Việc này cho thấy phát biểu nào của chương?
