---
title: "Cận yếu"
source: content/N13-harmonic-analysis/03-hilbert-transform/03-hht-weak.md
source_hash: "d22277f2"
translator: agent
reviewed_by: ""
---

Các biến đổi của các hàm khả tích không có cận chung nào trong $L^1$, ngay cả trên một tập bị chặn. Cho $f(y) = \frac{1}{y \log^2 y}$ trên $(0, \frac12)$ và $f = 0$ ở những chỗ khác. Khi đó $\int_0^x f \, dy = \frac{1}{|\log x|}$ với $0 < x < \frac12$, nên $f \in L^1$. Cho $f_\delta = f$ trên $(\delta, \frac12)$ và $f_\delta = 0$ ở những chỗ khác. Các hàm này thuộc $L^1 \cap L^2$, và @lem:hht-away cho với $\delta < x < \frac12$
$$ |H f_\delta(-x)| = \frac1\pi \int_\delta^{1/2} \frac{f(y)}{x + y} \, dy \ge \frac{1}{2 \pi x} \int_\delta^x f(y) \, dy = \frac{1}{2 \pi x} \Big( \frac{1}{|\log x|} - \frac{1}{|\log \delta|} \Big) . $$ {#eq:hht-not-integrable}
Khi $\delta \to 0$ vế phải tăng tới $\frac{1}{2 \pi x |\log x|}$, một hàm không khả tích gần $0$. Vậy tích phân của $|H f_\delta|$ trên $(-\frac12, 0)$ tiến tới $\infty$, trong khi $\lVert f_\delta \rVert_1 \le \lVert f \rVert_1$. Vì thế, tại $p = 1$ ta tìm một cận trong $L^1$ yếu (@def:hmx-weak-lp). Trước hết ta cần nhân ở xa giá.

::: lemma lem:hht-away (Các giá trị ở xa giá) {lean="none: Mathlib has no Hilbert transform"}
Cho $1 < p < \infty$, cho $f \in L^p(\mathbb{R})$, và cho $f = 0$ hầu khắp nơi trên một tập mở $J$. Khi đó
$$ Hf(x) = \frac1\pi \int_{\mathbb{R}} \frac{f(y)}{x - y} \, dy \qquad \text{với hầu hết mọi } x \in J . $$ {#eq:hht-away}
Tích phân này hội tụ tuyệt đối với mọi $x \in J$.
:::

::: proof
Cho $x \in J$, và cho $(x - \delta, x + \delta) \subseteq J$. Trên tập $|x - y| \ge \delta$ hàm $\frac{1}{x - y}$ thuộc $L^{p'}$. Vậy tích phân hội tụ theo bất đẳng thức Hölder, và nó phụ thuộc liên tục vào $f$ trong $L^p$.

Trước hết cho $f \in L^1 \cap L^2$. Với $\varepsilon < \delta$, tích phân bị cắt của @prop:plch-principal-value tại $x$ là tích phân @eq:hht-away trên $|x - y| < \frac1\varepsilon$. Vậy nó hội tụ về tích phân đầy đủ với mọi $x \in J$. Nó cũng hội tụ về $Hf$ trong $L^2$, nên một dãy con hội tụ về $Hf$ hầu khắp nơi.

Trong trường hợp tổng quát cho $f_k = f$ tại những điểm có $|f| \le k$ và $|x| \le k$, và $f_k = 0$ ở những chỗ khác. Khi đó $f_k \to f$ trong $L^p$. Các tích phân hội tụ với mọi $x \in J$, và $Hf_k \to Hf$ trong $L^p$, nên cũng hầu khắp nơi trên một dãy con.
:::

## Định lý Kolmogorov

::: theorem thm:hht-kolmogorov (Kolmogorov) {lean="none: Mathlib has no weak bound for the Hilbert transform"}
1. Với mọi hàm phức $f \in L^1(\mathbb{R}) \cap L^2(\mathbb{R})$ và mọi $\alpha > 0$
$$ |\{ |Hf| > \alpha \}| \le \frac{9}{\alpha} \, \lVert f \rVert_1 . $$ {#eq:hht-weak}
2. Có đúng một toán tử tuyến tính $H$ từ $L^1(\mathbb{R})$ vào các hàm đo được thỏa mãn @eq:hht-weak với mọi $f \in L^1(\mathbb{R})$ và trùng với biến đổi Hilbert trên $L^1 \cap L^2$. Nó trùng với toán tử của @thm:hht-riesz trên $L^1 \cap L^p$ với $1 < p < \infty$, và @lem:hht-away cũng đúng với $p = 1$.
:::

Ý tưởng là chia $f$ thành một phần tốt $g$ và một phần xấu $b$. Phần tốt bị chặn bởi $\alpha$, và chuẩn $L^2$ kiểm soát nó. Phần xấu sống trên một tập nhỏ, là một hợp các khoảng, và nó có tích phân $0$ trên mỗi khoảng đó. Tích phân $0$ làm cho biến đổi của mỗi mảnh nhỏ ở xa khoảng của nó.

::: proof
*Bước 1: các phần.* Ta áp dụng bổ đề mặt trời mọc (@lem:hmx-rising-sun) cho $f$ và $\alpha$. Nó cho các khoảng mở bị chặn rời nhau $I_j$ có hợp là $E$, sao cho
$$ \frac{1}{|I_j|} \int_{I_j} |f| \, dx = \alpha , \qquad |E| = \sum_j |I_j| \le \frac1\alpha \lVert f \rVert_1 . $$
Ở đây $E = \{ M_+ f > \alpha \}$, và $M_+ f(x)$ là cận trên đúng của các trung bình của $|f|$ trên các khoảng $(x, x + h)$ với $h > 0$. Ngoài $E$ ta có $M_+ f \le \alpha$, nên $|f| \le \alpha$ hầu khắp nơi ở đó, theo @thm:ldiff-lebesgue-differentiation. Gọi $m_j$ là trung bình của $f$ trên $I_j$, nên $|m_j| \le \alpha$. Đặt
$$ g = f \text{ ngoài } E , \quad g = m_j \text{ trên } I_j , \qquad b_j = (f - m_j) 1_{I_j} , \quad b = \sum_j b_j = f - g . $$
Khi đó $|g| \le \alpha$ và $\lVert g \rVert_1 \le \lVert f \rVert_1$. Ta cũng có $\int b_j = 0$ và $\lVert b_j \rVert_1 \le 2 \int_{I_j} |f|$. @fig:hht-pieces cho thấy một ví dụ. Vì $f$ và $g$ thuộc $L^2$ và các khoảng rời nhau, chuỗi các $b_j$ hội tụ trong $L^2$. Nếu $|Hf| > \alpha$, thì $|Hg| > \frac\alpha2$ hoặc $|Hb| > \frac\alpha2$.

*Bước 2: phần tốt.* Theo bất đẳng thức Markov
$$ |\{ |Hg| > \tfrac\alpha2 \}| \le \frac{4}{\alpha^2} \lVert Hg \rVert_2^2 = \frac{4}{\alpha^2} \lVert g \rVert_2^2 \le \frac{4}{\alpha^2} \, \alpha \lVert g \rVert_1 \le \frac4\alpha \lVert f \rVert_1 . $$

*Bước 3: phần xấu.* Gọi $c_j$ là tâm của $I_j$, $2 r_j$ là độ dài của nó, và $2 I_j$ là khoảng có tâm $c_j$ và độ dài $4 r_j$. Hợp của các $2 I_j$ có độ đo không quá $2 |E| \le \frac2\alpha \lVert f \rVert_1$. Với hầu hết mọi $x \notin 2 I_j$ ta có, theo @lem:hht-away và $\int b_j = 0$,
$$ |H b_j(x)| = \Big| \frac1\pi \int_{I_j} b_j(y) \Big( \frac{1}{x - y} - \frac{1}{x - c_j} \Big) dy \Big| \le \frac1\pi \int_{I_j} |b_j(y)| \frac{|y - c_j|}{|x - y| \, |x - c_j|} \, dy \le \frac{2 r_j}{\pi |x - c_j|^2} \lVert b_j \rVert_1 , $$ {#eq:hht-cancel}
vì $|y - c_j| < r_j$ và $|x - y| \ge \frac12 |x - c_j|$. Tích phân của $2 r_j |x - c_j|^{-2}$ trên $|x - c_j| > 2 r_j$ là $2$. Vậy
$$ \int_{\mathbb{R} \setminus 2 I_j} |H b_j| \, dx \le \frac2\pi \lVert b_j \rVert_1 \le \frac4\pi \int_{I_j} |f| \, dx . $$
Chuỗi các $b_j$ hội tụ về $b$ trong $L^2$, nên các tổng riêng của $\sum H b_j$ có một dãy con hội tụ về $Hb$ hầu khắp nơi. Vậy $|Hb| \le \sum_j |H b_j|$ hầu khắp nơi, và tích phân của $|Hb|$ ở ngoài $\bigcup_j 2 I_j$ không quá $\frac4\pi \lVert f \rVert_1$. Bất đẳng thức Markov cho
$$ |\{ |Hb| > \tfrac\alpha2 \}| \le \frac2\alpha \lVert f \rVert_1 + \frac{8}{\pi \alpha} \lVert f \rVert_1 . $$
Tổng của mọi số hạng là $\big( 6 + \frac8\pi \big) \frac1\alpha \lVert f \rVert_1$, và $6 + \frac8\pi < 9$.

*Bước 4: mở rộng.* Cho $f \in L^1$, và cho $f_n \in L^1 \cap L^2$ với $\lVert f_{n+1} - f_n \rVert_1 \le 4^{-n}$ và $f_n \to f$ trong $L^1$. Theo phần 1, tập mà trên đó $|H f_{n+1} - H f_n| > 2^{-n}$ có độ đo không quá $9 \cdot 2^{-n}$. Vậy theo @prop:mct-borel-cantelli dãy $H f_n$ hội tụ hầu khắp nơi về một hàm $Hf$. Ở ngoài một tập có độ đo không quá $18 \cdot 2^{-n}$ ta có $|Hf - H f_n| \le 2^{1-n}$, nên dãy cũng hội tụ theo độ đo. Nếu $f_n'$ là một dãy khác thuộc loại này, thì $H(f_n - f_n') \to 0$ theo độ đo theo phần 1. Vậy $Hf$ không phụ thuộc vào dãy, và $H$ tuyến tính. Với $0 < \delta < \alpha$
$$ |\{ |Hf| > \alpha \}| \le |\{ |H f_n| > \alpha - \delta \}| + |\{ |Hf - H f_n| > \delta \}| . $$
Ta cho $n \to \infty$ rồi cho $\delta \to 0$, và được @eq:hht-weak. Một toán tử có các tính chất của phần 2 thỏa mãn $H f_n \to Hf$ theo độ đo, nên nó là duy nhất.

Với $f \in L^1 \cap L^p$ và với khẳng định về @lem:hht-away ta dùng các hàm $f_k$ trong chứng minh của bổ đề đó. Chúng hội tụ về $f$ trong $L^1$, và trong $L^p$ nếu $f \in L^p$. Với $x \in J$ nhân $\frac{1}{x - y}$ bị chặn trên $|x - y| \ge \delta$, nên các tích phân hội tụ.
:::

::: figure fig:hht-pieces {fig=n13-hht-pieces width=0.95}
Hai phần ở độ cao $\alpha = 2$. Trái: hàm bậc thang $f$ có các giá trị $0, 0, 1, 4, 0, 0, 3, 0$ trên $[0, 8)$, và các khoảng $(1.5, 4)$ và $(5.5, 7)$ của bổ đề mặt trời mọc (nét đậm trên trục). Giữa: phần tốt, với $\lVert g \rVert_2^2 = 16 = \alpha \lVert f \rVert_1$. Phải: phần xấu. Tích phân của nó trên mỗi khoảng là $0$.
:::

::: remark rem:hht-l1 (Điều còn lại trong $L^1$)
Với $f \in L^1$ hàm $Hf$ hữu hạn hầu khắp nơi, và theo @prop:hmx-kolmogorov lũy thừa $|Hf|^q$ khả tích trên mỗi tập bị chặn với $0 < q < 1$. Với hàm $f$ của @eq:hht-not-integrable ta có $|Hf(-x)| \ge \frac{1}{2 \pi x |\log x|}$ gần $0$, nên $q = 1$ không được phép. Toán tử $H$ có kiểu yếu $(1, 1)$ và kiểu mạnh $(2, 2)$. Vậy @thm:hip-marcinkiewicz chứng minh lại @thm:hht-riesz với $1 < p < 2$, và tính đối ngẫu cho $p > 2$. Chương 4 đi theo con đường này trong $\mathbb{R}^n$, nơi không có đẳng thức cho bình phương.
:::

::: check chk:hht-weak
1. Chứng minh dùng ở đâu việc $\int b_j = 0$?
2. Dùng khối $1_{[0,1]}$ để chứng minh rằng không thể thay số $9$ trong @eq:hht-weak bởi một số nhỏ hơn $\frac2\pi$.
3. Trong chứng minh hàm $f$ có thể phức. Bổ đề mặt trời mọc nhìn thấy hàm nào?
:::
