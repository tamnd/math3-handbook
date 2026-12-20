---
title: Định lý Arzelà-Ascoli
source: content/N3-real-analysis/10-arzela-ascoli/03-asc-theorem.md
source_hash: "ec6035a9"
translator: agent
reviewed_by: ""
---

Mục này tìm các tập compact của $C(K)$. Một tập compact thì đóng, nên nhiều tập hàm tự nhiên không compact chỉ vì chúng không đóng. Khái niệm sau bao gồm các tập đó.

::: definition def:asc-relatively-compact (Tập compact tương đối)
Một tập con $A$ của một không gian mêtric $X$ là một **tập compact tương đối** trong $X$ khi bao đóng $\overline{A}$ của nó compact.
:::

::: lean def:asc-relatively-compact
:::

::: proposition prop:asc-relatively-compact (Các phép thử cho tính compact tương đối)
Cho $A$ là một tập con của một không gian mêtric $X$.

1. Tập $A$ compact tương đối khi và chỉ khi mỗi dãy trong $A$ có một dãy con hội tụ trong $X$.
2. Nếu $X$ đầy đủ, thì $A$ compact tương đối khi và chỉ khi nó hoàn toàn bị chặn.
:::

::: proof
1. Nếu $\overline{A}$ compact, nó compact theo dãy (@thm:cpt-sequential-equivalence), và một dãy trong $A$ là một dãy trong $\overline{A}$. Ngược lại, cho $(y_n)$ là một dãy trong $\overline{A}$. Chọn $a_n \in A$ với $d(a_n, y_n) < \tfrac1n$. Một dãy con $a_{n_k}$ hội tụ tới một $x \in X$ nào đó, và khi đó $y_{n_k} \to x$ cũng vậy. Vì $\overline{A}$ đóng, $x \in \overline{A}$. Vậy $\overline{A}$ compact theo dãy, nên nó compact.
2. Một tập con của một tập hoàn toàn bị chặn thì hoàn toàn bị chặn, nên một tập compact tương đối thì hoàn toàn bị chặn. Ngược lại, cho $A$ hoàn toàn bị chặn. Một $\varepsilon$-lưới hữu hạn của $A$ là một $2\varepsilon$-lưới hữu hạn của $\overline{A}$, nên $\overline{A}$ hoàn toàn bị chặn. Nó đóng trong không gian đầy đủ $X$, nên nó đầy đủ (@thm:cmpl-closed-subspace), và nó compact theo @cor:cpt-closed-totally-bounded.
:::

::: lean prop:asc-relatively-compact
:::

## Lập luận đường chéo

Chứng minh của định lý chính trước hết làm cho một dãy con hội tụ tại đếm được điểm. Công cụ là lập luận đường chéo, mà @thm:cpt-countable-product đã dùng cho các tích đếm được.

::: proposition prop:asc-diagonal (Lập luận đường chéo)
Cho $D = \{ d_1, d_2, d_3, \dots \}$ là một tập đếm được, và cho $(f_n)$ là một dãy hàm thực trên $D$ với $\sup_n |f_n(d)| < \infty$ với mỗi $d \in D$. Khi đó có một dãy con $(f_{n_k})$ hội tụ tại mỗi điểm của $D$.
:::

::: proof
Ta chọn các tập chỉ số vô hạn $S_1 \supseteq S_2 \supseteq S_3 \supseteq \cdots$. Dãy $(f_n(d_1))$ bị chặn, nên theo @thm:bolzano-weierstrass nó hội tụ dọc theo một tập chỉ số vô hạn $S_1$ nào đó. Cho $j \ge 2$, và giả sử $S_{j-1}$ đã được chọn. Dãy bị chặn $(f_n(d_j))_{n \in S_{j-1}}$ hội tụ dọc theo một tập vô hạn $S_j \subseteq S_{j-1}$ nào đó. Khi đó $(f_n(d_i))_{n \in S_j}$ hội tụ với mỗi $i \le j$, vì $S_j \subseteq S_i$.

Cho $n_k$ là phần tử thứ $k$ của $S_k$. Vì $S_{k+1} \subseteq S_k$, phần tử thứ $k$ của $S_k$ nhiều nhất bằng phần tử thứ $k$ của $S_{k+1}$, và phần tử này nhỏ hơn phần tử thứ $k+1$ của $S_{k+1}$. Vậy $n_k < n_{k+1}$. Cố định $j$. Với $k \ge j$ ta có $n_k \in S_k \subseteq S_j$. Vậy $(n_k)_{k \ge j}$ là một dãy tăng trong $S_j$, và $(f_{n_k}(d_j))_{k \ge j}$ là một dãy con của một dãy hội tụ. Nó hội tụ.
:::

@fig:asc-diagonal cho thấy cách chọn. Hàng $k$ liệt kê $S_k$, mỗi hàng là một phần của hàng trên nó, và dãy con chạy dọc đường chéo.

::: figure fig:asc-diagonal {fig=n3-asc-diagonal width=0.75}
Lập luận đường chéo với các tập $S_k = \{ 2^k j - 1 : j \ge 1 \}$. Dọc theo hàng $k$, các giá trị hội tụ tại $d_1, \dots, d_k$. Phần tử thứ $k$ được khoanh tròn của hàng $k$ cho các chỉ số $1, 7, 23, 63, 159, \dots$ của dãy con đường chéo. Từ vị trí thứ $k$ trở đi, các chỉ số này nằm trong hàng $k$, nên các giá trị hội tụ tại mỗi $d_k$.
:::

## Từ một tập trù mật tới toàn bộ K

Sự hội tụ tại các điểm của một tập trù mật nói được ít điều về một dãy tổng quát. Với một dãy đồng liên tục, nó cho sự hội tụ đều.

::: lemma lem:asc-dense-convergence (Hội tụ trên một tập trù mật)
Cho $(f_n)$ là một dãy đồng liên tục trong $C(K)$ hội tụ tại mỗi điểm của một tập trù mật $D \subseteq K$. Khi đó $(f_n)$ hội tụ đều trên $K$ tới một hàm thuộc $C(K)$.
:::

::: proof
Cho $\varepsilon > 0$. Theo @thm:asc-uniform-equicontinuity, dãy là đồng liên tục đều, nên có một $\delta > 0$ với $|f_n(x) - f_n(x')| < \varepsilon/3$ với mọi $n$ mỗi khi $d(x, x') < \delta$. Vì $D$ trù mật, các hình cầu mở $B(d, \delta)$ với $d \in D$ phủ $K$, và do tính compact, hữu hạn hình cầu trong số đó phủ $K$, với các tâm $d_1, \dots, d_m$. Chọn $N$ sao cho $|f_n(d_i) - f_k(d_i)| < \varepsilon/3$ với mọi $n, k \ge N$ và mọi $i \le m$. Cho $x \in K$, và lấy $i$ với $d(x, d_i) < \delta$. Với $n, k \ge N$,
$$ |f_n(x) - f_k(x)| \le |f_n(x) - f_n(d_i)| + |f_n(d_i) - f_k(d_i)| + |f_k(d_i) - f_k(x)| < \varepsilon . $$ {#eq:asc-three-steps}
Vậy $(f_n)$ là một dãy Cauchy trong $C(K)$. Không gian này đầy đủ (@thm:nsp-ck-banach), nên dãy hội tụ trong đó.
:::

@fig:asc-grid-proof cho thấy ba bước của @eq:asc-three-steps. Bước đầu và bước cuối ngắn nhờ tính đồng liên tục, và bước giữa ngắn tại hữu hạn điểm $d_i$.

::: figure fig:asc-grid-proof {fig=n3-asc-grid-proof width=0.65}
Chứng minh của @lem:asc-dense-convergence. Các khoảng bán kính $\delta$ quanh các điểm $d_1, \dots, d_5$ phủ $[0, 1]$, như các thanh dưới trục cho thấy. Các hàm $f_n$ và $f_m$ gần nhau tại mỗi $d_i$. Tại một điểm $x$ gần $d_5$, các đường nét đứt nối $f_n(x)$ tới $f_n(d_5)$, rồi tới $f_m(d_5)$, rồi tới $f_m(x)$. Mỗi bước ngắn hơn $\varepsilon/3$.
:::

## Định lý

::: theorem thm:asc-arzela-ascoli (Định lý Arzelà-Ascoli)
Cho $K$ là một không gian mêtric compact và $\mathcal{F} \subseteq C(K)$. Các điều sau tương đương.

1. $\mathcal{F}$ compact tương đối trong $C(K)$.
2. $\mathcal{F}$ bị chặn và đồng liên tục.
3. $\mathcal{F}$ bị chặn từng điểm và đồng liên tục.

Nói riêng, một tập của $C(K)$ compact khi và chỉ khi nó đóng, bị chặn và đồng liên tục.
:::

::: proof
Giả sử có 1. Tập compact $\overline{\mathcal{F}}$ bị chặn (@prop:cpt-closed-bounded), nên $\mathcal{F}$ bị chặn. Cho $\varepsilon > 0$. Tập $\mathcal{F}$ hoàn toàn bị chặn, nên nó có một $\varepsilon/3$-lưới hữu hạn $g_1, \dots, g_m$ trong $C(K)$. Mỗi $g_i$ liên tục đều theo @thm:mcont-heine-cantor, nên có một $\delta > 0$ cho $|g_i(x) - g_i(x')| < \varepsilon/3$ với mọi $i$ mỗi khi $d(x, x') < \delta$. Với $f \in \mathcal{F}$, chọn $i$ sao cho $\lVert f - g_i \rVert_\infty < \varepsilon/3$. Nếu $d(x, x') < \delta$, thì
$$ |f(x) - f(x')| \le |f(x) - g_i(x)| + |g_i(x) - g_i(x')| + |g_i(x') - f(x')| < \varepsilon . $$
Vậy $\mathcal{F}$ đồng liên tục đều, và ta có 2.

Một tập bị chặn của $C(K)$ thì bị chặn từng điểm, nên 2 kéo theo 3.

Giả sử có 3, và cho $(f_n)$ là một dãy trong $\mathcal{F}$. Không gian compact $K$ có một tập trù mật đếm được $D$ (@prop:cpt-separable). Theo @prop:asc-diagonal, áp dụng cho các hạn chế trên $D$, có một dãy con hội tụ tại mỗi điểm của $D$. Dãy con này đồng liên tục, nên nó hội tụ trong $C(K)$ theo @lem:asc-dense-convergence. Theo phần 1 của @prop:asc-relatively-compact, $\mathcal{F}$ compact tương đối.

Với khẳng định cuối, một tập compact thì đóng và compact tương đối. Một tập đóng thỏa 2 thì compact tương đối và bằng bao đóng của nó, nên nó compact.
:::

::: lean thm:asc-arzela-ascoli
:::

Chứng minh của chiều 1 kéo theo 2 cho thấy một tập compact tương đối của $C(K)$ còn đồng liên tục đều. Cùng với @prop:asc-uniform-bound, các điều kiện 2 và 3 tương đương một cách trực tiếp. Định lý và chứng minh của nó vẫn đúng cho các ánh xạ $K \to \mathbb{R}^m$, với chuẩn $\lVert f \rVert_\infty = \max_{x \in K} |f(x)|$ cho một chuẩn $|\cdot|$ trên $\mathbb{R}^m$. Thay đổi duy nhất là @prop:asc-diagonal dùng @prop:cpt-rm-sequential thay cho @thm:bolzano-weierstrass.

::: example ex:asc-compact-sets (Các tập hàm compact)
1. Cho $L, R \ge 0$. Tập các $f \in C[a, b]$ với $|f(a)| \le R$ và $|f(x) - f(x')| \le L|x - x'|$ với mọi $x, x'$ là compact. Nó đồng liên tục theo @prop:asc-lipschitz-family, và bị chặn vì $|f(x)| \le R + L(b - a)$. Nó đóng, vì các giới hạn đều giữ cả hai bất đẳng thức.
2. Tập các $f \in C^1[0, 1]$ với $|f| \le 1$ và $|f'| \le 1$ là compact tương đối, theo phần 1 với $L = R = 1$. Nó không đóng. Các hàm $f_n(x) = \sqrt{(x - \frac12)^2 + n^{-2}}$ thuộc tập này với $n \ge 2$, và chúng hội tụ đều tới $|x - \tfrac12|$, hàm này không có đạo hàm tại $\tfrac12$.
3. Hình cầu đơn vị đóng của $C[0, 1]$ đóng và bị chặn nhưng không đồng liên tục, vì nó chứa các hàm $x^n$ (@ex:asc-equicontinuous). Vậy nó không compact, như @cor:nsp-compact-ball nói.
:::

@fig:asc-opening trong phần mở đầu chương cho thấy cả hai trường hợp. Các hàm $\sin(nx)$ không có $\delta$ chung, và không có dãy con nào hội tụ đều. Các hàm $\sin(x + n)$ có độ dốc nhiều nhất là $1$, nên có một dãy con hội tụ, như định lý nói.

::: pitfall
Định lý cần một không gian compact $K$. Trên $\mathbb{R}$, cho $f$ là một hàm liên tục triệt tiêu bên ngoài $[0, 1]$ và có $f(\tfrac12) = 1$, với độ dốc nhiều nhất là $2$. Các tịnh tiến $f_n(x) = f(x - 2n)$ của nó tạo thành một họ bị chặn và đồng liên tục đều trong không gian $C_b(\mathbb{R})$ của @thm:nsp-ck-banach. Nhưng $\lVert f_n - f_m \rVert_\infty = 1$ với $n \ne m$, nên không có dãy con nào hội tụ đều. Các cái bướu chạy ra vô cùng, và không có tập điểm hữu hạn nào kiểm soát được chúng.
:::

::: check chk:asc-theorem
1. Tập $\{ \sin(x + c) : c \in \mathbb{R} \}$ có compact trong $C[0, 2\pi]$ không?
2. Tập $\{ \sin(cx) : c \in \mathbb{R} \}$ có compact tương đối trong $C[0, 1]$ không?
3. Trong chứng minh của @lem:asc-dense-convergence, việc tập $\{ d_1, \dots, d_m \}$ hữu hạn quan trọng ở chỗ nào?
:::
