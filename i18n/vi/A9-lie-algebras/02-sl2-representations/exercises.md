---
title: "Bài tập"
source: content/A9-lie-algebras/02-sl2-representations/exercises.md
source_hash: "d3cefc44"
translator: agent
reviewed_by: ""
---

Mọi môđun là môđun hữu hạn chiều trên $\mathfrak{sl}_2(\mathbb{C})$, trừ khi bài tập nói khác.

::: exercise exr:sltw-v3-matrices {level=1}
Viết ra các ma trận của $e$, $h$ và $f$ trên $V(3)$ trong cơ sở chuẩn. Kiểm tra $[e, f] = h$ bằng chúng.
:::

::: exercise exr:sltw-weights-of-tensor {level=1}
Tìm các trọng của $V(2) \otimes V(1)$ cùng các bội của chúng. Những môđun bất khả quy nào xuất hiện trong nó?
:::

::: exercise exr:sltw-adjoint {level=1}
Bắt đầu từ vectơ nguyên thủy $v_0 = e$ của môđun phụ hợp của $\mathfrak{sl}_2$. Tính $v_1$ và $v_2$ như trong @thm:sltw-classification, và cho một đẳng cấu từ $V(2)$ đến môđun phụ hợp.
:::

::: exercise exr:sltw-read-multiplicities {level=1}
Một môđun có các bội $n_0 = 3$, $n_1 = 2$, $n_2 = 2$, $n_3 = 2$, $n_4 = 1$, và $n_\lambda = 0$ với $\lambda \ge 5$. Tìm các hạng tử và số chiều của nó.
:::

::: exercise exr:sltw-commutation {level=2}
Bài tập này là bản đối xứng của @lem:sltw-commutation.

1. Chứng minh $[h, e^k] = 2ke^k$ và $[f, e^k] = -ke^{k-1}(h + k - 1)$ với $k \ge 1$, trên mọi môđun, bằng cách chuyển $f$ qua từng nhân tử $e$ một.
2. Cho $v$ là một vectơ nguyên thủy có trọng $\lambda$. Tìm vô hướng $s$ với $e^kf^kv = sv$.
:::

::: exercise exr:sltw-c-scalar {level=2}
Chứng minh @prop:sltw-c-scalar không dùng bổ đề Schur: tính $cv_i$ cho mỗi vectơ của cơ sở chuẩn từ @eq:sltw-action. Sau đó tìm vết của $c$ trên $V(m)$.
:::

::: exercise exr:sltw-count {level=2}
Cho $V$ là một môđun. Cho một chứng minh thứ hai của @cor:sltw-count bằng cách đếm các vectơ nguyên thủy.

1. Chỉ ra rằng số các hạng tử bất khả quy của $V$ là $\dim \ker e$.
2. Chỉ ra rằng $e : V_\lambda \to V_{\lambda+2}$ là toàn ánh với mọi số nguyên $\lambda \ge -1$.
3. Suy ra rằng $\dim \ker e = \dim V_0 + \dim V_1$.
:::

::: exercise exr:sltw-square-of-v2 {level=2}
1. Chỉ ra rằng $S^2V(2) \cong V(4) \oplus V(0)$ và $\Lambda^2V(2) \cong V(2)$.
2. Tìm một vectơ nguyên thủy có trọng $0$ trong $S^2V(2)$. Bạn đã thấy biểu thức này ở đâu, nếu $v_0, v_1, v_2$ được đọc như các hệ số của một đa thức bậc hai?
:::

::: exercise exr:sltw-sl3 {level=2}
Chứng minh lại @prop:sltw-sl3-restrictions, không dùng Mục 2.7.

1. Cho $u_1, \dots, u_r$ là các vectơ nguyên thủy độc lập tuyến tính trong một môđun $V$. Chỉ ra rằng tổng của các môđun con mà chúng sinh ra là trực tiếp.
2. Tìm các vectơ nguyên thủy độc lập tuyến tính trong $\mathfrak{sl}_3$ cho hai bộ ba, và cộng các số chiều.
:::

::: exercise exr:sltw-dual {level=2}
Cho $\varphi_0, \dots, \varphi_m$ là cơ sở đối ngẫu của cơ sở chuẩn của $V(m)$. Tính $e$, $h$ và $f$ trên các $\varphi_i$ trong $V(m)^*$. Sau đó tìm một đẳng cấu $V(m) \to V(m)^*$.
:::

::: exercise exr:sltw-triple-product {level=2 compute=true}
Dùng @alg:sltw-decompose để tách $V(4) \otimes V(3) \otimes V(2)$ thành các môđun bất khả quy. Kiểm tra số chiều, và kiểm tra phép đếm bằng @cor:sltw-count.
:::

::: exercise exr:sltw-lean {level=2 lean=true}
Trong Mathlib, `IsSl2Triple h e f` là một bộ ba sl2, và `t.HasPrimitiveVectorWith v μ` nói rằng $v$ là một vectơ nguyên thủy có trọng $\mu$. Chứng minh rằng $\mu$ là một số tự nhiên.

```lean
import Mathlib.Algebra.Lie.Sl2

example (K L V : Type*) [Field K] [CharZero K] [LieRing L] [LieAlgebra K L]
    [AddCommGroup V] [Module K V] [LieRingModule L V] [LieModule K L V]
    [FiniteDimensional K V] {h e f : L} (t : IsSl2Triple h e f) (v : V) (μ : K)
    (P : t.HasPrimitiveVectorWith v μ) : ∃ n : ℕ, μ = n := by
  sorry
```
:::

::: exercise exr:sltw-clebsch-gordan-vectors {level=3}
Chứng minh lại @thm:sltw-clebsch-gordan, bằng các vectơ nguyên thủy và không dùng Mục 2.7. Cho $m \ge n \ge 0$, và cho $v_i$ và $w_j$ là các cơ sở chuẩn.

1. Với $0 \le s \le n$, tìm mọi $u_s = \sum_{i=0}^{s} c_i\, v_i \otimes w_{s-i}$ với $eu_s = 0$.
2. Chỉ ra rằng $u_0, \dots, u_n$ sinh ra các môđun con có tổng là trực tiếp và bằng toàn bộ $V(m) \otimes V(n)$.
3. Viết rõ $u_1$ cho $V(3) \otimes V(2)$.
:::

::: exercise exr:sltw-second-proof {level=3}
Chứng minh @prop:sltw-complete-reducibility bằng phương pháp mà Chương 5 dùng. Cho $W$ là một môđun con của $V$.

1. Cho $W$ bất khả quy với $\dim V = \dim W + 1$. Chỉ ra rằng $W$ có một phần bù. Gợi ý: nếu $W \not\cong V(0)$, hãy dùng $c$.
2. Chỉ ra điều tương tự cho mọi môđun con $W$ với $\dim V = \dim W + 1$, bằng quy nạp theo $\dim W$.
3. Với $W \ne 0$ bất kỳ, cho $\mathfrak{sl}_2$ tác động lên các ánh xạ tuyến tính $V \to W$ bởi $(z\varphi)(v) = z\varphi(v) - \varphi(zv)$. Áp dụng phần 2 cho các ánh xạ là một vô hướng trên $W$, và tìm một phần bù của $W$.
:::

::: exercise exr:sltw-char-three {level=3}
Cho $K$ là một trường có đặc số $3$, và cho $V$ là môđun các đa thức bậc ba theo $x$ và $y$ trên $\mathfrak{sl}_2(K)$.

1. Chỉ ra rằng $T = \langle x^3, y^3 \rangle$ không có phần bù nào là môđun con. Vậy $V$ không nửa đơn.
2. Tìm mọi môđun con của $V$.
:::

::: exercise exr:sltw-verma {level=3}
Cho $M_\lambda$ là môđun của @prop:sltw-infinite với $\lambda \in \mathbb{C}$.

1. Chỉ ra rằng $c$ là vô hướng $\lambda(\lambda + 2)/2$ trên $M_\lambda$.
2. Cho $m \ge 0$ là một số nguyên. Chỉ ra rằng $N = \langle v_{m+1}, v_{m+2}, \dots \rangle$ là môđun con duy nhất của $M_m$ khác $0$ và $M_m$, và rằng $N \cong M_{-m-2}$.
3. Chỉ ra rằng $M_\lambda$ và $M_\mu$ không đẳng cấu với $\lambda \ne \mu$. Những môđun nào trong chúng có cùng vô hướng $c$?
:::

::: exercise exr:sltw-partitions-in-a-box {level=4 source=stanley1980}
Cho $f$ tác động lên các tích $v_\pi$ trong $S^aV(b)$, trong đó $\pi$ chạy qua các phân hoạch có không quá $a$ phần, mỗi phần không quá $b$. Gọi $P_s$ là tập các phân hoạch trong số đó có kích thước $s$, và $p(s)$ là số phần tử của nó.

1. Chỉ ra rằng $fv_\pi$ là một tổng của các $v_{\pi'}$ với các hệ số nguyên dương, lấy trên các $\pi'$ có biểu đồ là biểu đồ của $\pi$ thêm một ô. Tìm các hệ số.
2. Cho $2s < ab$. Chỉ ra rằng $f$ là đơn ánh trên không gian sinh bởi các $v_\pi$ với $\pi \in P_s$. Vậy $p(s) \le p(s + 1)$.
3. Suy ra rằng với $2s < ab$ có một đơn ánh $P_s \to P_{s+1}$ thêm một ô vào mỗi phân hoạch.
4. Chỉ ra rằng một phản xích các phân hoạch trong hộp có không quá $p(\lfloor ab/2 \rfloor)$ phần tử.
:::

::: exercise exr:sltw-spin {level=4 source=hall2015}
Cho $\mathfrak{su}_2$ là đại số Lie thực gồm các ma trận phức $2 \times 2$ $z$ với $z^* = -z$ và vết $0$, với cơ sở $u_1, u_2, u_3$ của @exr:lalg-su2. Vật lý dùng $J_k = iu_k$.

1. Chỉ ra rằng một không gian vectơ phức với một tác động của $\mathfrak{su}_2$ bởi các ánh xạ tuyến tính phức cũng chính là một môđun trên $\mathfrak{sl}_2(\mathbb{C})$. Suy ra rằng $\mathfrak{su}_2$ có một môđun phức bất khả quy với mỗi số chiều $2j + 1$, trong đó $j = 0, \tfrac12, 1, \tfrac32, \dots$. Số $j$ là spin.
2. Chỉ ra rằng $J_3 = \tfrac12 h$ và $J_1^2 + J_2^2 + J_3^2 = \tfrac12 c$. Tìm các trị riêng của chúng với spin $j$.
3. Hai hạt có spin $\tfrac12$ có không gian trạng thái $V(1) \otimes V(1)$. Những spin toàn phần nào xuất hiện?
4. Chỉ ra rằng $e^{2\pi u_3}$ tác động lên $V(m)$ như $(-1)^m$. Một vòng quay trọn làm gì với một hạt có spin $\tfrac12$?
:::
