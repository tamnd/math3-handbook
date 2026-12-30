---
title: "Lời giải"
source: content/C13-monte-carlo-methods/05-quasi-monte-carlo/solutions.md
source_hash: "b4af1eaf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:qmcd-opening

1. Tập các tâm ô chỉ có $k$ giá trị khác nhau của $x_1$, là các tâm $(2i - 1)/(2k)$, mỗi giá trị xuất hiện $k$ lần. Với xác suất 1, $k^2$ điểm ngẫu nhiên có $k^2$ giá trị khác nhau của $x_1$.
2. $\sigma_5^2 = 0.482828$, nên $\sigma_5 = 0.6949$, và căn sai số bình phương trung bình là $0.6949/\sqrt{2^{14}} = 0.6949/128 = 5.43 \cdot 10^{-3}$.
3. Hệ số là $1.05 \cdot 10^{-2}/2.04 \cdot 10^{-5} = 515$, trong khi $n$ tăng $2^{10} = 1024$ lần. Vì $\log 515/\log 1024 = 0.90$, trên khoảng này sai số thay đổi như $n^{-0.90}$.
:::

::: answer chk:qmcd-discrepancy

1. Theo @prop:qmcd-one-dimension, $x_{(i)} - (2i - 1)/(2n) = -1/(2n)$ với mọi $i$, nên $D^*_n = 1/(2n) + 1/(2n) = 1/n$.
2. Hàm bậc thang $s$ được dựng từ các ô $B_k$, và phần lớn các ô không có đỉnh tại $0$. Cận cho một ô có được khi viết hàm chỉ thị của ô đó thành tổng có dấu của $2^d$ hàm chỉ thị của các hộp $[0, e)$.
3. Với $n = 1$ và $x = 0$, ba số hạng là $3^{-d}$, $-2 \cdot 2^{-d}$ và $1$. Vậy $D_2 = \sqrt{1 - 2^{1-d} + 3^{-d}}$; giá trị này bằng $1/\sqrt{3}$ khi $d = 1$ và dần đến $1$ khi $d$ tăng.
:::

::: answer chk:qmcd-koksma

1. $f$ tăng, nên $V(f) = f(1) - f(0) = e - 1$. Các trung điểm có $D^*_n = 1/(2n)$, và cận là $(e - 1)/(2n)$.
2. $\partial_1 f = \partial_2 f = 1$ và $\partial_1 \partial_2 f = 0$. Vậy $V_{\mathrm{HK}}(f) = 1 + 1 + 0 = 2$.
3. Số hạng của $u = \emptyset$ trong khai triển của $f$ là hằng số $f(1, \dots, 1)$. Trung bình của nó trên các điểm và tích phân của nó đều bằng $f(1, \dots, 1)$, nên nó triệt tiêu trong sai số.
:::

::: answer chk:qmcd-halton

1. $5 = 12_3$, nên $\varphi_3(5) = 2/3 + 1/9 = 7/9$. $12 = 1100_2$, với các chữ số $0, 0, 1, 1$ kể từ chữ số thấp nhất, nên $\varphi_2(12) = 1/8 + 1/16 = 3/16$.
2. Chứng minh cần định lý phần dư Trung Hoa: các điều kiện về $i$ modulo $b_1^{k_1}, \dots, b_d^{k_d}$ phải gộp lại thành một điều kiện modulo tích của chúng. Với các cơ số 2 và 4, điều này không xảy ra. Điểm thứ $i$ có $\varphi_2(i) < 1/2$ khi và chỉ khi $i$ chẵn, và khi đó chữ số đầu tiên trong cơ số 4 của $i$ là 0 hoặc 2. Vậy không có điểm nào nằm trong hộp $[0, \frac{1}{2}) \times [\frac{1}{4}, \frac{1}{2})$ có diện tích $1/8$, và dãy không phân bố đều.
3. Với $n = 2^k$, các điểm là $0, 2^{-k}, \dots, 1 - 2^{-k}$ theo một thứ tự khác, và @prop:qmcd-one-dimension cho $n D^*_n = 1$.
:::

::: answer chk:qmcd-lower

1. $2^7 = 128 \le 200 < 256 = 2^8$, nên $m = 8$. Mỗi dạng có $2^8 = 256$ hình chữ nhật, và ít nhất $256 - 100 = 156$ hình trong số đó rỗng.
2. Trên một hình chữ nhật rỗng, theo Bước 2 của chứng minh @thm:qmcd-roth, số hạng của mỗi điểm là một hàm của một biến, và phần 3 của @lem:qmcd-haar áp dụng được. Nếu $x_i \in R$, số hạng $\mathbb{1}\{x_{i1} < a_1\} \mathbb{1}\{x_{i2} < a_2\}$ có bước nhảy theo cả hai biến bên trong $R$. Ở đó nó không phải là một tổng $\alpha(a_1) + \beta(a_2)$, và nói chung hệ số Haar của nó khác không.
3. Trong một chiều, chỉ có một dạng khoảng có độ dài $2^{-m}$. Tổng trên $m + 1$ dạng, nguồn gốc của thừa số $\sqrt{m + 1}$, chỉ có một số hạng, nên phương pháp chỉ cho $D_2 \ge c/n$.
:::

::: answer chk:qmcd-nets

1. Các dạng là các bộ ba số nguyên $(k_1, k_2, k_3)$ với $k_j \ge 0$ và tổng bằng 3. Có $\binom{5}{2} = 10$ bộ như vậy, và mỗi dạng có $2^3 = 8$ khoảng, nên có 80 khoảng.
2. Đó là các điểm có $16 x_{i1} \in \{0, 1, 2, 3\}$. Theo danh sách trong @sec:qmcd-nets, chúng là $(0, 0)$, $(1, 8)$, $(2, 4)$ và $(3, 12)$, nhân với $1/16$. Các giá trị $16 x_{i2} = 0, 8, 4, 12$ nằm trong các phần tư $0, 2, 1, 3$ của $[0, 16)$, mỗi phần tư một giá trị.
3. Đa thức là $x^2 + x + 1$, nên $e = 2$, $a_1 = 1$, và $m_k = 2 m_{k-1} \oplus 4 m_{k-2} \oplus m_{k-2}$. Với $m_2 = 3$ và $m_3 = 3$, ta có $m_4 = 6 \oplus 12 \oplus 3 = 0110 \oplus 1100 \oplus 0011 = 1001$ trong hệ nhị phân, nên $m_4 = 9$.
:::

::: answer chk:qmcd-lattice

1. Các điểm là $(0, 0)$, $(\frac{1}{5}, \frac{2}{5})$, $(\frac{2}{5}, \frac{4}{5})$, $(\frac{3}{5}, \frac{1}{5})$ và $(\frac{4}{5}, \frac{3}{5})$. Vectơ $h = (-2, 1)$ có $h \cdot z = 0$, và $h = (1, 2)$ có $h \cdot z = 5$; cả hai đều thuộc $L^\perp$.
2. Với $z = (1, 1)$, mọi điểm nằm trên đường chéo $x_1 = x_2$, và $h = (1, -1)$ có $h \cdot z = 0$. Vậy $\cos(2 \pi (x_1 - x_2)) = 1$ tại mọi điểm, và quy tắc cho 1, trong khi tích phân bằng 0.
3. Trong trường hợp $n$ không chia hết $h_s$. Ở đó ánh xạ $y \mapsto -h_s y$ phải là một song ánh của các số dư khác không modulo $n$, để trung bình theo $y$ trở thành trung bình trên mọi $c$ khác không. Điều này cần $h_s$ khả nghịch modulo $n$, và điều đó đúng với mọi $h_s$ như vậy khi $n$ nguyên tố.
:::

::: answer chk:qmcd-randomized

1. $n$ giá trị $f(\{x_i + \Delta\})$ đến từ một phép dịch, nên chúng phụ thuộc nhau, và phương sai mẫu của chúng là một ước lượng của $\operatorname{Var} f(X)$ với một biến $X$ có phân phối đều. Đó là phương sai của Monte Carlo thông thường. Quy tắc có phương sai của phần 2, có thể nhỏ hơn nhiều. Một ước lượng trung thực cần các bản sao độc lập.
2. Mười phép dịch dùng $10 \cdot 1021 = 10210$ giá trị, và lần chạy Monte Carlo cũng dùng $N = 10210$ giá trị.
3. Tính chất lưới phụ thuộc vào vị trí của các điểm so với biên của các khoảng sơ cấp, và một phép dịch đưa các điểm qua các biên đó. Phép xáo trộn Owen biến mỗi khoảng sơ cấp thành một khoảng sơ cấp cùng dạng, như một song ánh giữa các khoảng của mỗi dạng. Vậy số điểm trong mỗi khoảng của mỗi dạng được giữ nguyên.
:::

::: answer chk:qmcd-next

1. Chương trình cho tỉ phần $0.999671$ với các phần có cấp không quá 2, nên tỉ phần của cấp 3 trở lên là $1 - 0.999671 = 3.29 \cdot 10^{-4}$.
2. Tọa độ $j$ của các điểm Halton dùng số nguyên tố thứ $j$ làm cơ số, và các cơ số lớn cho các phép chiếu hai chiều kém, như trong @fig:qmcd-halton-projections. Dàn theo cách dựng từng thành phần chọn mỗi tọa độ mới cho phù hợp với các trọng số.
3. $\sum_j 1/j^2 = \zeta(2) < \infty$, nên điều kiện đúng với $\gamma_j = 1/j^2$. Chuỗi điều hòa $\sum_j 1/j$ phân kỳ, nên điều kiện không đúng với $\gamma_j = 1/j$.
:::

## Bài tập

::: solution exr:qmcd-radical-13
$13 = 1101_2$, với các chữ số $1, 0, 1, 1$ kể từ chữ số thấp nhất. Vậy $\varphi_2(13) = \frac{1}{2} + \frac{0}{4} + \frac{1}{8} + \frac{1}{16} = \frac{11}{16}$. $13 = 111_3$, nên $\varphi_3(13) = \frac{1}{3} + \frac{1}{9} + \frac{1}{27} = \frac{13}{27}$. Tiếp theo, $5/16 = 0.0101_2$, nên các chữ số của $i$ kể từ chữ số thấp nhất là $0, 1, 0, 1$, và $i = 2 + 8 = 10$.
:::

::: solution exr:qmcd-equal-spacing
Các điểm đã theo thứ tự tăng, với $x_{(i)} = c + (i - 1)/n$. Vậy $x_{(i)} - (2i - 1)/(2n) = c - 1/(2n)$ với mọi $i$, và @prop:qmcd-one-dimension cho $D^*_n = \frac{1}{2n} + \lvert c - \frac{1}{2n} \rvert$. Giá trị nhỏ nhất là $1/(2n)$, tại $c = 1/(2n)$: đó là các trung điểm.
:::

::: solution exr:qmcd-koksma-exp
16 điểm đầu tiên là $\varphi_2(0), \dots, \varphi_2(15)$. Chúng là các số $i/16$, $i = 0, \dots, 15$, theo một thứ tự khác, nên theo @exr:qmcd-equal-spacing với $c = 0$, $D^*_{16} = 1/16$. Vì $e^x$ tăng, $V(f) = e - 1$, và cận là $(e - 1)/16 = 0.107393$. Quy tắc là một tổng cấp số nhân:

$$ Q_{16}(f) = \frac{1}{16} \sum_{i=0}^{15} e^{i/16} = \frac{1}{16} \, \frac{e - 1}{e^{1/16} - 1} = 1.665145 . $$

Vậy sai số là $1.665145 - 1.718282 = -0.053137$, và cận lớn hơn sai số $2.02$ lần.
:::

::: solution exr:qmcd-fibonacci-13
Các cặp $(k, 8k \bmod 13)$ là $(0, 0)$, $(1, 8)$, $(2, 3)$, $(3, 11)$, $(4, 6)$, $(5, 1)$, $(6, 9)$, $(7, 4)$, $(8, 12)$, $(9, 7)$, $(10, 2)$, $(11, 10)$ và $(12, 5)$. Điểm là cặp chia cho 13.

$L^\perp$ là tập các $h$ có $h_1 + 8 h_2 \equiv 0 \pmod{13}$. Nếu $h_2 = 0$ hoặc $h_1 = 0$ thì 13 chia hết thành phần còn lại, và tích ít nhất bằng 13. Với $h_2 = \pm 1$, ta cần $h_1 \equiv \pm 5$; với $h_2 = \pm 2$, ta cần $h_1 \equiv \mp 3$; với $h_2 = \pm 3$, ta cần $h_1 \equiv \pm 2$; và với $h_2 = \pm 4$, ta cần $h_1 \equiv \mp 6$. Các tích ít nhất bằng 5, 6, 6 và 24. Các $\lvert h_2 \rvert$ lớn hơn cho các tích ít nhất bằng 5. Vậy tích nhỏ nhất là 5, tại $h = \pm(5, 1)$ và $h = \pm(1, -5)$.

Với $\alpha = 1$, $\gamma_1 = \gamma_2 = 1$ và $\omega(x) = 12 \zeta(2) (x^2 - x + \frac{1}{6})$, (1) của @sec:qmcd-lattice trở thành

$$ e_{13}^2(z) = -1 + \frac{1}{13} \sum_{k=0}^{12} \big( 1 + \omega(k/13) \big) \big( 1 + \omega(\{8k/13\}) \big) . $$

Chương trình cho $e_{13}^2(z) = 0.475864$.
:::

::: solution exr:qmcd-lower-half
Cho $y_i = x_{i1}$ là các tọa độ thứ nhất. Với $a = (t, 1, \dots, 1)$ và $t \in [0, 1]$, hộp $[0, a)$ là $[0, t) \times [0, 1)^{d-1}$. Nó chứa các điểm có $y_i < t$, và thể tích của nó là $t$. Vậy $\delta(a)$ là độ lệch địa phương tại $t$ của các điểm $y_i$ trong $[0, 1)$. Do đó $D^*_n$ của các điểm $x_i$ không nhỏ hơn $D^*_n$ của các điểm $y_i$. Theo @prop:qmcd-one-dimension, giá trị sau không nhỏ hơn $1/(2n)$.
:::

::: solution exr:qmcd-warnock-one-dim
Viết $y_i = x_{(i)}$. Trong tổng kép, $y_i$ là số lớn hơn trong cặp $(y_i, y_k)$ với $k < i$, tính cả hai thứ tự của cặp, và với $k = i$: tổng cộng $2i - 1$ cặp. Vậy

$$ \frac{1}{n^2} \sum_{i, k} \big( 1 - \max(y_i, y_k) \big) = 1 - \frac{1}{n^2} \sum_{i=1}^n (2i - 1) y_i . $$

Với số hạng giữa $-\frac{1}{n} \sum_i (1 - y_i^2) = -1 + \frac{1}{n} \sum_i y_i^2$, công thức của @prop:qmcd-l2-formula cho

$$ D_2^2 = \frac{1}{3} + \frac{1}{n} \sum_{i=1}^n \Big( y_i^2 - \frac{(2i - 1) y_i}{n} \Big) = \frac{1}{3} + \frac{1}{n} \sum_{i=1}^n \Big( y_i - \frac{2i - 1}{2n} \Big)^2 - \frac{1}{4 n^3} \sum_{i=1}^n (2i - 1)^2 . $$

Vì $\sum_{i=1}^n (2i - 1)^2 = n (4n^2 - 1)/3$, số hạng cuối bằng $-\frac{1}{3} + \frac{1}{12 n^2}$, và điều này cho công thức. Tổng các bình phương bằng $0$ khi và chỉ khi $y_i = (2i - 1)/(2n)$ với mọi $i$. Vậy các trung điểm là tập tốt nhất duy nhất, và $D_2 = 1/(\sqrt{12} \, n)$.
:::

::: solution exr:qmcd-hk-variation
Với $f = x_1 x_2$: trên mặt $x_2 = 1$, $\partial_1 f(x_1; 1) = x_2 = 1$, với tích phân bằng 1. Tương tự, số hạng của $u = \{2\}$ bằng 1. Cuối cùng, $\partial_1 \partial_2 f = 1$, với tích phân bằng 1. Vậy $V_{\mathrm{HK}}(f) = 3$.

Với $g$, lấy $k$ ô vuông có đỉnh dưới bên trái $(a_1, a_2) = (i/k, (k - 1 - i)/k)$, $i = 0, \dots, k - 1$. Chúng nằm dọc theo đường thẳng $x_1 + x_2 = 1$, với $a_1 + a_2 = 1 - \frac{1}{k}$. Tại bốn đỉnh, $x_1 + x_2$ nhận các giá trị $1 + \frac{1}{k}$, $1$, $1$ và $1 - \frac{1}{k}$. Vậy $g$ nhận các giá trị $0, 1, 1, 1$, và số hạng của ô vuông là $\lvert 0 - 1 - 1 + 1 \rvert = 1$. Tổng trên cả $k^2$ ô vuông không nhỏ hơn $k$. Vì $k$ tùy ý, biến phân Vitali là vô hạn, và $V_{\mathrm{HK}}(g)$ cũng vậy.
:::

::: solution exr:qmcd-vdc-sequence
Cố định $m \ge 0$ và $l \ge 0$. Một chỉ số của khối là $i = l b^m + r$ với $0 \le r < b^m$. $m$ chữ số thấp nhất của $i$ là các chữ số $a_0, \dots, a_{m-1}$ của $r$, và các chữ số cao hơn là các chữ số của $l$. Vậy

$$ \varphi_b(i) = \varphi_b(r) + b^{-m} \varphi_b(l) , \qquad \varphi_b(r) = \sum_{k < m} a_k b^{-k-1} = c_r b^{-m} , \quad c_r = \sum_{k < m} a_k b^{m-1-k} . $$

Vì $0 \le \varphi_b(l) < 1$, điểm $\varphi_b(i)$ nằm trong $[c_r b^{-m}, (c_r + 1) b^{-m})$. Ánh xạ $r \mapsto c_r$ đảo ngược $m$ chữ số, nên nó là một song ánh của $\{0, \dots, b^m - 1\}$. Do đó mỗi khoảng sơ cấp có độ dài $b^{-m}$ chứa đúng một điểm của khối. Khi $d = 1$, đó là tất cả các khoảng sơ cấp có thể tích $b^{-m}$, nên khối là một lưới $(0, m, 1)$.
:::

::: solution exr:qmcd-dual-lattice
Nếu $h \cdot z \equiv 0$ và $h' \cdot z \equiv 0$ thì $(h - h') \cdot z \equiv 0$, và $0 \in L^\perp$. Vậy $L^\perp$ là một nhóm con. Với $g \in \mathbb{Z}^d$, $(n g) \cdot z = n (g \cdot z) \equiv 0$, nên $n \mathbb{Z}^d \subseteq L^\perp$. Bây giờ cố định $h_2, \dots, h_d$ trong $\{0, \dots, n - 1\}$. Điều kiện là $h_1 z_1 \equiv -(h_2 z_2 + \dots + h_d z_d) \pmod{n}$. Vì $z_1$ khả nghịch modulo $n$, điều kiện này có đúng một nghiệm $h_1 \in \{0, \dots, n - 1\}$. Vậy có $n^{d-1}$ điểm.
:::

::: solution exr:qmcd-shift-structure
1. Xuyến $[0, 1)^d$ là một nhóm với phép cộng modulo 1. Vì $\{kz/n\} + \{k'z/n\} = \{(k + k')z/n\}$ modulo 1, và có thể lấy $(k + k')$ modulo $n$, nên $P$ là một nhóm con có $n$ phần tử. $P + \Delta$ là tập $\{p + \Delta : p \in P\}$ modulo 1, một lớp kề của $P$.
2. Chuỗi $\sum_h \hat{f}(h) e^{2 \pi i h \cdot y}$ tuần hoàn chu kỳ 1 theo mỗi tọa độ và bằng $f$ trên $[0, 1]^d$. Vậy $g(x) = f(\{x + \Delta\})$ bằng $\sum_h \hat{f}(h) e^{2 \pi i h \cdot \Delta} e^{2 \pi i h \cdot x}$, với $\hat{g}(h) = \hat{f}(h) e^{2 \pi i h \cdot \Delta}$ và $\sum_h \lvert \hat{g}(h) \rvert < \infty$. Ngoài ra $\pi(g) = \hat{g}(0) = \hat{f}(0) = \pi(f)$. Áp dụng @prop:qmcd-lattice-error cho $g$, ta có sai số $\sum_{h \in L^\perp \setminus \{0\}} \hat{f}(h) e^{2 \pi i h \cdot \Delta}$.
3. Theo @prop:qmcd-one-dimension, tập $\{0, \frac{1}{2}\}$ có $D^*_2 = \frac{1}{4} + \max(\frac{1}{4}, \frac{1}{4}) = \frac{1}{2}$. Ảnh của nó qua phép dịch là $\{\frac{1}{4}, \frac{3}{4}\}$, tức là tập các trung điểm, với $D^*_2 = \frac{1}{4}$.
:::

::: solution exr:qmcd-cbc-1021
Chương trình cho

$$ z = (1, 374, 428, 453, 240, 251, 311, 183, 149, 42, 487, 206, 357, 393, 286, 467, 76, 69, 347, 158) . $$

Nó cho $e_n^2(z) = 3.9959 \cdot 10^{-3}$, nên $e_n(z) = 6.3213 \cdot 10^{-2}$. Tại $\lambda = 1$, cận của @thm:qmcd-cbc là $(\prod_{j \le 20} (1 + 2 \zeta(2)/j^2) - 1)/1020 = 2.0884 \cdot 10^{-2}$, nên $e_n \le 0.14451$. Cả 100 vectơ ngẫu nhiên có $z_1 = 1$, rút với hạt giống (2026, 20), đều có $e_n$ lớn hơn. Cận xấp xỉ năm lần $e_n^2$: nó là cận cho trung bình trên các cách chọn $z_s$, còn cách dựng lấy cách chọn tốt nhất.
:::

::: solution exr:qmcd-halton-one-dim
Cho $n = \sum_{k=0}^K a_k b^k$. Cắt các chỉ số $0, \dots, n - 1$ thành các khối liên tiếp: trước hết là $a_K$ khối có độ dài $b^K$, rồi $a_{K-1}$ khối có độ dài $b^{K-1}$, và cứ thế cho đến $a_0$ khối có độ dài 1. Mỗi khối có độ dài $b^k$ bắt đầu tại một bội của $b^k$, vì mọi độ dài trước đó đều là bội của $b^k$. Vậy nó là một khối $l b^k, \dots, (l + 1) b^k - 1$, và theo @exr:qmcd-vdc-sequence, nó là một lưới $(0, k, 1)$. Có $s_b(n)$ khối.

Cho $N = b^k$, cho $B$ là một lưới $(0, k, 1)$ và $a \in [0, 1]$. Viết $Na = q + \theta$ với $q$ nguyên và $0 \le \theta < 1$. Các khoảng $[c/N, (c + 1)/N)$ với $c < q$ nằm trong $[0, a)$ và chứa $q$ điểm. Khoảng với $c = q$ chứa thêm một điểm, có thể nằm hoặc không nằm trong $[0, a)$; nếu $\theta = 0$ thì điểm đó nằm ngoài $[0, a)$. Vậy $A_B([0, a)) - Na$ bằng $-\theta$ hoặc $1 - \theta$ khi $\theta > 0$, và bằng $0$ khi $\theta = 0$. Giá trị tuyệt đối của nó không quá 1.

Cộng trên các khối: $\lvert A([0, a)) - na \rvert \le \sum_B \lvert A_B([0, a)) - \lvert B \rvert a \rvert \le s_b(n)$. Vậy $n D^*_n \le s_b(n)$. Với $n = b^k$, các điểm là $0, b^{-k}, \dots, 1 - b^{-k}$ theo một thứ tự khác, và @exr:qmcd-equal-spacing với $c = 0$ cho $n D^*_n = 1 = s_b(n)$. Vì $s_b(n) \le (b - 1)(\log n/\log b + 1)$, cận này tốt hơn @prop:qmcd-van-der-corput.
:::

::: solution exr:qmcd-roth-two
$2^2 = 4 \le 2n = 4 < 8$, nên $m = 3$. Bốn dạng $r = 0, 1, 2, 3$ có các hình chữ nhật với các cạnh $2^{-r}$ và $2^{-(3-r)}$, mỗi dạng tám hình. Hai điểm nằm trong hai hình chữ nhật khác nhau của mỗi dạng, vì các tọa độ của chúng chênh nhau $\frac{1}{2}$. Vậy $E_r = 6$ và $E = 24$, và (1) cho

$$ D_2 \ge \frac{2^{-9/2} \sqrt{24}}{16} = 0.01353 . $$

Bản thân định lý cho $\sqrt{4}/(64 \sqrt{2} \cdot 2) = 0.01105$, và $c \sqrt{\log 2}/2 = 0.00552$. Với công thức Warnock: mỗi điểm có $\frac{1 - x_1^2}{2} \cdot \frac{1 - x_2^2}{2} = \frac{15}{32} \cdot \frac{7}{32} = \frac{105}{1024}$. Các số hạng $i = k$ của tổng kép là $\frac{3}{4} \cdot \frac{1}{4} = \frac{3}{16}$, và hai số hạng $i \ne k$ là $\frac{1}{4} \cdot \frac{1}{4} = \frac{1}{16}$. Vậy

$$ D_2^2 = \frac{1}{9} - \frac{210}{1024} + \frac{1}{4} \cdot \frac{8}{16} = 0.031033 , \qquad D_2 = 0.17616 . $$

Cận (1) nhỏ hơn giá trị thật 13 lần.
:::

::: solution exr:qmcd-schmidt-sequence
1. Lấy $a, \beta \in [0, 1]$. Điểm $(x_i, i/N)$ nằm trong $[0, a) \times [0, \beta)$ khi $x_i < a$ và $i < N\beta$. Đặt $n = \lceil N\beta \rceil$, là số các $i < N$ có $i < N\beta$; khi đó $0 \le n - N\beta < 1$ và $n \le N$. Số đếm là $A_n([0, a))$, số đếm trong $n$ số hạng đầu tiên của dãy. Vậy

$$ \lvert A_n([0, a)) - N a \beta \rvert \le \lvert A_n([0, a)) - n a \rvert + a \lvert n - N\beta \rvert \le n D^*_n + 1 , $$

với $n D^*_n = 0$ khi $n = 0$. Lấy cận trên đúng theo $a$ và $\beta$.

2. Định lý Schmidt cho $N D^*_N(P_N) \ge c \log N$ với $N \ge 2$. Cùng với phần 1, $\max_{n \le N} n D^*_n \ge c \log N - 1$. Giả sử $n D^*_n < c \log n - 1$ với mọi $n > n_0$, và đặt $M = \max_{n \le n_0} n D^*_n$. Lấy $N$ có $c \log N - 1 > M$. Giá trị lớn nhất trên $n \le N$ không nhỏ hơn $c \log N - 1$, nên nó đạt tại một $n > n_0$ nào đó. Tại đó $n D^*_n < c \log n - 1 \le c \log N - 1$, mâu thuẫn.
:::

::: solution exr:qmcd-lean-radical-inverse
Hai bổ đề làm phần việc chính. Thứ nhất, một danh sách các chữ số nhỏ hơn $b$ có giá trị nằm trong $[0, 1)$, theo quy nạp trên danh sách: $(a + r)/b < 1$ khi $a \le b - 1$ và $r < 1$. Thứ hai, $\varphi_b(n) = ((n \bmod b) + \varphi_b(\lfloor n/b \rfloor))/b$, suy ra từ `Nat.digits_def'`. Với tính đơn ánh, dùng quy nạp mạnh theo $i + j$. Nếu $\varphi_b(i) = \varphi_b(j)$ thì phần nguyên của $b \varphi_b(i)$ và của $b \varphi_b(j)$ bằng nhau, nên $i \bmod b = j \bmod b$. Phần còn lại cho $\varphi_b(\lfloor i/b \rfloor) = \varphi_b(\lfloor j/b \rfloor)$, và $\lfloor i/b \rfloor + \lfloor j/b \rfloor < i + j$.

```lean
import Mathlib

noncomputable def radInvList (b : ℕ) : List ℕ → ℝ
  | [] => 0
  | a :: l => ((a : ℝ) + radInvList b l) / b

noncomputable def radInv (b i : ℕ) : ℝ := radInvList b (Nat.digits b i)

theorem radInvList_mem (b : ℕ) (hb : 2 ≤ b) :
    ∀ l : List ℕ, (∀ a ∈ l, a < b) → radInvList b l ∈ Set.Ico (0 : ℝ) 1
  | [], _ => by simp [radInvList]
  | a :: l, h => by
    have ha : a < b := h a (by simp)
    obtain ⟨h0, h1⟩ := radInvList_mem b hb l (fun x hx => h x (by simp [hx]))
    have hb0 : (0 : ℝ) < b := by exact_mod_cast (by omega : 0 < b)
    have ha' : (a : ℝ) + 1 ≤ b := by exact_mod_cast ha
    rw [radInvList]
    refine ⟨div_nonneg (add_nonneg (Nat.cast_nonneg a) h0) hb0.le, ?_⟩
    rw [div_lt_one hb0]
    linarith

theorem radInv_mem (b i : ℕ) (hb : 2 ≤ b) : radInv b i ∈ Set.Ico (0 : ℝ) 1 :=
  radInvList_mem b hb _ (fun _ hd => Nat.digits_lt_base (by omega) hd)

theorem radInv_step (b n : ℕ) (hb : 2 ≤ b) :
    radInv b n = (((n % b : ℕ) : ℝ) + radInv b (n / b)) / b := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp [radInv, radInvList]
  · simp only [radInv, Nat.digits_def' (by omega : 1 < b) hn, radInvList]

theorem radInv_injective (b : ℕ) (hb : 2 ≤ b) : Function.Injective (radInv b) := by
  have key : ∀ s i j : ℕ, i + j = s → radInv b i = radInv b j → i = j := by
    intro s
    induction s using Nat.strong_induction_on with
    | _ s ih =>
      intro i j hs hij
      rcases Nat.eq_zero_or_pos s with hs0 | hpos
      · omega
      have hb0 : (0 : ℝ) < b := by exact_mod_cast (by omega : 0 < b)
      rw [radInv_step b i hb, radInv_step b j hb, div_left_inj₀ hb0.ne'] at hij
      obtain ⟨hi0, hi1⟩ := radInv_mem b (i / b) hb
      obtain ⟨hj0, hj1⟩ := radInv_mem b (j / b) hb
      have hm : i % b = j % b := by
        have h3 : ((i % b : ℕ) : ℝ) < ((j % b : ℕ) : ℝ) + 1 := by linarith
        have h4 : ((j % b : ℕ) : ℝ) < ((i % b : ℕ) : ℝ) + 1 := by linarith
        have h5 : i % b < j % b + 1 := by exact_mod_cast h3
        have h6 : j % b < i % b + 1 := by exact_mod_cast h4
        omega
      have hr : radInv b (i / b) = radInv b (j / b) := by
        rw [hm] at hij
        linarith
      have hlt : i / b + j / b < s := by
        have hi := Nat.div_le_self i b
        have hj := Nat.div_le_self j b
        rcases Nat.eq_zero_or_pos i with hi0' | hi0'
        · have := Nat.div_lt_self (by omega : 0 < j) (by omega : 1 < b)
          omega
        · have := Nat.div_lt_self hi0' (by omega : 1 < b)
          omega
      have hq : i / b = j / b := ih _ hlt (i / b) (j / b) rfl hr
      calc i = b * (i / b) + i % b := (Nat.div_add_mod i b).symm
        _ = b * (j / b) + j % b := by rw [hq, hm]
        _ = j := Nat.div_add_mod j b
  exact fun i j h => key _ i j rfl h
```
:::
