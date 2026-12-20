---
title: Bài tập
source: content/N3-real-analysis/09-baire/exercises.md
source_hash: "722f2075"
translator: agent
reviewed_by: ""
---

::: exercise exr:baire-nowhere-dense-sets {level=1}
Xác định tập nào không đâu trù mật trong không gian đã cho.

1. Tập $\{ 1/n : n \ge 1 \} \cup \{ 0 \}$ trong $\mathbb{R}$.
2. Tập $\mathbb{Q} \cap [0, 1]$ trong $\mathbb{R}$.
3. Tập các số trong $[0, 1]$ có một khai triển thập phân không có chữ số $5$, trong $\mathbb{R}$.
4. Đồ thị $\{ (x, f(x)) : x \in \mathbb{R} \}$ của một hàm liên tục $f \colon \mathbb{R} \to \mathbb{R}$, trong $\mathbb{R}^2$.
5. Đường tròn đơn vị $\{ (x, y) : x^2 + y^2 = 1 \}$, trong $\mathbb{R}^2$ và trong chính nó.
:::

::: exercise exr:baire-meagre-sets {level=1}
1. Chứng minh rằng hợp của $\mathbb{Q}$ và tập Cantor là tập gầy trong $\mathbb{R}$. Vậy một tập gầy có thể trù mật và không đếm được.
2. Chứng minh rằng $[0, 1]$ không gầy trong $\mathbb{R}$.
3. Tập $\mathbb{R} \times \{0\}$ có gầy trong $\mathbb{R}^2$ không? Tập $\mathbb{Q} \times \mathbb{R}$ có gầy trong $\mathbb{R}^2$ không?
:::

::: exercise exr:baire-g-delta-forms {level=1}
Viết mỗi tập dưới dạng một giao đếm được của các tập mở của $\mathbb{R}$, và dưới dạng một hợp đếm được của các tập đóng của $\mathbb{R}$ khi điều này làm được.

1. Khoảng đóng $[0, 1]$.
2. Khoảng mở $(0, 1)$.
3. Tập $\{ 1/n : n \ge 1 \}$.
4. Tập $\mathbb{R} \setminus \{ 1/n : n \ge 1 \}$.
:::

::: exercise exr:baire-continuity-points-examples {level=1}
Tìm tập các điểm liên tục của mỗi hàm $\mathbb{R} \to \mathbb{R}$ sau, và viết nó dưới dạng một tập $G_\delta$.

1. Hàm $f(x) = x \, \mathbf{1}_{\mathbb{Q}}(x)$, bằng $x$ tại các số hữu tỉ và bằng $0$ tại các số vô tỉ.
2. Hàm bằng $\sin(1/x)$ khi $x \ne 0$ và bằng $0$ tại $0$.
3. Hàm $\mathbf{1}_{[0, 1)}$.
:::

::: exercise exr:baire-closed-sets {level=2}
Cho $X$ là một không gian mêtric.

1. Chứng minh rằng một tập đóng của $X$ không đâu trù mật khi và chỉ khi nó có phần trong rỗng.
2. Chứng minh rằng biên $\overline{U} \setminus U$ của một tập mở $U$ không đâu trù mật.
3. Chứng minh rằng một tập không đâu trù mật khi và chỉ khi bao đóng của nó không đâu trù mật, và tìm một tập có phần trong rỗng mà không phải là không đâu trù mật.
:::

::: exercise exr:baire-real-line {level=2}
Chứng minh mà không dùng @thm:baire-category rằng $\mathbb{R}$ không phải là một hợp đếm được của các tập không đâu trù mật $A_1, A_2, \dots$. Gợi ý: chọn các khoảng đóng bị chặn $I_1 \supseteq I_2 \supseteq \cdots$ có độ dài dương với $I_n \cap A_n = \varnothing$, và dùng tính chất các khoảng lồng nhau (@prop:reals-nested-intervals).
:::

::: exercise exr:baire-irrationals {level=2}
1. Chứng minh rằng tập $\mathbb{R} \setminus \mathbb{Q}$ là một tập $G_\delta$, và nó không phải là một tập $F_\sigma$.
2. Chứng minh rằng tập $\{ x \in \mathbb{R} : x \sqrt 2 \notin \mathbb{Q} \}$ là một tập $G_\delta$ trù mật.
3. Chứng minh rằng một tập đếm được trù mật của một không gian mêtric đầy đủ khác rỗng không có điểm cô lập thì không phải là một tập $G_\delta$.
:::

::: exercise exr:baire-dense-g-delta {level=2}
Cho $X$ là một không gian mêtric đầy đủ khác rỗng không có điểm cô lập, và cho $G$ là một tập $G_\delta$ trù mật của $X$.

1. Chứng minh rằng $G$ không đếm được. Gợi ý: nếu $G = \{ g_1, g_2, \dots \}$, hãy giao $G$ với các tập mở trù mật $X \setminus \{g_n\}$.
2. Chứng minh rằng giao của hai tập $G_\delta$ trù mật của $X$ là một tập $G_\delta$ trù mật.
3. Suy ra rằng không tập con $G_\delta$ nào của $\mathbb{R}$ vừa trù mật vừa đếm được, và rằng giao của mỗi khoảng mở với một tập $G_\delta$ trù mật của $\mathbb{R}$ là không đếm được.
:::

::: exercise exr:baire-quotients-compute {level=2 compute=true}
Dùng một chương trình cho @alg:baire-difference-quotients, chẳng hạn gói `examples/N3/weierstrass`.

1. Tính $Q_k$ với $k = 4, \dots, 40$ cho hàm Weierstrass với $a = \tfrac12$ và $b = 3$, và với $a = \tfrac12$ và $b = 13$, tại điểm nhị phân hữu hạn có $46$ chữ số nhị phân gần $\tfrac13$ nhất. Tìm hệ số góc của $\log_2 Q_k$, và so sánh chúng với $1 - \log 2/\log b$.
2. Tính $Q_k$ cho hàm Takagi tại $0$ và tại $\tfrac{3}{10}$, làm tròn về một điểm nhị phân hữu hạn. Giải thích sự tăng tại $0$ bằng các hệ số góc $D_n = n$ của N1.
3. Tính $Q_k$ cho $f(x) = x^2$ tại $\tfrac12$, và giải thích vì sao các giá trị thôi khớp với $1 + 2^{-k}$ khi $k$ lớn.
:::

::: exercise exr:baire-lean {level=2 lean=true}
Phát biểu các sự kiện sau trong Lean 4 với Mathlib. Mathlib viết `Dense s`, `IsOpen s` và `IsGδ s`, và `BaireSpace X` cho một không gian Baire.

1. Trong một không gian mêtric đầy đủ, giao của một dãy các tập mở trù mật là trù mật.
2. Tập các số vô tỉ là một tập $G_\delta$ của $\mathbb{R}$.
3. Tập các điểm mà một hàm $f \colon \mathbb{R} \to \mathbb{R}$ liên tục tại đó là một tập $G_\delta$.
4. Nguyên lý bị chặn đều, phần 1 của @thm:baire-uniform-boundedness.
:::

::: lean exr:baire-lean
:::

::: exercise exr:baire-hamel {level=3}
Một cơ sở Hamel của một không gian vectơ $V$ là một tập $B$ sao cho mỗi vectơ của $V$ là một tổ hợp tuyến tính hữu hạn của các vectơ của $B$ theo đúng một cách.

1. Cho $V$ là một không gian Banach có một cơ sở Hamel đếm được $e_1, e_2, \dots$. Chứng minh rằng bao tuyến tính $V_n$ của $e_1, \dots, e_n$ là tập đóng có phần trong rỗng. Gợi ý: dùng @cor:nsp-finite-dim, và chỉ ra rằng một không gian con chứa một hình cầu thì là toàn bộ không gian.
2. Suy ra rằng một không gian Banach có một cơ sở Hamel đếm được thì có số chiều hữu hạn.
3. Suy ra rằng không gian các đa thức không có chuẩn nào làm nó thành một không gian Banach.
:::

::: exercise exr:baire-monotone {level=3}
Cho $M_{c,d}$ là tập các hàm $f \in C[0, 1]$ tăng trên $[c, d]$, với các số hữu tỉ $c < d$ trong $[0, 1]$.

1. Chứng minh rằng $M_{c,d}$ đóng trong $C[0, 1]$.
2. Chứng minh rằng $M_{c,d}$ có phần trong rỗng. Gợi ý: cộng thêm một hàm răng cưa nhỏ có các hệ số góc dốc.
3. Suy ra rằng các hàm trong $C[0, 1]$ đơn điệu trên một khoảng nào đó tạo thành một tập gầy.
:::

::: exercise exr:baire-c-one-meagre {level=3}
Cho $C^1[0, 1]$ là tập các hàm trong $C[0, 1]$ có đạo hàm liên tục trên $[0, 1]$, đạo hàm một phía tại hai đầu mút.

1. Với $n \ge 1$, chứng minh rằng tập $L_n$ các hàm với $|f(t) - f(s)| \le n |t - s|$ với mọi $s, t$ là tập đóng có phần trong rỗng trong $C[0, 1]$.
2. Suy ra rằng $C^1[0, 1]$ gầy trong $C[0, 1]$, mà không dùng @thm:baire-nowhere-differentiable.
3. Tập $C^1[0, 1]$ có trù mật trong $C[0, 1]$ không?
:::

::: exercise exr:baire-smooth {level=3}
Cho $f \colon \mathbb{R} \to \mathbb{R}$ có đạo hàm mọi cấp, và giả sử với mỗi $x$ có một $n \ge 0$ với $f^{(n)}(x) = 0$.

1. Chứng minh rằng các tập $A_n = \{ x : f^{(n)}(x) = 0 \}$ là tập đóng và phủ $\mathbb{R}$.
2. Suy ra rằng $f$ trùng với một đa thức trên một khoảng nào đó có độ dài dương.
3. Chứng minh rằng các mảnh đa thức là trù mật: mỗi khoảng mở chứa một khoảng trên đó $f$ là một đa thức.
:::

::: exercise exr:baire-one-sided {level=4 source=banach1931}
Cho $R_n$ là tập các hàm $f \in C[0, 1]$ sao cho có một $x \in [0, 1 - \tfrac1n]$ thỏa mãn $|f(x + h) - f(x)| \le n h$ với mọi $h \in (0, \tfrac1n]$.

1. Chứng minh rằng $R_n$ là tập đóng và có phần trong rỗng.
2. Chứng minh rằng mỗi hàm có đạo hàm phải hữu hạn tại một điểm nào đó của $[0, 1)$ nằm trong một $R_n$ nào đó.
3. Suy ra rằng các hàm không có đạo hàm phải hữu hạn tại điểm nào của $[0, 1)$ tạo thành một tập phần dư của $C[0, 1]$.
:::

::: exercise exr:baire-holder {level=4 source=hardy1916}
Cho $0 < a < 1$ và $b > 1$ với $ab > 1$, cho $W$ là hàm của @eq:baire-weierstrass, và đặt $\alpha = \log(1/a)/\log b$, khi đó $0 < \alpha < 1$.

1. Chứng minh rằng $|W(x + h) - W(x)| \le C |h|^\alpha$ với mọi $x$ và mọi $h$ với $0 < |h| \le 1$, với một hằng số $C$. Gợi ý: tách chuỗi tại $m$ với $b^{-m} \le |h| < b^{1-m}$, và dùng định lý giá trị trung bình cho các số hạng với $k < m$.
2. Cho $b$ là một số nguyên lẻ với $ab > 1 + \tfrac{3\pi}{2}$. Dùng các điểm $y_m$ của chứng minh @prop:baire-weierstrass-function để chỉ ra rằng không có $x$ nào và không có $\beta > \alpha$ nào cho một cận $|W(t) - W(x)| \le C |t - x|^\beta$ với mọi $t$ gần $x$.
:::

::: exercise exr:baire-class-one-closed {level=4 source=baire1899}
Cho $X$ là một không gian mêtric đầy đủ và cho $f \colon X \to \mathbb{R}$.

1. Giả sử $f$ thuộc lớp Baire một. Chứng minh rằng với mỗi tập đóng khác rỗng $F \subseteq X$, thu hẹp của $f$ lên $F$ có một điểm liên tục.
2. Cho $E$ là tập các đầu mút của các khoảng tạo nên các bước $C_n$ của tập Cantor. Chứng minh rằng $\mathbf{1}_E$ không thuộc lớp Baire một trên $\mathbb{R}$.
3. Baire đã chứng minh chiều ngược lại của phần 1 khi $X = \mathbb{R}$. Hãy dùng nó để chỉ ra rằng hàm Thomae thuộc lớp Baire một.
:::
