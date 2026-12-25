---
title: Nguyên lý Poisson
source: content/D4-probabilistic-method/09-janson/03-jsn-poisson.md
source_hash: "d8f14dc4"
translator: agent
reviewed_by: ""
---

Khi $\Delta$ nhỏ so với $\mu$, bất đẳng thức Janson đặt $\mathbb{P}(X = 0)$ ở gần $e^{-\mu}$. Đó là xác suất của giá trị $0$ theo phân phối Poisson với trung bình $\mu$ (@def:poisson). **Nguyên lý Poisson** là quy tắc nói rằng số các biến cố hiếm và phụ thuộc yếu vào nhau có phân phối gần với phân phối Poisson. Mục này chứng minh quy tắc đó cho toàn bộ phân phối, bằng các tổng của sàng Brun.

## Sàng Brun

Cho $A_1, \dots, A_m$ là các biến cố trong một không gian xác suất, và gọi $X$ là số biến cố trong chúng xảy ra. Với $r \ge 1$, đặt
$$ S_r = \sum_{I \subseteq [m], \; \lvert I \rvert = r} \mathbb{P}\Big( \bigcap_{i \in I} A_i \Big) , $$ {#eq:jsn-sieve-sums}
và đặt $S_0 = 1$. Số các tập gồm $r$ biến cố cùng xảy ra là $\binom{X}{r}$, nên $S_r = \mathbb{E} \binom{X}{r}$.

::: theorem thm:jsn-brun (Sàng Brun) {lean="none: Bonferroni bounds and the Poisson limit; the proof is long"}
1. Với các ký hiệu trên, với mỗi số nguyên $t \ge 0$,
$$ \sum_{j=0}^{2t+1} (-1)^j S_j \le \mathbb{P}(X = 0) \le \sum_{j=0}^{2t} (-1)^j S_j . $$ {#eq:jsn-bonferroni}
2. Cho $\lambda \ge 0$. Với mỗi $n$, gọi $X_n$ là số biến cố xảy ra trong một họ hữu hạn, với các tổng $S_r(n)$. Nếu $S_r(n) \to \lambda^r / r!$ với mọi $r \ge 1$ thì $\mathbb{P}(X_n = k) \to e^{-\lambda} \lambda^k / k!$ với mọi $k \ge 0$.
:::

::: proof
1. Như trong chứng minh của @thm:bonferroni, ta so sánh hai vế tại từng điểm của không gian. Cho $s \ge 0$. Nếu $X = 0$ thì $\sum_{j=0}^{s} (-1)^j \binom{X}{j} = 1$. Nếu $X \ge 1$ thì theo @lem:ie-partial-binomial, tổng này bằng $(-1)^s \binom{X - 1}{s}$. Vậy hiệu $\sum_{j=0}^{s} (-1)^j \binom{X}{j} - \mathbf{1}[X = 0]$ ít nhất bằng $0$ khi $s$ chẵn và không quá $0$ khi $s$ lẻ. Lấy kỳ vọng với $s = 2t$ và với $s = 2t + 1$.
2. Trước hết cho $\lambda > 0$. Vì $X^{\underline{r}} = r! \binom{X}{r}$, ta được $\mathbb{E}[X_n^{\underline{r}}] = r! \, S_r(n) \to \lambda^r$. Mỗi $X_n$ bị chặn, nên có các mômen hữu hạn, và @prop:gnp-factorial-moments cho giới hạn. Bây giờ cho $\lambda = 0$. Khi đó $\mathbb{P}(X_n \ge 1) \le \mathbb{E} X_n = S_1(n) \to 0$. Vậy $\mathbb{P}(X_n = 0) \to 1$, và $\mathbb{P}(X_n = k) \to 0$ với $k \ge 1$.
:::

Phần 1 là @thm:bonferroni phát biểu cho xác suất, và với $t = 0$ cận dưới của nó là cận hợp. Phần 2 chỉ cần các tổng trên các tập biến cố. Mỗi tổng đó là một tổng các xác suất của giao, và ta thường tính được chúng từ phần giao của các tập.

## Các bản sao của một đồ thị cân bằng ngặt

Cho $H$ là một đồ thị có $v$ đỉnh, $e \ge 1$ cạnh và $a_H$ tự đẳng cấu. Như trong Chương 4, $K_n$ chứa $N_H = n^{\underline{v}} / a_H$ bản sao của $H$, và $X_H$ là số bản sao trong $G(n, p)$.

::: theorem thm:jsn-balanced-poisson (Các bản sao tại ngưỡng) {lean="none: rests on thm:jsn-brun"}
Cho $H$ là đồ thị cân bằng ngặt (@def:gnp-balanced), $c > 0$ là một hằng số, $p = c \, n^{-v/e}$, và $\lambda = c^e / a_H$. Khi đó $X_H$ hội tụ theo phân phối tới phân phối Poisson với trung bình $\lambda$.
:::

::: proof
Với một bản sao $F$ của $H$ trong $K_n$, gọi $A_F$ là biến cố mọi cạnh của $F$ đều thuộc $G(n, p)$. Khi đó $X_H$ đếm các biến cố $A_F$. Cố định $r \ge 1$. Theo @thm:jsn-brun, ta chỉ cần chứng minh $S_r \to \lambda^r / r!$. Gọi $S'_r$ là phần của tổng lấy trên các tập gồm $r$ bản sao đôi một không có đỉnh chung, và $S''_r$ là phần lấy trên các tập gồm $r$ bản sao còn lại.

Các bản sao không có đỉnh chung thì không có cạnh chung, nên một tập gồm $r$ bản sao như vậy xảy ra với xác suất $p^{re}$. Số các bộ có thứ tự gồm $r$ bản sao đôi một rời nhau không quá $N_H^r$. Sau $j < r$ bản sao, còn ít nhất $n - rv$ đỉnh tự do, và chúng chứa ít nhất $(n - rv)^{\underline{v}} / a_H$ bản sao. Do đó
$$ \Big( \frac{(n - rv)^{\underline{v}}}{a_H} \Big)^r p^{re} \le r! \, S'_r \le \big( N_H \, p^e \big)^r . $$
Vì $n^v p^e = c^e$ và $(n - rv)^{\underline{v}} / n^v \to 1$, cả hai vế đều dần tới $\lambda^r$.

Bây giờ lấy $r$ bản sao khác nhau $H_1, \dots, H_r$ không đôi một rời nhau về đỉnh, sắp theo một thứ tự trong đó $H_1$ và $H_2$ có chung một đỉnh. Đặt $F_j = H_1 \cup \dots \cup H_j$, và với một đồ thị $F$ có $v_F$ đỉnh và $e_F$ cạnh, đặt $\varphi(F) = v_F - (v/e) \, e_F$. Với $j \ge 2$, gọi $K_j$ là đồ thị con của $H_j$ gồm các đỉnh và các cạnh của nó nằm trong $F_{j-1}$. Thêm $H_j$ vào là thêm $v - v_{K_j}$ đỉnh và $e - e_{K_j}$ cạnh, nên
$$ \varphi(F_j) - \varphi(F_{j-1}) = -v_{K_j} + \frac{v}{e} \, e_{K_j} . $$
Đại lượng này bằng $0$ nếu $v_{K_j} = 0$ hoặc $K_j = H_j$. Trong trường hợp còn lại $e_{K_j} / v_{K_j} < e / v$, vì $H$ cân bằng ngặt, và độ thay đổi là âm. Ngoài ra $\varphi(F_1) = 0$. Đồ thị $K_2$ có ít nhất một đỉnh, và $K_2 \ne H_2$, vì $H_2 \subseteq H_1$ sẽ kéo theo $H_2 = H_1$. Vậy $\varphi(F_r) < 0$.

Cố định một đồ thị $F$, và gọi $b_F$ là số các tập gồm $r$ bản sao của $H$ có hợp là $F$. Có không quá $n^{v_F}$ bản sao của $F$ trong $K_n$. Vậy các tập gồm $r$ bản sao có hợp đẳng cấu với $F$ đóng góp vào $S''_r$ không quá $b_F \, n^{v_F} p^{e_F} = b_F \, c^{e_F} n^{\varphi(F)}$, và đại lượng này dần tới $0$. Hợp của $r$ bản sao có không quá $rv$ đỉnh, nên chỉ có hữu hạn đồ thị $F$ xuất hiện, và $S''_r \to 0$.
:::

Một đồ thị cân bằng ngặt thì liên thông, vì một đồ thị không liên thông luôn có một thành phần dày ít nhất bằng cả đồ thị. Điều này chứng minh phát biểu của @rem:gnp-poisson-copies. Với $K_4$, một đồ thị cân bằng ngặt theo @ex:gnp-balanced-families, giá trị $p = c \, n^{-2/3}$ cho phân phối Poisson với trung bình $c^6/24$. Đó là giới hạn đứng sau đường cong nét đứt của @fig:smm-k4. Với tam giác, $p = c/n$ cho trung bình $c^3/6$, như trong @prop:gnp-cycles-poisson. @fig:jsn-poisson so sánh một phân phối lấy mẫu với giới hạn Poisson của nó.

::: figure fig:jsn-poisson {fig=d4-jsn-poisson width=1}
Số tam giác trong $1000$ mẫu của $G(200, 3/200)$ (hạt giống 7), vẽ bằng các cột, và phân phối Poisson với trung bình $\mu = \binom{200}{3} p^3 = 4.4327$, vẽ bằng các chấm. Giới hạn của $\mu$ là $c^3/6 = 4.5$. Trung bình mẫu là $4.515$, cả hai phân phối đạt đỉnh tại $4$, và khoảng cách biến phân toàn phần (@def:total-variation) bằng $0.040$. Tỉ lệ mẫu không có tam giác là $0.012$, so với $e^{-\mu} = 0.0119$.
:::

## Lại là các đỉnh cô lập

::: proposition prop:jsn-isolated (Các đỉnh cô lập bằng phương pháp sàng) {lean="none: rests on thm:jsn-brun"}
Cho $c$ là một hằng số thực, $p = (\ln n + c)/n$, và gọi $X$ là số đỉnh cô lập của $G(n, p)$. Khi đó $S_r \to e^{-cr} / r!$ với mọi $r \ge 1$, và $X$ hội tụ theo phân phối tới phân phối Poisson với trung bình $e^{-c}$.
:::

::: proof
Gọi $A_u$ là biến cố đỉnh $u$ cô lập. Với một tập $I$ gồm $r$ đỉnh, mọi $A_u$ với $u \in I$ cùng xảy ra khi không cặp nào trong $r(n - r) + \binom{r}{2} = rn - r(r+1)/2$ cặp giao với $I$ là cạnh. Do đó
$$ S_r = \binom{n}{r} (1 - p)^{rn - r(r+1)/2} , $$ {#eq:jsn-isolated-sums}
và đây là @eq:gnp-isolated-moment chia cho $r!$. Vì $\ln(1 - p) = -p + O(p^2)$ và $n p^2 \to 0$, lôgarit của lũy thừa của $1 - p$ bằng $-r \ln n - rc + o(1)$. Ngoài ra $\binom{n}{r} n^{-r} \to 1/r!$. Vậy $S_r \to e^{-cr}/r!$, và phần 2 của @thm:jsn-brun với $\lambda = e^{-c}$ kết thúc chứng minh.
:::

Đây là một chứng minh thứ hai của @thm:gnp-isolated-poisson. Phần 1 của @thm:jsn-brun còn cho các cận với $n$ cố định. Với $n = 1000$ và $c = 0$, @eq:jsn-isolated-sums cho $S_1 = 0.98311$, $S_2 = 0.48612$, $S_3 = 0.16120$, $S_4 = 0.04033$, $S_5 = 0.00812$, $S_6 = 0.00137$ và $S_7 = 0.00020$. Các tổng riêng đến $j = 4, 5, 6, 7$ là $0.38214$, $0.37402$, $0.37539$ và $0.37519$. Vậy $0.3751 \le \mathbb{P}(X = 0) \le 0.3754$, trong khi giới hạn là $e^{-1} = 0.3679$.

::: check chk:jsn-poisson
1. Hãy tìm $S_1$ và $S_2$ cho hai biến cố độc lập có xác suất $1/2$, và kiểm tra @eq:jsn-bonferroni với $t = 0$.
2. Với $c$ nào thì @thm:jsn-balanced-poisson cho trung bình $1$ đối với các bản sao của $C_4$?
3. Tại sao chứng minh của @thm:jsn-balanced-poisson không áp dụng được cho đồ thị của @fig:gnp-density?
:::
