---
title: "Đồ thị con lớn nhất không chứa H của một đồ thị ngẫu nhiên"
source: content/D7-extremal-combinatorics/12-hypergraph-containers/07-hcon-random-turan.md
source_hash: "60a62ea8"
translator: agent
reviewed_by: ""
---

## Câu hỏi

Theo định lý Mantel, đồ thị con lớn nhất không chứa tam giác của $K_n$ có khoảng một nửa số cạnh của $K_n$. Bây giờ ta thay $K_n$ bằng [[binomial-random-graph|đồ thị ngẫu nhiên]] $G(n, p)$ (@def:gnp-model), trong đó mỗi cặp trong $[n]$ là một cạnh với xác suất $p$, độc lập với các cặp khác. Để không còn tam giác nào, ta có vẫn phải xóa khoảng một nửa số cạnh hay không?

Nếu $p$ nhỏ thì không phải như vậy.

::: example ex:hcon-random-triangles (Số tam giác và số cạnh khi $p = n^{-1/2}$)
Giá trị kỳ vọng của số cạnh của $G(n, p)$ là $\binom n2 p$, và giá trị kỳ vọng của số tam giác là $\binom n3 p^3$. Thương của số thứ hai và số thứ nhất là $\frac{n-2}{3} p^2$. Với $p = n^{-1/2}$, hai giá trị kỳ vọng này xấp xỉ $\frac12 n^{3/2}$ và $\frac16 n^{3/2}$. Vậy chúng có cùng cấp.

Với $p = c\, n^{-1/2}$ và $c$ nhỏ, có khoảng $\frac13 c^2$ tam giác ứng với mỗi cạnh. Ta có thể xóa một cạnh của mỗi tam giác mà vẫn giữ lại gần như mọi cạnh. Với $p = c\, n^{-1/2}$ và $c$ lớn, mỗi cạnh nằm trong nhiều tam giác, trung bình khoảng $c^2$. Khi đó không thể dùng cách này.
:::

Với một đồ thị $H$ tổng quát, cùng phép tính này dẫn đến 2-mật độ. Cho $F$ là một đồ thị con của $H$ với $v(F) \ge 3$ và $e(F) \ge 2$. Số bản sao của $F$ trong $G(n, p)$ có cấp $n^{v(F)} p^{e(F)}$, và số cạnh có cấp $n^2 p$. Hai cấp này bằng nhau khi $p = n^{-(v(F)-2)/(e(F)-1)}$. Lũy thừa lớn nhất trong các lũy thừa này ứng với đồ thị con đạt giá trị lớn nhất $m_2(H)$, và đó là $n^{-1/m_2(H)}$. @fig:hcon-random-turan cho thấy trường hợp của tam giác.

::: figure fig:hcon-random-turan {fig=d7-hcon-random-turan width=1}
Tỉ lệ số cạnh của $G(n, p)$ mà một đồ thị con lớn nhất không chứa tam giác giữ lại. Bên trái: các giá trị được tính chính xác cho 200 đồ thị ngẫu nhiên có 12 đỉnh với mỗi $p = 0.1, 0.2, \dots, 0.9$, và cho $K_{12}$ tại $p = 1$. Mỗi điểm là thương của hai tổng số cạnh. Với $K_{12}$, thương này là $\frac{36}{66}$. Bên phải: giới hạn khi $n \to \infty$ nếu $p = n^{-a}$, theo @prop:hcon-sharp và @thm:hcon-random-turan. Khi $a > 1$, với xác suất gần 1, đồ thị không có tam giác nào. Với $\frac12 < a < 1$, số tam giác là ít so với số cạnh. Với $a < \frac12$, chỉ có thể giữ lại một nửa số cạnh.
:::

## Định lý

Định lý sau đây là **định lý Turán cho đồ thị ngẫu nhiên**. D. Conlon và W. T. Gowers [@conlongowers2016] và M. Schacht [@schacht2016] tìm ra định lý này một cách độc lập, bằng các phương pháp khác. Các trường hợp riêng đã được biết trước đó.

::: theorem thm:hcon-random-turan (Conlon và Gowers; Schacht)
Cho $H$ là một đồ thị có một đỉnh bậc ít nhất là 2, và cho $\varepsilon > 0$. Có một hằng số $C$ với tính chất sau. Cho $p = p(n)$ thỏa mãn $C n^{-1/m_2(H)} \le p \le 1$ với mọi $n$ đủ lớn. Khi đó xác suất để mỗi đồ thị con không chứa $H$ của $G(n, p)$ có không quá
$$ (\pi(H) + \varepsilon)\, p \binom n2 $$
cạnh tiến đến 1 khi $n \to \infty$.
:::

Chứng minh lấy hợp trên tất cả các container. Cho $W$ là một container cố định có không quá $\big( \pi(H) + \frac{\varepsilon}{4} \big) \binom n2$ cạnh. Khi đó đồ thị ngẫu nhiên có nhiều hơn $(\pi(H) + \varepsilon) p \binom n2$ cạnh trong $W$ chỉ với xác suất $e^{-c p n^2}$. Nhưng có $n^{C' n^{2 - 1/m}}$ container. Số này quá lớn: trong số mũ có thừa một thừa số $\log n$, nếu $p$ chỉ bằng một hằng số nhân với $n^{-1/m}$. Cách giải quyết là để ý rằng dấu vân tay $S$ cũng phải nằm trong đồ thị ngẫu nhiên. Biến cố này có xác suất $p^{\lvert S \rvert}$. Ta phát biểu bước này cho các tập bất kỳ, vì nó còn được dùng ở những chỗ khác.

::: lemma lem:hcon-union (Tổng theo các dấu vân tay)
Cho $V$ là một tập gồm $N \ge 1$ phần tử. Cho $0 \le \alpha \le 1$, $0 < \varepsilon \le 1$, $0 < p \le 1$ và $\lambda = \varepsilon^3/400$. Cho $\mathcal{I}$ là một họ các tập con của $V$. Giả sử $f$ là một hàm từ các tập con của $V$ đến các tập con của $V$, và mỗi $I \in \mathcal{I}$ có một tập con $S(I)$ thỏa mãn
$$ S(I) \subseteq I \subseteq f(S(I)) , \qquad \lvert S(I) \rvert \le \lambda p N , \qquad \lvert f(S(I)) \rvert \le \Big( \alpha + \frac{\varepsilon}{4} \Big) N . $$
Cho $V_p$ là một tập con ngẫu nhiên của $V$ chứa mỗi phần tử với xác suất $p$, một cách độc lập. Khi đó xác suất để $V_p$ chứa một thành viên $I$ của $\mathcal{I}$ với $\lvert I \rvert \ge (\alpha + \varepsilon) p N$ không vượt quá $\exp \big( {-\frac{\varepsilon^2}{40} p N} \big)$.
:::

::: proof
*Một dấu vân tay.* Cho $S$ là một trong các tập $S(I)$. Giả sử $V_p$ chứa một tập $I \in \mathcal{I}$ với $S(I) = S$ và $\lvert I \rvert \ge (\alpha + \varepsilon) p N$. Khi đó $S \subseteq V_p$. Gọi $X$ là số phần tử của $V_p$ trong $f(S) \setminus S$. Vì $\lambda \le \frac{\varepsilon}{4}$, ta cũng có
$$ X \ge \lvert I \rvert - \lvert S \rvert \ge a , \qquad a = \Big( \alpha + \frac{3 \varepsilon}{4} \Big) p N . $$
Các biến cố $S \subseteq V_p$ và $X \ge a$ độc lập với nhau, vì chúng ứng với các tập phần tử rời nhau. Biến cố thứ nhất có xác suất $p^{\lvert S \rvert}$.

*Biến cố thứ hai.* Biến $X$ là tổng của $M \le \big( \alpha + \frac{\varepsilon}{4} \big) N$ biến độc lập nhận các giá trị 0 và 1 và có kỳ vọng $p$. Với $0 \le t \le 1$, ta có
$$ \mathbb{E}\, e^{tX} = \big( 1 + p (e^t - 1) \big)^M \le \exp \big( p M (e^t - 1) \big) \le \exp \big( p M (t + t^2) \big) . $$
Theo cận Chernoff (@thm:chernoff-bound), ta có $\mathbb{P}(X \ge a) \le e^{-ta}\, \mathbb{E}\, e^{tX}$. Ta lấy $t = \frac{\varepsilon}{5}$. Số mũ, chia cho $pN$, không vượt quá
$$ - t \Big( \alpha + \frac{3\varepsilon}{4} \Big) + (t + t^2) \Big( \alpha + \frac{\varepsilon}{4} \Big) \le - \frac{t \varepsilon}{2} + \frac54 t^2 = - \frac{\varepsilon^2}{10} + \frac{\varepsilon^2}{20} = - \frac{\varepsilon^2}{20} . $$

*Tổng.* Đặt $q = \lambda p N$. Xác suất trong bổ đề không vượt quá tổng của các xác suất này trên mọi tập $S$ có không quá $q$ phần tử, nên nó không vượt quá
$$ e^{-\varepsilon^2 p N / 20} \sum_{s \le q} \binom Ns p^s . $$
Ở đây $\binom Ns p^s \le \frac{(pN)^s}{s!} = \lambda^{-s} \frac{q^s}{s!} \le \lambda^{-q}\, \frac{q^s}{s!}$ với $s \le q$. Vậy tổng này không vượt quá $\lambda^{-q} e^q = \exp \big( \lambda (1 + \log \frac1\lambda)\, p N \big)$. Cuối cùng,
$$ \lambda \Big( 1 + \log \frac1\lambda \Big) = \frac{\varepsilon^2}{400} \Big( \varepsilon (1 + \log 400) + 3 \varepsilon \log \frac1\varepsilon \Big) \le \frac{\varepsilon^2}{400} \Big( 7 + \frac3e \Big) \le \frac{\varepsilon^2}{40} , $$
vì $\log 400 < 6$ và $\varepsilon \log \frac1\varepsilon \le \frac1e$. Vậy xác suất không vượt quá $\exp \big( {-\frac{\varepsilon^2}{20} pN + \frac{\varepsilon^2}{40} pN} \big)$.
:::

::: proof {of=thm:hcon-random-turan}
Ta có thể giả sử $\varepsilon \le 1$. Đặt $m = m_2(H)$ và $N = \binom n2$. Ta dùng @cor:hcon-few-edges với $\frac{\varepsilon}{4}$ thay cho $\varepsilon$. Hệ quả này cho các hằng số $K$ và $n_0$ sao cho khi $n \ge n_0$, mỗi đồ thị $G$ trên $[n]$ không chứa $H$ có một đồ thị con $S$ thỏa mãn
$$ S \subseteq G \subseteq f(S) , \qquad e(S) \le K n^{2 - 1/m} , \qquad e(f(S)) \le \Big( \pi(H) + \frac{\varepsilon}{4} \Big) N . $$
Đặt $C = 1600 K / \varepsilon^3$, và cho $p \ge C n^{-1/m}$. Với $n \ge 2$, ta có $n^2 \le 4N$. Do đó
$$ e(S) \le K n^{2 - 1/m} \le \frac{K}{C}\, p n^2 \le \frac{4K}{C}\, p N = \frac{\varepsilon^3}{400}\, p N . $$
Bây giờ ta dùng @lem:hcon-union. Tập $V$ là tập mọi cặp trong $[n]$, họ $\mathcal{I}$ gồm các tập cạnh của các đồ thị trên $[n]$ không chứa $H$, và $\alpha = \pi(H)$. Tập ngẫu nhiên $V_p$ là tập cạnh của $G(n, p)$. Vậy với xác suất ít nhất là $1 - \exp \big( {-\frac{\varepsilon^2}{40} p N} \big)$, mỗi đồ thị con không chứa $H$ của $G(n, p)$ có ít hơn $(\pi(H) + \varepsilon) p N$ cạnh. Vì $p N \ge \frac{C}{4} n^{2 - 1/m} \ge \frac C4 n$, xác suất này tiến đến 1.
:::

Số $\pi(H)$ trong định lý không thể thay bằng một số nhỏ hơn. Giả sử $\pi(H) > 0$ và $p n^2 \to \infty$. Lấy một đồ thị $W$ trên $[n]$ không chứa $H$ và có $\operatorname{ex}(n, H) \ge \pi(H) \binom n2$ cạnh. Số cạnh của $G(n, p)$ trong $W$ có kỳ vọng $p\, e(W)$, và phương sai của nó không vượt quá kỳ vọng này. Vậy theo @thm:chebyshev-inequality, số cạnh đó ít nhất là $(1 - \varepsilon) p\, e(W)$ với xác suất tiến đến 1. Do đó, nếu $p$ lớn hơn nhiều so với $n^{-1/m_2(H)}$, thì với xác suất gần 1, đồ thị con lớn nhất không chứa $H$ của $G(n, p)$ có $(\pi(H) + o(1))\, p \binom n2$ cạnh.

## Lũy thừa của $n$ là tốt nhất

::: proposition prop:hcon-sharp (Dưới mật độ $n^{-1/m_2(H)}$)
Cho $H$ là một đồ thị có một đỉnh bậc ít nhất là 2, và cho $0 < \varepsilon \le 1$. Đặt $c = \varepsilon^2/16$, và cho $p = p(n)$ thỏa mãn $p \le c\, n^{-1/m_2(H)}$ với mọi $n$ đủ lớn và $p n^2 \to \infty$. Khi đó với mọi $n$ đủ lớn, với xác suất ít nhất là $1 - \varepsilon$, đồ thị ngẫu nhiên $G(n, p)$ có một đồ thị con không chứa $H$ với ít nhất $(1 - \varepsilon)\, p \binom n2$ cạnh.
:::

::: proof
Đặt $m = m_2(H)$, và cho $F$ là một đồ thị con của $H$ có $v \ge 3$ đỉnh và $e = 1 + m(v - 2)$ cạnh. Khi đó $e - 1 = m (v-2) \ge 1$. Gọi $X$ là số bản sao của $F$ trong $G(n, p)$. Đồ thị đầy đủ trên $[n]$ có không quá $n^v$ bản sao của $F$. Do đó
$$ \mathbb{E} X \le n^v p^e = n^2 p \cdot \big( n p^m \big)^{v-2} \le n^2 p \cdot c^{m(v-2)} \le c\, n^2 p , $$
vì $n p^m \le c^m$ và $c \le 1$. Đặt $N = \binom n2 \ge \frac14 n^2$ với $n \ge 2$. Theo bất đẳng thức Markov (@thm:markov-inequality)
$$ \mathbb{P} \Big( X \ge \frac{\varepsilon}{2} p N \Big) \le \frac{2 c\, n^2 p}{\varepsilon p N} \le \frac{8c}{\varepsilon} = \frac{\varepsilon}{2} . $$
Số cạnh của $G(n, p)$ có kỳ vọng $pN$ và phương sai không vượt quá $pN$. Theo @thm:chebyshev-inequality, số cạnh này nhỏ hơn $\big( 1 - \frac{\varepsilon}{2} \big) pN$ với xác suất không vượt quá $\frac{4}{\varepsilon^2 p N}$. Cận này tiến đến 0, nên nó không vượt quá $\frac{\varepsilon}{2}$ khi $n$ đủ lớn.

Nếu cả hai biến cố đều không xảy ra, ta xóa một cạnh của mỗi bản sao của $F$ trong $G(n, p)$. Còn lại ít nhất $(1 - \varepsilon) pN$ cạnh. Đồ thị còn lại không có bản sao nào của $F$. Vì $F$ là một đồ thị con của $H$, đồ thị còn lại không chứa $H$.
:::

Vậy @thm:hcon-random-turan sai với $p = c\, n^{-1/m_2(H)}$ nếu $c$ nhỏ. Thật vậy, $\pi(H) < 1$, nên ta có thể chọn $\varepsilon$ sao cho $1 - \varepsilon > \pi(H) + \varepsilon$. Nếu $p\, n^{1/m_2(H)} \to 0$ và $p n^2 \to \infty$, thì mệnh đề đúng với mỗi $\varepsilon$. Khi đó với xác suất gần 1, đồ thị con lớn nhất không chứa $H$ của $G(n, p)$ có $(1 - o(1))\, p \binom n2$ cạnh.

::: pitfall pit:hcon-threshold (Hai mật độ khác nhau)
Lũy thừa $n^{-1/m_2(H)}$ không phải là ngưỡng để $G(n, p)$ có một bản sao của $H$. Ngưỡng đó phụ thuộc vào thương lớn nhất $e(F)/v(F)$ (@thm:gnp-subgraph-threshold). Với tam giác, ngưỡng đó là $n^{-1}$. Khi $p$ nằm giữa $n^{-1}$ và $n^{-1/2}$, với xác suất gần 1 đồ thị ngẫu nhiên có nhiều tam giác, nhưng số tam giác là ít so với số cạnh.
:::

::: check chk:hcon-random-turan
1. Với $H = K_4$, nếu $p = n^{-a}$ và $n$ lớn, thì @thm:hcon-random-turan đúng với những lũy thừa $n^{-a}$ nào?
2. Trong chứng minh của @lem:hcon-union, ta dùng ở chỗ nào việc $S(I)$ là một tập con của $I$?
3. Đồ thị $H$ là một tam giác cùng với một cạnh treo. Đồ thị con $F$ nào được dùng trong @prop:hcon-sharp?
:::
