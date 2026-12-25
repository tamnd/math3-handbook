---
title: "Các hình lập phương nhị phân"
source: content/N13-harmonic-analysis/01-maximal-function/02-hmx-dyadic.md
source_hash: "976dc591"
translator: agent
reviewed_by: ""
---

Hai hình cầu có thể chồng lên nhau theo nhiều cách, và vì thế N6 cần bổ đề phủ Vitali. Bây giờ ta chọn những hình lập phương không bao giờ chồng lên nhau một phần. Khi đó các hình lập phương lớn nhất có trung bình cao tự chúng đã rời nhau.

Cho $k$ là một số nguyên. Các hình lập phương thế hệ $k$ là $2^{-k} ( j + [0, 1)^n )$ với $j \in \mathbb{Z}^n$. Chúng có cạnh $2^{-k}$, nên $k$ lớn hơn nghĩa là hình lập phương nhỏ hơn. Một **hình lập phương nhị phân** là một hình lập phương thuộc một thế hệ nào đó. Viết $\mathcal{D}_k$ cho tập mọi hình lập phương thế hệ $k$, và $\mathcal{D}$ cho tập mọi hình lập phương nhị phân.

::: proposition prop:hmx-dyadic-cubes (Các hình lập phương nhị phân)
1. Với mỗi $k$ các hình lập phương của $\mathcal{D}_k$ rời nhau, và hợp của chúng là $\mathbb{R}^n$.
2. Mỗi hình lập phương của $\mathcal{D}_k$ nằm trong đúng một hình lập phương của $\mathcal{D}_{k-1}$, là cha của nó. Một hình lập phương là hợp rời của $2^n$ hình lập phương nhận nó làm cha, là các con của nó.
3. Hai hình lập phương nhị phân rời nhau, hoặc một hình nằm trong hình kia.
4. Cho $\mathcal{F} \subseteq \mathcal{D}$ là một họ mà các hình lập phương của nó có cạnh bị chặn. Mỗi hình lập phương của $\mathcal{F}$ nằm trong một hình lập phương tối đại của $\mathcal{F}$, tức là một hình không nằm trong hình lập phương nào khác của $\mathcal{F}$. Các hình lập phương tối đại rời nhau, và hợp của chúng là hợp của $\mathcal{F}$.
:::

::: proof
Điểm $x$ nằm trong $2^{-k}(j + [0, 1)^n)$ khi và chỉ khi $j_i$ là phần nguyên của $2^k x_i$ với mỗi $i$. Đây là phần 1. Khoảng $2^{-k}[j_i, j_i + 1)$ nằm trong $2^{-k+1}[l_i, l_i + 1)$, ở đó $l_i$ là phần nguyên của $j_i / 2$, và nó là một trong hai nửa của khoảng đó. Điều này cho phần 2.

Với phần 3, cho $Q \in \mathcal{D}_k$ và $Q' \in \mathcal{D}_l$ với $l \le k$. Theo phần 2, $Q$ nằm trong một hình lập phương $Q'' \in \mathcal{D}_l$. Theo phần 1, $Q'' = Q'$ hoặc $Q'' \cap Q' = \emptyset$. Với phần 4, chỉ có hữu hạn hình lập phương nhị phân chứa một $Q \in \mathcal{F}$ cho trước và có cạnh nhỏ hơn cận đó. Hình lớn nhất trong số đó thuộc $\mathcal{F}$ là tối đại. Hai hình lập phương tối đại rời nhau theo phần 3.
:::

::: lean prop:hmx-dyadic-cubes
:::

## Hàm cực đại

Cho $\mu$ là một [[radon-measure|độ đo Radon]] trên $\mathbb{R}^n$. Một hình lập phương nhị phân có bao đóng compact, nên độ đo của nó hữu hạn. Ta viết $f \in L^1_{\mathrm{loc}}(\mu)$ nếu $f$ là một hàm Borel khả tích đối với $\mu$ trên mỗi tập bị chặn.

::: definition def:hmx-dyadic-maximal (Hàm cực đại nhị phân)
Cho $f \in L^1_{\mathrm{loc}}(\mu)$. **Hàm cực đại nhị phân** của $f$ đối với độ đo $\mu$ là
$$ M_d^\mu f(x) = \sup_{Q \ni x} \frac{1}{\mu(Q)} \int_Q |f| \, d\mu , $$ {#eq:hmx-dyadic-maximal}
ở đó $Q$ chạy qua các hình lập phương nhị phân với $x \in Q$ và $\mu(Q) > 0$. Với độ đo Lebesgue ta viết $M_d f$. Nếu không có hình lập phương nào như vậy, giá trị là $0$.
:::

::: lean def:hmx-dyadic-maximal
:::

Với $f = 1_{[0, 1)}$ trên đường thẳng, cho $2^{k-1} \le x < 2^k$ với $k \ge 1$. Khoảng nhị phân nhỏ nhất chứa $x$ và gặp khối là $[0, 2^k)$. Vậy ở đó $M_d f(x) = 2^{-k}$, một số nằm giữa $\frac{1}{2x}$ và $\frac1x$. Với $x < 0$ không có khoảng nhị phân nào chứa $x$ và gặp khối, nên $M_d f(x) = 0$, trong khi $Mf(x) = \frac{1}{2(1 - x)}$.

Vậy không có hằng số $C$ nào với $Mf \le C M_d f$ tại mỗi điểm. Mục 1.4 so sánh độ lớn của các tập mà trên đó hai hàm này lớn.

## Cận yếu và cận $L^p$

Cố định một độ cao $\alpha$. Các hình lập phương nhị phân lớn nhất có trung bình của $|f|$ lớn hơn $\alpha$ thì rời nhau, và chúng lấp đầy tập mà trên đó $M_d^\mu f > \alpha$. Một tổng trên các hình lập phương này cho cận yếu, không mất mát gì.

Với tích phân của một lũy thừa ta dùng công thức bánh nhiều tầng. Cho $\mu$ là σ-hữu hạn, $g \ge 0$ đo được và $0 < p < \infty$. Trong $\int g^p \, d\mu = \int_0^\infty \mu\{g^p > t\} \, dt$ (@prop:fub-layer-cake) đặt $t = \alpha^p$. Điều này cho
$$ \int g^p \, d\mu = p \int_0^\infty \alpha^{p-1} \mu\{g > \alpha\} \, d\alpha . $$ {#eq:hmx-layer-cake}

::: theorem thm:hmx-dyadic (Định lý cực đại nhị phân) {lean="none: thư viện này có hàm cực đại nhị phân, nhưng không có các cận của nó"}
Cho $\mu$ là một độ đo Radon trên $\mathbb{R}^n$.

1. Với $f \in L^1_{\mathrm{loc}}(\mu)$ và $\alpha > 0$,
$$ \mu\{M_d^\mu f > \alpha\} \le \frac1\alpha \int_{\{M_d^\mu f > \alpha\}} |f| \, d\mu . $$ {#eq:hmx-dyadic-weak}
Nói riêng, $\mu\{M_d^\mu f > \alpha\} \le \frac1\alpha \lVert f \rVert_{L^1(\mu)}$.
2. Với $1 < p \le \infty$ và $f \in L^p(\mu)$,
$$ \lVert M_d^\mu f \rVert_{L^p(\mu)} \le p' \, \lVert f \rVert_{L^p(\mu)} , \qquad p' = \frac{p}{p - 1} . $$ {#eq:hmx-dyadic-lp}
:::

::: proof
*Phần 1.* Có thể không có hình lập phương lớn nhất, nên trước hết ta chặn các cạnh. Với $N \ge 1$ cho $\mathcal{F}_N$ là họ các hình lập phương nhị phân $Q$ có cạnh không quá $2^N$ với $\mu(Q) > 0$ và $\int_Q |f| \, d\mu > \alpha \mu(Q)$, và cho $E_N$ là hợp của nó. Các hình lập phương tối đại $Q_1, Q_2, \dots$ của $\mathcal{F}_N$ rời nhau và có hợp $E_N$, theo @prop:hmx-dyadic-cubes. Vậy
$$ \mu(E_N) = \sum_j \mu(Q_j) \le \frac1\alpha \sum_j \int_{Q_j} |f| \, d\mu = \frac1\alpha \int_{E_N} |f| \, d\mu . $$
Các tập $E_N$ tăng theo $N$, và hợp của chúng là $\{M_d^\mu f > \alpha\}$. Tập này là một hợp đếm được các hình lập phương, nên $M_d^\mu f$ là một hàm Borel. Bây giờ cho $N \to \infty$. Cả hai vế hội tụ theo định lý hội tụ đơn điệu.

*Phần 2.* Với $p = \infty$ mỗi trung bình của $|f|$ không quá $\lVert f \rVert_\infty$, và $p' = 1$. Cho $1 < p < \infty$ và viết $g = M_d^\mu f$. Trước hết giả sử $f \in L^1(\mu) \cap L^p(\mu)$. Với $A > 0$ cho $g_A = \min(g, A)$. Khi đó $\{g_A > \alpha\}$ là $\{g > \alpha\}$ với $\alpha < A$, và nó rỗng với $\alpha \ge A$. Theo @eq:hmx-layer-cake, phần 1 và định lý Tonelli,
$$ \begin{aligned} \int g_A^p \, d\mu &= p \int_0^A \alpha^{p-1} \mu\{g > \alpha\} \, d\alpha \le p \int_0^A \alpha^{p-2} \int_{\{g > \alpha\}} |f| \, d\mu \, d\alpha \\ &= p \int |f| \int_0^{g_A} \alpha^{p-2} \, d\alpha \, d\mu = p' \int |f| \, g_A^{p-1} \, d\mu . \end{aligned} $$
Theo bất đẳng thức Hölder, tích phân cuối không quá $\lVert f \rVert_p \lVert g_A \rVert_p^{p-1}$. Chuẩn $\lVert g_A \rVert_p$ hữu hạn, vì cận yếu cho $\int g_A^p \, d\mu \le p \int_0^A \alpha^{p-2} \lVert f \rVert_1 \, d\alpha < \infty$. Nếu nó bằng $0$, thì không có gì để chứng minh. Trong trường hợp còn lại, ta có thể chia cho $\lVert g_A \rVert_p^{p-1}$. Do đó $\lVert g_A \rVert_p \le p' \lVert f \rVert_p$, và $A \to \infty$ cho khẳng định theo định lý hội tụ đơn điệu.

Với một $f \in L^p(\mu)$ tổng quát, cho $f_i = |f| \, 1_{B_i(0)}$. Vì $\mu(B_i(0)) < \infty$, bất đẳng thức Hölder cho thấy $f_i \in L^1(\mu)$. Các $f_i$ tăng tới $|f|$. Vậy các trung bình của chúng trên mỗi hình lập phương tăng tới trung bình của $|f|$, và $M_d^\mu f_i$ tăng tới $M_d^\mu f$. Nhờ định lý hội tụ đơn điệu, cận vẫn đúng khi chuyển qua giới hạn.
:::

Hằng số $1$ trong phần 1 là tốt nhất có thể, như $f = 1_{[0, 1)}$ cho thấy khi $\alpha \to 1$. Hằng số $p'$ tăng như $\frac{1}{p - 1}$ khi $p \to 1$, và theo @exr:hmx-dyadic-constant điều này không tránh được.

## Các hình lập phương dừng

Với độ đo Lebesgue các hình lập phương tối đại có thêm một tính chất. Cho $f \in L^1(\mathbb{R}^n)$. Trung bình của $|f|$ trên một hình lập phương $Q$ không quá $\lVert f \rVert_1 / |Q|$, nên các hình lập phương có trung bình lớn hơn $\alpha$ có cạnh bị chặn, và các hình tối đại tồn tại. Ta gọi chúng là các hình lập phương dừng của $f$ ở độ cao $\alpha$. Đi từ các hình lập phương lớn xuống các con của chúng, ta dừng khi trung bình lần đầu tiên vượt $\alpha$. Cha $Q'$ của một hình lập phương dừng $Q$ có trung bình không quá $\alpha$, và $|Q'| = 2^n |Q|$. Vậy
$$ \alpha < \frac{1}{|Q|} \int_Q |f| \, dx \le 2^n \alpha . $$ {#eq:hmx-stopping}
Một hình lập phương nhị phân chứa một điểm nằm ngoài các hình lập phương dừng có trung bình không quá $\alpha$. Các hình lập phương chứa $x$ co lại đều về $x$ (@prop:ldiff-nicely), nên ở đó
$$ |f(x)| \le \alpha \qquad \text{với hầu khắp } x \text{ ngoài các hình lập phương dừng.} $$ {#eq:hmx-stopping-outside}
Trong @fig:hmx-dyadic các hình lập phương của độ cao lớn hơn nằm trong các hình của độ cao nhỏ hơn.

::: figure fig:hmx-dyadic {fig=n13-hmx-dyadic width=0.95}
Một hàm trên $[0, 1)^2$ không đổi trên $1024$ hình vuông nhỏ (trái, đậm hơn ở chỗ nó lớn hơn), và các hình vuông dừng của nó. Có $15$ hình ở độ cao $1$ và $22$ hình ở độ cao $2$. Trung bình trên mỗi hình lớn hơn $\alpha$ và không quá $4\alpha$. Các hình vuông nét đứt bên phải là các hình của độ cao $1$.
:::

::: check chk:hmx-dyadic
1. Những khoảng nhị phân nào chứa điểm $\frac13$ và có cạnh ít nhất $\frac14$ và không quá $2$?
2. Cho $\mu$ là tổng của khối lượng $1$ tại $0$ và khối lượng $3$ tại $\frac12$ trên đường thẳng, và $f = 1_{\{0\}}$. Tìm $M_d^\mu f(0)$ và $M_d^\mu f(\frac12)$.
3. Chứng minh phần 2 của @thm:hmx-dyadic dùng $p > 1$ ở đâu?
:::
