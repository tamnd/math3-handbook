---
title: Bài tập
source: content/A6-modules/03-projective-modules/exercises.md
source_hash: "9832885e"
translator: agent
reviewed_by: ""
---

::: exercise exr:proj-z2-z4 {level=1}
Cho $R = \mathbb{Z}/4$, và cho $p: R \to \mathbb{Z}/2$ là phép rút gọn $n \mapsto n \bmod 2$, một đồng cấu $R$-môđun toàn ánh lên $\mathbb{Z}/2$.

1. Chứng minh rằng $\ker p = 2R = \{0, 2\}$, và $2R \cong \mathbb{Z}/2$ như các $R$-môđun.
2. Chứng minh rằng $p$ không có lát cắt: không có đồng cấu $s: \mathbb{Z}/2 \to R$ nào với $ps = \mathrm{id}$. (Gợi ý: $s(1)$ phải thỏa $2s(1) = 0$.)
3. Suy ra rằng $\mathbb{Z}/2$ không xạ ảnh trên $\mathbb{Z}/4$, mặc dù nó là một môđun con của môđun tự do $R$.
:::

::: exercise exr:proj-z2-z6 {level=1}
1. Trên $R = \mathbb{Z}/6$, hãy tìm một lát cắt của phép rút gọn $R \to \mathbb{Z}/2$, và chứng minh rằng $\mathbb{Z}/2$ là một $R$-môđun xạ ảnh.
2. Trên $R = \mathbb{Z}/12$, chứng minh rằng $9$ là một phần tử lũy đẳng và $9R \cong \mathbb{Z}/4$. Môđun $\mathbb{Z}/4$ có xạ ảnh trên $\mathbb{Z}/12$ không?
3. Môđun $\mathbb{Z}/2$ có xạ ảnh trên $\mathbb{Z}/12$ không?
:::

::: exercise exr:proj-zn-not-projective {level=1}
Cho $n \geq 2$. Hãy chứng minh theo ba cách rằng $\mathbb{Z}/n$ không phải là một $\mathbb{Z}$-môđun xạ ảnh.

1. Bằng dạng 2 của @thm:proj-equivalent, với dãy $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$.
2. Bằng @thm:proj-pid-free.
3. Bằng định nghĩa: chứng minh rằng ánh xạ đồng nhất của $\mathbb{Z}/n$ không nâng được qua $\mathbb{Z} \to \mathbb{Z}/n$, vì mọi đồng cấu $\mathbb{Z}/n \to \mathbb{Z}$ đều bằng $0$.
:::

::: exercise exr:proj-trace-rank {level=1}
Cho $e = \begin{pmatrix} 1 & 0 & 2 \\ 0 & 1 & 3 \\ 0 & 0 & 0 \end{pmatrix}$, tác động trên không gian cột $\mathbb{Q}^3$.

1. Kiểm tra rằng $e^2 = e$, và tìm vết và hạng của $e$.
2. Tìm ảnh và hạt nhân của $e$.
3. Tìm một ma trận khả nghịch $g$ với $g^{-1}eg = \operatorname{diag}(1, 1, 0)$.
4. Rút gọn các phần tử của $e$ modulo $2$. Kết quả có lũy đẳng trên $\mathbb{F}_2$ không, và ở đó vết và hạng của nó bằng bao nhiêu?
:::

::: exercise exr:proj-sum-projective {level=1}
1. Trên $R = \mathbb{Z}/6$, chứng minh rằng $3R \oplus 4R$ là tự do, mặc dù không hạng tử nào là tự do.
2. Trên $\mathbb{Z}$, chứng minh rằng $\mathbb{Z} \oplus \mathbb{Z}/2$ không xạ ảnh.
3. Trên $S = M_2(k)$, chứng minh rằng $V \oplus V$ là tự do hạng $1$, trong đó $V = k^2$ là môđun các cột.
:::

::: exercise exr:proj-rank-one-q {level=2}
Cho $e = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \in M_2(\mathbb{Q})$.

1. Chứng minh rằng $e$ là lũy đẳng hạng $1$ khi và chỉ khi $d = 1 - a$ và $a(1 - a) = bc$. (Gợi ý: dùng @prop:proj-trace-rank và đẳng thức $e^2 - (\operatorname{tr} e)e + (\det e)I = 0$.)
2. Liệt kê các phần tử lũy đẳng hạng $1$ có $a = 0$.
3. Chứng minh rằng hai phần tử lũy đẳng hạng $1$ bất kỳ trong $M_2(\mathbb{Q})$ đều liên hợp với nhau, và tìm $g$ với $g^{-1}\begin{pmatrix} 0 & 1 \\ 0 & 1 \end{pmatrix}g = \operatorname{diag}(1, 0)$.
:::

::: exercise exr:proj-q-not-projective {level=2}
Chứng minh rằng $\mathbb{Q}$ không phải là một $\mathbb{Z}$-môđun xạ ảnh. (Gợi ý: nếu $\mathbb{Q}$ là một hạng tử trực tiếp của một môđun tự do $F$ với cơ sở $(b_j)$, hãy viết ảnh của $x = 1$ trong $F$ dưới dạng $\sum c_j b_j$. Dùng sự kiện $x = 2^t y_t$ với một phần tử $y_t \in \mathbb{Q}$ nào đó, với mọi $t \geq 1$.)
:::

::: exercise exr:proj-triangular {level=2}
Cho $R = T_2(k)$ là vành các ma trận tam giác trên cỡ $2 \times 2$ trên một trường $k$.

1. Chứng minh rằng $R = Re_{11} \oplus Re_{22}$, và tìm số chiều trên $k$ của hai hạng tử.
2. Chứng minh rằng không hạng tử nào là tự do, và hai hạng tử không đẳng cấu với nhau.
3. Cho $S_2 = k$, trong đó $\begin{pmatrix} a & b \\ 0 & d \end{pmatrix}$ tác động bằng phép nhân với $d$. Chứng minh rằng $S_2$ là một thương của $Re_{22}$ và nó không xạ ảnh. (Gợi ý: một lát cắt sẽ gửi $1$ tới một phần tử $v$ của $Re_{22}$ sao cho $kv$ là một môđun con.)
:::

::: exercise exr:proj-length-two {level=2}
Cho $R$ là một vành giao hoán và cho $(a_1, a_2)$ là một hàng unimodular, với $a_1b_1 + a_2b_2 = 1$.

1. Chứng minh rằng hạt nhân của $(a_1\ a_2): R^2 \to R$ là tự do với cơ sở $(-a_2, a_1)$. (Gợi ý: với $(u, v)$ thuộc hạt nhân, đặt $t = b_1v - b_2u$.)
2. Chứng minh rằng $\begin{pmatrix} a_1 & a_2 \\ -b_2 & b_1 \end{pmatrix}$ khả nghịch, nên hàng đã cho là hàng đầu tiên của một ma trận khả nghịch.
3. Áp dụng 1 và 2 cho hàng $(1 + x, x)$ trên $\mathbb{Q}[x]$.
:::

::: exercise exr:proj-resolve-z4 {level=2}
Cho $R = \mathbb{Z}/4$.

1. Chứng minh rằng $\cdots \xrightarrow{2} R \xrightarrow{2} R \xrightarrow{2} R \to \mathbb{Z}/2 \to 0$, trong đó mọi ánh xạ sau phép rút gọn đều là phép nhân với $2$, là một giải thức tự do của $\mathbb{Z}/2$.
2. Chứng minh rằng $\mathbb{Z}/2$ không có giải thức tự do nào có độ dài hữu hạn gồm các $R$-môđun tự do hữu hạn sinh. (Gợi ý: @lem:exsq-alternating-product.)
:::

::: exercise exr:proj-compute-ideal {level=2 compute=true}
Cho $R = \mathbb{Z}[\sqrt{-5}]$ và $Q = (3, 1 + \sqrt{-5})$.

1. Chứng minh rằng $Q = \{a + b\sqrt{-5} : a \equiv b \pmod 3\}$.
2. Cho $\psi(r, s) = 3r + (1 + \sqrt{-5})s$ và $\varphi(x) = \bigl(x, \tfrac{-1 + \sqrt{-5}}{3}x\bigr)$. Chứng minh rằng $\varphi$ ánh xạ $Q$ vào $R^2$ và $\psi\varphi = \mathrm{id}_Q$.
3. Tìm ma trận $e$ của $\varphi\psi$, và kiểm tra bằng `examples/A6/projective`, hoặc bằng một chương trình của riêng bạn, rằng $e^2 = e$, rằng $\operatorname{tr} e = 1$ và rằng $e$ có hạng $1$.
4. So sánh $e$ với phần tử lũy đẳng của @eq:proj-ideal-idempotent.
:::

::: exercise exr:proj-lean-projective {level=2 lean=true}
Trong Mathlib, `Module.Projective R P` nói rằng $P$ là một $R$-môđun xạ ảnh, và instance `Module.Projective.of_free` làm cho mọi môđun tự do đều xạ ảnh. Chứng minh rằng $\mathbb{Z}^2$ là một $\mathbb{Z}$-môđun xạ ảnh.

```lean
example : Module.Projective ℤ (ℤ × ℤ) := by
  sorry
```
:::

::: exercise exr:proj-dual-basis {level=3}
Chứng minh rằng một $R$-môđun trái $P$ là xạ ảnh khi và chỉ khi có các phần tử $x_j \in P$ và các đồng cấu $f_j: P \to R$, với $j$ chạy trong một tập $J$, có tính chất sau. Với mỗi $x \in P$ chỉ có hữu hạn $f_j(x)$ khác không và $x = \sum_j f_j(x)x_j$. Hãy tìm các $x_1$, $x_2$, $f_1$, $f_2$ như vậy cho iđêan $I$ của @sec:proj-ideal.
:::

::: exercise exr:proj-ideal-three {level=3}
Cho $R = \mathbb{Z}[\sqrt{-5}]$, $I = (2, 1 + \sqrt{-5})$ và $Q = (3, 1 + \sqrt{-5})$.

1. Chứng minh rằng $Q$ không phải là iđêan chính.
2. Chứng minh rằng $x \mapsto \frac{1 + \sqrt{-5}}{2}x$ ánh xạ $I$ lên $Q$, và suy ra $I \cong Q$ như các $R$-môđun.
3. Suy ra rằng $Q$ xạ ảnh và không tự do.
:::

::: exercise exr:proj-not-projective-m {level=3}
Cho $R = k[x, y]$ với $k$ là một trường, và cho $\mathfrak{m} = (x, y)$. Với một $R$-môđun $M$, thương $M/\mathfrak{m}M$ là một không gian vectơ trên $k = R/\mathfrak{m}$.

1. Chứng minh rằng $\dim_k R^n/\mathfrak{m}R^n = n$ và $\dim_k \mathfrak{m}/\mathfrak{m}^2 = 2$.
2. Chứng minh rằng $(M \oplus N)/\mathfrak{m}(M \oplus N) \cong M/\mathfrak{m}M \oplus N/\mathfrak{m}N$.
3. Dùng @thm:proj-koszul để chứng minh rằng nếu $\mathfrak{m}$ xạ ảnh thì $R^2 \cong \mathfrak{m} \oplus R$. Suy ra $\mathfrak{m}$ không xạ ảnh, mặc dù nó là một môđun con của $R$.
:::

::: exercise exr:proj-conjugate {level=3}
Cho $e, f \in M_n(R)$ là các phần tử lũy đẳng với $R^n e \cong R^n f$ và $R^n(1 - e) \cong R^n(1 - f)$.

1. Dán hai đẳng cấu này thành một đồng cấu song ánh $\theta: R^n \to R^n$, và chứng minh rằng $\theta(u) = ug$ với một $g \in M_n(R)$ khả nghịch.
2. Chứng minh rằng $eg = gf$, nên $f = g^{-1}eg$.
3. Suy ra câu cuối cùng của @prop:proj-trace-rank.
:::

::: exercise exr:proj-kaplansky {level=4 source=kaplansky1958}
Một vành giao hoán $R$ là vành địa phương khi các phần tử không khả nghịch của nó lập thành một iđêan $\mathfrak{m}$. Cho $R$ là vành địa phương và $k = R/\mathfrak{m}$.

1. Chứng minh bổ đề Nakayama cho $R$: nếu $M$ là một $R$-môđun hữu hạn sinh với $M = \mathfrak{m}M$, thì $M = 0$. (Gợi ý: lấy một danh sách phần tử sinh ngắn nhất $m_1, \dots, m_n$, và viết $m_1 = r_1m_1 + \cdots + r_nm_n$ với $r_i \in \mathfrak{m}$; khi đó $1 - r_1$ là một phần tử khả nghịch.)
2. Cho $P$ hữu hạn sinh và xạ ảnh, và cho $x_1, \dots, x_n \in P$ có ảnh là một cơ sở của $P/\mathfrak{m}P$ trên $k$. Chứng minh rằng $x_1, \dots, x_n$ sinh ra $P$.
3. Cho $p: R^n \to P$ gửi $e_i$ tới $x_i$. Chứng minh rằng $R^n \cong P \oplus \ker p$, và dùng 1 cùng với số chiều trên $k$ để chứng minh rằng $\ker p = 0$. Vậy $P$ là tự do.
4. Chứng minh rằng $\mathbb{Z}/4$ và $k[x]/(x^2)$ là vành địa phương, và từ đó suy ra một lần nữa phần 3 của @exr:proj-z2-z4.
:::

::: exercise exr:proj-unimodular-completion {level=4 source=suslin1976}
Cho $R$ là một vành giao hoán và $a = (a_1, \dots, a_n)$ là một hàng unimodular.

1. Giả sử $a$ là hàng đầu tiên của một ma trận khả nghịch $g \in M_n(R)$. Chứng minh rằng hạt nhân của $a: R^n \to R$ là tự do với cơ sở $g^{-1}e_2, \dots, g^{-1}e_n$.
2. Suy ra rằng hàng $(x, y, z)$ trên vành của @prop:proj-sphere không phải là hàng đầu tiên của một ma trận khả nghịch cỡ $3 \times 3$.
3. Giả sử $a_1b_1 + a_2b_2 = 1$. Chứng minh rằng $\begin{pmatrix} a_1 & a_2 & a_3 \\ -b_2 & b_1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$ có định thức $1$.
4. Dùng @thm:proj-quillen-suslin để chứng minh rằng mọi hàng unimodular trên $k[x_1, \dots, x_m]$ đều là hàng đầu tiên của một ma trận khả nghịch.
:::
