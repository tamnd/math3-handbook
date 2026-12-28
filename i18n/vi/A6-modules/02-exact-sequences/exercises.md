---
title: Bài tập
source: content/A6-modules/02-exact-sequences/exercises.md
source_hash: "87e05063"
translator: agent
reviewed_by: ""
---

::: exercise exr:exsq-z3-exact {level=1}
Chứng minh rằng dãy $0 \to \mathbb{Z} \xrightarrow{f} \mathbb{Z} \xrightarrow{g} \mathbb{Z}/3 \to 0$, với $f(n) = 3n$ và $g(n) = n \bmod 3$, khớp tại cả ba vị trí của nó. Dãy này có chẻ ra không?
:::

::: exercise exr:exsq-ker-coker {level=1}
Cho $A = \begin{pmatrix} 2 & 4 \\ 6 & 8 \end{pmatrix}$ tác động trên $\mathbb{Z}^2$.

1. Tìm $\ker A$.
2. Tìm dạng chuẩn Smith của $A$ và đối hạt nhân $\mathbb{Z}^2 / A\mathbb{Z}^2$.
3. So sánh cấp của đối hạt nhân với $\det A$.
:::

::: exercise exr:exsq-alternating {level=1}
Cho $0 \to V_1 \to V_2 \to \cdots \to V_n \to 0$ là một dãy khớp các không gian vectơ hữu hạn chiều. Hãy cắt nó thành các dãy khớp ngắn như trong @sec:exsq-diagrams, và chứng minh rằng $\sum_i (-1)^i \dim V_i = 0$.
:::

::: exercise exr:exsq-commute {level=1}
Cho cả hai hàng của một biểu đồ đều là $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$, và cho các ánh xạ dọc là $a(x) = \alpha x$ và $b(x) = \beta x$ trên $\mathbb{Z}$, cùng một ánh xạ $c: \mathbb{Z}/2 \to \mathbb{Z}/2$ nào đó. Với những $\alpha$, $\beta$ và $c$ nào thì biểu đồ giao hoán?
:::

::: exercise exr:exsq-homology-small {level=1}
Tìm đồng điều của phức $0 \to \mathbb{Z}^2 \xrightarrow{d_1} \mathbb{Z}^2 \to 0$ với $d_1 = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$, trong đó $C_1 = C_0 = \mathbb{Z}^2$.
:::

::: exercise exr:exsq-not-split {level=2}
Cho $k$ là một trường, và cho $x$ tác động trên $k$ bằng $0$. Chứng minh rằng $0 \to k \xrightarrow{f} k[x]/(x^2) \xrightarrow{g} k \to 0$, với $f(a) = ax$ và $g(p) = p(0)$, là một dãy khớp ngắn các $k[x]$-môđun không chẻ ra. Xem như một dãy các $k$-môđun thì nó có chẻ ra không?
:::

::: exercise exr:exsq-extension-pq {level=2}
Cho $p \neq q$ là các số nguyên tố. Chứng minh rằng mọi mở rộng của $\mathbb{Z}/q$ bởi $\mathbb{Z}/p$ đều chẻ ra. (Gợi ý: chọn $e$ nằm trên $1$, viết $qe = f(c)$, rồi hiệu chỉnh $e$ bằng $f(a)$ với $qa = -c$ trong $\mathbb{Z}/p$.) So sánh với @prop:exsq-zp-extensions.
:::

::: exercise exr:exsq-snake-three {level=2}
Áp dụng bổ đề con rắn cho phép nhân với $3$ trên $0 \to \mathbb{Z} \xrightarrow{6} \mathbb{Z} \to \mathbb{Z}/6 \to 0$. Tìm sáu số hạng, hạt nhân của $c$ trên $\mathbb{Z}/6$, và tính $\delta(2)$ theo bốn bước của @sec:exsq-snake.
:::

::: exercise exr:exsq-index-matrix {level=2}
Tìm hạt nhân, đối hạt nhân và chỉ số của $A = \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$ trên $\mathbb{Z}^2$.
:::

::: exercise exr:exsq-four-lemma {level=2}
Xét biểu đồ của @thm:exsq-five.

1. Chứng minh rằng phần 1 vẫn đúng khi bỏ đi $A_5$, $B_5$ và $\varepsilon$: nếu các hàng gồm bốn môđun là khớp, $\alpha$ là toàn ánh, còn $\beta$ và $\delta$ là đơn ánh, thì $\gamma$ là đơn ánh.
2. Phát biểu kết quả tương ứng cho phần 2, khi bỏ đi cột đầu tiên.
3. Lấy hàng trên là $0 \to \mathbb{Z} \xrightarrow{1} \mathbb{Z} \to 0$ và hàng dưới là $\mathbb{Z} \xrightarrow{1} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{1} \mathbb{Z}$, với $\beta = 1$. Chứng minh rằng tính giao hoán của biểu đồ buộc $\gamma = 0$. Điều kiện nào của phần 1 không thỏa?
:::

::: exercise exr:exsq-compute-homology {level=2 compute=true}
Có thể dựng mặt xuyến từ một đỉnh, ba cạnh và hai tam giác, và dựng mặt phẳng xạ ảnh từ hai đỉnh, ba cạnh và hai mặt. Các ma trận biên của chúng là
$$ \begin{aligned} \text{mặt xuyến: } d_1 &= \begin{pmatrix} 0 & 0 & 0 \end{pmatrix}, \; d_2 = \begin{pmatrix} 1 & 1 \\ 1 & 1 \\ -1 & -1 \end{pmatrix}; \\ \text{mặt phẳng: } d_1 &= \begin{pmatrix} -1 & 1 & 0 \\ 1 & -1 & 0 \end{pmatrix}, \; d_2 = \begin{pmatrix} 1 & 1 \\ 1 & 1 \\ -1 & 1 \end{pmatrix}. \end{aligned} $$
Kiểm tra rằng $d_1 d_2 = 0$, và tìm $H_0$, $H_1$ và $H_2$ của mỗi phức theo @prop:exsq-homology-smith. Sau đó hãy viết một chương trình, hoặc dùng `examples/A6/exact`, để tính đồng điều của một phức bất kỳ thuộc loại này, và kiểm tra lại các đáp số của bạn.
:::

::: exercise exr:exsq-lean-exact {level=2 lean=true}
Trong Mathlib, `Function.Exact f g` nói rằng miền giá trị của `f` là tập các phần tử mà `g` gửi về $0$. Chứng minh rằng phép nhân với $3$ theo sau bởi phép rút gọn $\mathbb{Z} \to \mathbb{Z}/3$ là khớp ở giữa.

```lean
example : Function.Exact (fun n : ℤ => 3 * n) (fun n : ℤ => (n : ZMod 3)) := by
  sorry
```

(Gợi ý: `ZMod.intCast_zmod_eq_zero_iff_dvd` biến `(n : ZMod 3) = 0` thành `(3 : ℤ) ∣ n`.)
:::

::: exercise exr:exsq-five-onto {level=3}
Chứng minh phần 2 của @thm:exsq-five: nếu $\beta$ và $\delta$ là toàn ánh và $\varepsilon$ là đơn ánh, thì $\gamma$ là toàn ánh. Hãy bắt đầu từ $u \in B_3$ và $g_3(u) = \delta(v)$, và vẽ từng bước của phép săn biểu đồ trên một bản sao của @fig:exsq-five-chase.
:::

::: exercise exr:exsq-snake-ends {level=3}
Hoàn thành chứng minh của @thm:exsq-snake. Chứng minh rằng @eq:exsq-snake khớp tại $\ker b$ và tại $\operatorname{coker} b$, rằng $\ker a \to \ker b$ là đơn ánh khi $f$ là đơn ánh, và rằng $\operatorname{coker} b \to \operatorname{coker} c$ là toàn ánh khi $g'$ là toàn ánh.
:::

::: exercise exr:exsq-extensions-z4 {level=3}
Phân loại các mở rộng $0 \to \mathbb{Z}/2 \to E \to \mathbb{Z}/4 \to 0$ sai khác tương đương. (Gợi ý: chọn $e$ nằm trên $1$ và viết $4e = f(c)$, như trong chứng minh của @prop:exsq-zp-extensions.) Có bao nhiêu lớp, và những môđun $E$ nào xuất hiện?
:::

::: exercise exr:exsq-index-det {level=3}
Cho $A$ là một ma trận nguyên cỡ $n \times n$ với $\det A \neq 0$.

1. Chứng minh rằng $A$ là đơn ánh trên $\mathbb{Z}^n$ và $|\mathbb{Z}^n / A\mathbb{Z}^n| = |\det A|$. (Gợi ý: dùng dạng chuẩn Smith $PAQ = D$.)
2. Suy ra $i(A) = |\det A|$.
3. Dùng @thm:exsq-index-product để chứng minh $|\det AB| = |\det A| \, |\det B|$ với các ma trận như vậy.
:::

::: exercise exr:exsq-three-by-three {level=4 source=maclane1963}
Xét một biểu đồ giao hoán gồm chín môđun $A_j$, $B_j$, $C_j$ với $j = 1, 2, 3$, xếp thành ba hàng $A$, $B$ và $C$, trong đó mỗi cột $0 \to A_j \to B_j \to C_j \to 0$ là khớp ngắn.

1. Giả sử các hàng $B$ và $C$ là khớp ngắn. Áp dụng bổ đề con rắn cho ánh xạ từ hàng $B$ đến hàng $C$ cho bởi các cột, và chứng minh rằng hàng $0 \to A_1 \to A_2 \to A_3 \to 0$ là khớp. Kiểm tra rằng các ánh xạ của dãy con rắn chính là các ánh xạ của hàng $A$.
2. Giả sử các hàng $A$ và $B$ là khớp ngắn. Bằng một phép săn biểu đồ, chứng minh rằng hàng $C$ là khớp ngắn.
:::

::: exercise exr:exsq-mod-two {level=4 source=cartaneilenberg1956}
Cho $C$ là một phức gồm các $\mathbb{Z}$-môđun tự do, và với một nhóm abel $M$, gọi $M[2]$ là tập các phần tử $m \in M$ với $2m = 0$.

1. Chứng minh rằng $0 \to C \xrightarrow{2} C \to C / 2C \to 0$ là một dãy khớp ngắn các phức.
2. Dùng @thm:exsq-long-exact để nhận được các dãy khớp $0 \to H_k(C) / 2H_k(C) \to H_k(C/2C) \to H_{k-1}(C)[2] \to 0$.
3. Với mặt phẳng xạ ảnh của @exr:exsq-compute-homology, hãy suy ra rằng mỗi nhóm $H_0$, $H_1$ và $H_2$ của $C/2C$ có số chiều $1$ trên $\mathbb{F}_2$. Kiểm tra điều này từ hạng của $d_1$ và $d_2$ modulo $2$.
:::
