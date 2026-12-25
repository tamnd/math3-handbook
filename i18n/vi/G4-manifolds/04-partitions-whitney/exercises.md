---
title: Bài tập
source: content/G4-manifolds/04-partitions-whitney/exercises.md
source_hash: "a6fd9144"
translator: agent
reviewed_by: ""
---

::: exercise exr:pou-flat-bump {level=1}
Cho $g$ là hàm của @eq:pou-flat. Chứng minh rằng $f(t) = g(t) \, g(1 - t)$ trơn trên $\mathbb{R}$ và dương đúng trên $(0, 1)$. Viết $f(t)$ dưới dạng một hàm mũ duy nhất khi $0 < t < 1$, và tìm giá trị lớn nhất của $f$.
:::

::: exercise exr:pou-line-partition {level=1}
Phủ $\mathbb{R}$ bằng các khoảng $U_k = (k - 1, k + 1)$, $k \in \mathbb{Z}$. Đặt $S(x) = h(2x + 1/2)$, với hàm bậc thang $h$ của @eq:pou-step. Chứng minh rằng $\psi_k(x) = S(x - k + 1/2) - S(x - k - 1/2)$ là một phân hoạch đơn vị trơn phụ thuộc phủ này. $\psi_k$ bằng $1$ ở đâu?
:::

::: exercise exr:pou-cube-map {level=1}
Cho $F(z) = z^3$ trên đường tròn đơn vị $S^1 \subseteq \mathbb{C}$. Tìm mọi nghịch ảnh của một giá trị $w$, và chứng minh rằng mọi giá trị đều chính quy. $\deg_2 F$ và số đếm có dấu của @sec:pou-degree-mod-2 bằng bao nhiêu? Trả lời cùng các câu hỏi đó cho $G(z) = \bar{z}^3$.
:::

::: exercise exr:pou-height-squared {level=1}
Tìm các điểm tới hạn và các giá trị tới hạn của $f(x, y, z) = z^2$ trên $S^2$. Mô tả các tập mức $f^{-1}(c)$ với $c < 0$, $c = 0$, $0 < c < 1$, $c = 1$ và $c > 1$. Tập nào trong số đó là đa tạp con trơn?
:::

::: exercise exr:pou-graph-null {level=1}
Chứng minh rằng đồ thị của một hàm liên tục $f \colon [0, 1] \to \mathbb{R}$ có độ đo không trong $\mathbb{R}^2$. Suy ra rằng đồ thị của một hàm liên tục $\mathbb{R} \to \mathbb{R}$ có độ đo không.
:::

::: exercise exr:pou-proper-maps {level=2}
Những ánh xạ nào sau đây là ánh xạ riêng: $x \mapsto x^2$ từ $\mathbb{R}$ vào $\mathbb{R}$; $x \mapsto e^x$ từ $\mathbb{R}$ vào $\mathbb{R}$; phép bao hàm $S^1$ vào $\mathbb{R}^2$; phép chiếu $(x, y) \mapsto x$ từ $\mathbb{R}^2$ vào $\mathbb{R}$? Trong các ánh xạ vào $\mathbb{R}$, ánh xạ nào là hàm vét cạn?
:::

::: exercise exr:pou-homotopy-relation {level=2}
Chứng minh rằng quan hệ “đồng luân trơn với nhau” là một quan hệ tương đương trên các ánh xạ trơn $M \to N$. Với tính bắc cầu, hãy nối một đồng luân trơn từ $F$ đến $G$ với một đồng luân trơn từ $G$ đến $K$, sau khi làm cho cả hai đứng yên gần hai đầu như trong @sec:pou-transversality.
:::

::: exercise exr:pou-veronese {level=2}
Cho $V \colon S^2 \to \mathbb{R}^6$ xác định bởi $V(x, y, z) = (x^2, y^2, z^2, xy, xz, yz)$.

1. Chứng minh rằng $V(\mathbf{p}) = V(\mathbf{q})$ khi và chỉ khi $\mathbf{q} = \pm \mathbf{p}$.
2. Chứng minh rằng $dV_{\mathbf{p}}$ là đơn ánh. Gợi ý: $V(\mathbf{p})$ chứa các phần tử của ma trận $\mathbf{p} \mathbf{p}^{\mathsf T}$, và $\mathbf{v} \mathbf{p}^{\mathsf T} + \mathbf{p} \mathbf{v}^{\mathsf T}$ biến $\mathbf{p}$ thành $\mathbf{v}$ khi $\mathbf{v} \perp \mathbf{p}$.
3. Suy ra rằng $V$ cho một phép nhúng trơn của $\mathbb{R}P^2$ vào $\mathbb{R}^6$, có ảnh nằm trong một siêu phẳng.
:::

::: exercise exr:pou-degree-powers {level=2}
Với $k \in \mathbb{Z}$, cho $F_k(z) = z^k$ trên $S^1$. Tính $\deg_2 F_k$ với mỗi $k$. Chứng minh rằng $F_2$ không đồng luân trơn với ánh xạ đồng nhất, và $F_3$ không đồng luân trơn với một ánh xạ hằng. Vì sao $\deg_2$ không cho thấy được rằng $F_3$ và ánh xạ đồng nhất không đồng luân?
:::

::: exercise exr:pou-torus-curves {level=2}
Trên mặt xuyến $T^2 = S^1 \times S^1$, cho $Z = S^1 \times \{ 1 \}$, và với $k \in \mathbb{Z}$ cho $\gamma_k(t) = (e^{it}, e^{ikt})$, một ánh xạ $S^1 \to T^2$ theo góc $t$. Với những $k$ nào thì $\gamma_k \pitchfork Z$? Trong trường hợp đó, tìm số điểm của $\gamma_k^{-1}(Z)$.
:::

::: exercise exr:pou-compute {level=2 compute=true}
Gói `examples/G4/whitney` chứa nút ba lá $\gamma(t) = (\sin t + 2 \sin 2t, \ \cos t - 2 \cos 2t, \ -\sin 3t)$, vectơ tiếp xúc đơn vị của nó, hàm `NearTangentFraction` và hàm `Crossings`.

1. Chạy `NearTangentFraction` với các dung sai $0.1$, $0.05$ và $0.025$. Các hướng tạo với một đường thẳng tiếp xúc một góc không quá $\varepsilon$ lập thành một dải có độ rộng khoảng $2\varepsilon$ quanh hai đường cong $\pm \gamma'/\lVert \gamma' \rVert$ của @fig:pou-whitney-projection. Dùng điều này để ước lượng độ dài $L$ của mỗi đường cong.
2. Đếm số điểm bắt chéo của các hình chiếu theo $200$ hướng ngẫu nhiên. Số đếm nhỏ nhất mà bạn thấy là bao nhiêu? Vì sao không hướng nào có thể cho $0$?
3. Dùng `Count` trên ánh xạ `Folded` của @fig:pou-degree để tìm các giá trị có $1$ và có $3$ nghịch ảnh.
:::

::: exercise exr:pou-lean {level=2 lean=true}
Trong Mathlib, bổ đề Urysohn trơn của @prop:pou-cutoff là `exists_contMDiffMap_zero_one_of_isClosed`. Dùng nó để chứng minh rằng với hai tập đóng rời nhau $s$ và $t$ của $\mathbb{R}$, có một hàm trơn bằng $0$ trên $s$, bằng $1$ trên $t$, và nhận giá trị trong $[0, 1]$.

```lean
open Manifold Set ContDiff in
example {s t : Set ℝ} (hs : IsClosed s) (ht : IsClosed t) (hd : Disjoint s t) :
    ∃ f : C^∞⟮𝓘(ℝ, ℝ), ℝ; 𝓘(ℝ, ℝ), ℝ⟯, EqOn f 0 s ∧ EqOn f 1 t ∧ ∀ x, f x ∈ Icc 0 1 := by
  sorry
```
:::

::: lean exr:pou-lean
:::

::: exercise exr:pou-sard-line {level=3}
Chứng minh trực tiếp định lý Sard cho một hàm $f \colon \mathbb{R} \to \mathbb{R}$ thuộc lớp $C^1$. Cho $C$ là tập các điểm tới hạn trong $[0, 1]$. Cho trước $\varepsilon > 0$, hãy dùng tính liên tục đều của $f'$ trên $[0, 1]$ để phủ $f(C)$ bằng các khoảng có tổng độ dài không quá $\varepsilon$.
:::

::: exercise exr:pou-algebra {level=3}
Cho $p$ là một đa thức phức bậc $d \ge 1$. Qua các bản đồ chiếu nổi của $S^2$, $p$ cho một ánh xạ trơn $F \colon S^2 \to S^2$ với $F(\infty) = \infty$.

1. Chứng minh rằng $F$ chỉ có hữu hạn điểm tới hạn.
2. Chứng minh rằng tập các giá trị chính quy của $F$ liên thông, và số điểm của $F^{-1}(y)$ là hằng địa phương trên tập đó.
3. Suy ra rằng $F$ là toàn ánh, nên $p$ có một nghiệm.
:::

::: exercise exr:pou-perron {level=3}
Cho $K \subseteq \mathbb{R}^k$ là một tập compact và lồi, có một điểm trong.

1. Chứng minh rằng $K$ đồng phôi với $\bar{B}^k$, qua một ánh xạ xuyên tâm quanh một điểm trong. Suy ra rằng mỗi ánh xạ liên tục $K \to K$ có một điểm bất động.
2. Cho $A$ là một ma trận $n \times n$ có các phần tử dương, và $\Delta = \{ \mathbf{x} \in \mathbb{R}^n : x_i \ge 0, \ \sum_i x_i = 1 \}$. Áp dụng phần 1 cho $\mathbf{x} \mapsto A\mathbf{x} / \sum_i (A\mathbf{x})_i$ trên $\Delta$, và suy ra rằng $A$ có một vectơ riêng với các thành phần dương ứng với một trị riêng dương.
:::

::: exercise exr:pou-intersection-mod-2 {level=3}
Cho $M$ compact, $Z \subseteq N$ là một đa tạp con nhúng đóng, và $\dim M + \dim Z = \dim N$. Với một ánh xạ trơn $F \colon M \to N$ thỏa $F \pitchfork Z$, gọi $I_2(F, Z)$ là số điểm của $F^{-1}(Z)$ modulo $2$.

1. Chứng minh rằng $F^{-1}(Z)$ hữu hạn.
2. Làm theo chứng minh của @thm:pou-mod2-degree để chứng minh rằng $I_2(F, Z) = I_2(G, Z)$ khi $F$ và $G$ đồng luân trơn với nhau và cả hai đều hoành với $Z$.
3. Dùng các đường cong của @exr:pou-torus-curves để chứng minh rằng $\gamma_1$ không đồng luân trơn với một ánh xạ hằng $S^1 \to T^2$.
:::

::: exercise exr:pou-sard-paper {level=4 source=sard1942}
Đọc bài báo năm 1942 của Sard [@sard1942]. Ông xét lớp ánh xạ nào, và ông giả thiết độ trơn nào cho một ánh xạ $\mathbb{R}^m \to \mathbb{R}^n$? Phát biểu định lý chính của ông bằng lời của bạn. Ông nói gì về các ánh xạ lớp $C^r$ với $r$ quá nhỏ, và ông dẫn ví dụ nào cho điều này?
:::

::: exercise exr:pou-brouwer-paper {level=4 source=brouwer1911}
Đọc bài báo năm 1911 của Brouwer về ánh xạ giữa các đa tạp [@brouwer1911]. Ông định nghĩa bậc của một ánh xạ như thế nào, và cho những ánh xạ nào? Ông chứng minh dạng nào của định lý điểm bất động, và ông dùng bậc vào việc đó như thế nào? So sánh cách ông xấp xỉ một ánh xạ liên tục với cách xấp xỉ trong chứng minh của @thm:pou-brouwer.
:::
