---
title: "Các cận dưới"
source: content/C13-monte-carlo-methods/05-quasi-monte-carlo/05-qmcd-lower.md
source_hash: "d37574a5"
translator: agent
reviewed_by: ""
---

Các điểm Halton đạt $D^*_n = O((\log n)^d/n)$. Một tập khéo hơn có thể đạt $O(1/n)$, như các trung điểm trong một chiều, hay không? Năm 1954, Roth chứng minh rằng không thể [@roth1954]. Trong hai chiều, mọi tập gồm $n$ điểm có $D_2 \ge c \sqrt{\log n}/n$, và vì $D^*_n \ge D_2$ nên $D^*_n$ có cùng cận dưới đó.

## Các hàm Haar trên hình chữ nhật nhị phân

Với một khoảng nhị phân $I = [k 2^{-r}, (k + 1) 2^{-r})$, trong đó $r \ge 0$ và $0 \le k < 2^r$, cho $s_I$ bằng $+1$ trên nửa trái của $I$, bằng $-1$ trên nửa phải, và bằng $0$ ngoài $I$. Một hình chữ nhật nhị phân là $R = I \times J$ với $I$ và $J$ là các khoảng nhị phân, và hàm Haar của nó là

$$ h_R(x_1, x_2) = s_I(x_1) \, s_J(x_2) . $$

Ta dùng các hình chữ nhật có diện tích $2^{-m}$, với một số $m$ cố định. Chúng có các dạng $2^{-r} \times 2^{r-m}$, $r = 0, 1, \dots, m$, và với mỗi $r$, $2^m$ hình chữ nhật dạng $r$ lát kín hình vuông. Các tích vô hướng là tích vô hướng của $L^2([0, 1]^2)$.

::: lemma lem:qmcd-haar (Các hàm Haar của các hình chữ nhật có diện tích $2^{-m}$) {lean="none: not in Mathlib"}
Cho $R$ và $R'$ là các hình chữ nhật nhị phân có diện tích $2^{-m}$, với $R \ne R'$.

1. $\langle h_R, h_{R'} \rangle = 0$ và $\langle h_R, h_R \rangle = 2^{-m}$.
2. $\langle h_R, a_1 a_2 \rangle = 2^{-2m}/16$, trong đó $a_1 a_2$ là hàm $a \mapsto a_1 a_2$.
3. Nếu $g(a) = \alpha(a_1) + \beta(a_2)$ trên $R$ với $\alpha$ và $\beta$ đo được và bị chặn, thì $\langle h_R, g \rangle = 0$.
:::

::: proof
Với 1, viết $\langle h_R, h_{R'} \rangle = \int s_I s_{I'} \cdot \int s_J s_{J'}$. Nếu $R$ và $R'$ có cùng dạng thì chúng rời nhau, nên một thừa số bằng $0$. Nếu không, giả sử $\lvert I' \rvert < \lvert I \rvert$. Hai khoảng nhị phân thì rời nhau hoặc lồng nhau, nên $I'$ rời $I$ hoặc nằm trong một nửa của $I$, nơi $s_I$ là hằng số. Trong cả hai trường hợp, $\int s_I s_{I'} = c \int s_{I'} = 0$ với một hằng số $c$. Ngoài ra $h_R^2$ là hàm chỉ thị của $R$, nên $\langle h_R, h_R \rangle = \lvert R \rvert = 2^{-m}$.

Với 2, cho $I = [\alpha, \alpha + L)$. Khi đó

$$ \int_I t \, s_I(t) \, dt = \int_\alpha^{\alpha + L/2} t \, dt - \int_{\alpha + L/2}^{\alpha + L} t \, dt = -\frac{L^2}{4} , $$

vì tích phân thứ hai lớn hơn tích phân thứ nhất một lượng $(L/2) \cdot (L/2)$. Vậy $\langle h_R, a_1 a_2 \rangle = (\lvert I \rvert^2/4)(\lvert J \rvert^2/4) = \lvert R \rvert^2/16$.

Với 3, $\int_R \alpha(a_1) s_I(a_1) s_J(a_2) \, da = \int_I \alpha s_I \cdot \int_J s_J = 0$, vì $\int_J s_J = 0$. Tương tự, số hạng chứa $\beta$ bằng $0$.
:::

## Định lý Roth trong mặt phẳng

::: theorem thm:qmcd-roth (Cận dưới Roth) {lean="none: not in Mathlib"}
Cho $n \ge 1$, và cho $P$ là một danh sách gồm $n$ điểm trong $[0, 1)^2$. Cho $m$ là số nguyên thỏa mãn $2^{m-1} \le 2n < 2^m$. Khi đó

$$ D_2 \ge \frac{\sqrt{m + 1}}{64 \sqrt{2} \, n} \ge c \, \frac{\sqrt{\log n}}{n} , \qquad c = \frac{1}{64 \sqrt{2 \log 2}} \approx 0.013271 . $$
:::

::: proof
*Kế hoạch.* Với mỗi dạng $r$ có diện tích $2^{-m}$, hơn một nửa trong $2^m$ hình chữ nhật không chứa điểm nào. Trên một hình chữ nhật rỗng, $A([0, a))$ là một hàm của $a_1$ cộng với một hàm của $a_2$, nên hệ số Haar của nó bằng $0$ và chỉ còn số hạng thể tích. Cộng các hàm Haar của các hình chữ nhật rỗng thuộc mọi dạng thành một hàm thử $F$, và áp dụng bất đẳng thức Cauchy-Schwarz cho $\langle \delta, F \rangle$.

*Bước 1.* Vì $2n < 2^m$, ta có $n < 2^{m-1}$. $2^m$ hình chữ nhật dạng $r$ rời nhau, và nhiều nhất $n$ hình trong số đó chứa một điểm. Vậy số $E_r$ các hình chữ nhật rỗng dạng $r$ thỏa mãn $E_r \ge 2^m - n > 2^{m-1}$.

*Bước 2.* Cho $R = I \times J$ rỗng và $a \in R$. Với mỗi điểm $x_i$, số hạng $\mathbb{1}\{x_{i1} < a_1\} \mathbb{1}\{x_{i2} < a_2\}$ của $A([0, a))$ có một trong hai dạng. Nếu $x_{i1} \notin I$ thì $\mathbb{1}\{x_{i1} < a_1\}$ như nhau với mọi $a_1 \in I$, vì $x_{i1}$ nằm bên trái $I$, hoặc tại hay bên phải đầu mút phải của $I$. Khi đó số hạng chỉ là một hàm của $a_2$. Nếu $x_{i1} \in I$ thì $x_{i2} \notin J$, vì $R$ rỗng, và số hạng chỉ là một hàm của $a_1$. Theo phần 3 của @lem:qmcd-haar, $\langle h_R, A([0, \cdot)) \rangle = 0$, và theo phần 2,

$$ \langle \delta, h_R \rangle = -\langle a_1 a_2, h_R \rangle = -\frac{2^{-2m}}{16} . $$

*Bước 3.* Đặt $F = -\sum_R h_R$, với tổng lấy trên mọi hình chữ nhật rỗng $R$ thuộc mọi dạng $r = 0, \dots, m$. Viết $E = \sum_{r=0}^m E_r$. Theo Bước 2, $\langle \delta, F \rangle = E \, 2^{-2m}/16$. Theo phần 1 của @lem:qmcd-haar, các $h_R$ trực giao, nên $\lVert F \rVert^2 = E \, 2^{-m}$. Bất đẳng thức Cauchy-Schwarz cho $\langle \delta, F \rangle \le D_2 \lVert F \rVert$, nên

$$ D_2 \ge \frac{E \, 2^{-2m}/16}{E^{1/2} 2^{-m/2}} = \frac{2^{-3m/2} E^{1/2}}{16} . \tag{1} $$

*Bước 4.* Theo Bước 1, $E \ge (m + 1) 2^{m-1}$. Thay vào (1):

$$ D_2 \ge \frac{2^{-3m/2} \, 2^{(m-1)/2} \sqrt{m + 1}}{16} = \frac{2^{-m} \sqrt{m + 1}}{16 \sqrt{2}} . $$

Vì $2^m \le 4n$, nên $2^{-m} \ge 1/(4n)$, và điều này cho bất đẳng thức thứ nhất. Với bất đẳng thức thứ hai, $2^m > 2n$ cho $m + 1 > \log_2 (4n) \ge \log_2 n = \log n/\log 2$.
:::

@fig:qmcd-haar minh họa Bước 1 với năm điểm. Với $n = 5$, ta có $m = 4$. Trong họ $r = 2$, 16 hình chữ nhật là các hình vuông cạnh $1/4$, và 11 hình trong số đó rỗng. Chương trình tìm được $E_r = 11$ với mỗi dạng trong năm dạng, nên (1) cho $D_2 \ge 2^{-6} \sqrt{55}/16 = 0.00724$. Theo công thức Warnock, giá trị đúng là $D_2 = 0.08114$.

::: figure fig:qmcd-haar {fig=c13-qmcd-haar width=0.85}
Bên trái: năm điểm và 16 hình vuông nhị phân cạnh $1/4$, là họ $r = 2$ với $m = 4$. 11 hình vuông rỗng được tô màu. Bên phải: hàm Haar $h_R$ của một hình vuông rỗng, với dấu $+1$ hoặc $-1$ trên mỗi phần tư.
:::

Hằng số còn xa giá trị thật: với 4096 điểm Halton đầu tiên trong các cơ số 2 và 3, chương trình cho $n D_2 = 1.7472$, trong khi $c \sqrt{\log n} = 0.0383$. Điều định lý cho ta là bậc: $n D_2$ phải tăng không bị chặn, ít nhất như $\sqrt{\log n}$. Trong một chiều, đại lượng này không tăng, vì các trung điểm có $n D^*_n = 1/2$.

## Những điều đã biết trong số chiều cao hơn

Roth chứng minh cận này trong mọi số chiều bằng cùng phương pháp, với các hàm Haar trên các hộp trong $d$ tọa độ; số dạng có thể tích $2^{-m}$ của các hộp đó có bậc $m^{d-1}$. Với mỗi $d \ge 2$, có một số $c_d > 0$ sao cho mọi danh sách gồm $n \ge 2$ điểm trong $[0, 1)^d$ có $n D_2 \ge c_d (\log n)^{(d-1)/2}$ [@roth1954] [@bilyk2008, Theorem 2.2]. Với độ lệch sao trong hai chiều, giá trị thật lớn hơn. Năm 1972, Schmidt chứng minh rằng có một số $c > 0$ sao cho mọi danh sách gồm $n \ge 2$ điểm trong $[0, 1)^2$ có $n D^*_n \ge c \log n$ [@schmidt1972b] [@bilyk2008, Section 2]. Cận này là tốt nhất. Cận cho lưới của @sec:qmcd-nets cho $n D^*_n \le \log_2 n + 1$ với các điểm Hammersley $(\varphi_2(i), i/2^m)$, $n = 2^m$. Với $d \ge 3$, còn một khoảng cách. Các cách dựng cổ điển, chẳng hạn các lưới của @sec:qmcd-nets, có $n D^*_n = O((\log n)^{d-1})$, còn cận Roth chỉ cho $(\log n)^{(d-1)/2}$. Bilyk, Lacey và Vagharshakyan chứng minh một cải tiến so với Roth: với mỗi $d \ge 3$, có $\eta(d) > 0$ sao cho $n D^*_n \ge c_d (\log n)^{(d-1)/2 + \eta(d)}$ [@bilyk2008, Theorem 2.4]. Họ phát biểu giả thuyết rằng $n D^*_n \ge c_d (\log n)^{d/2}$ với mọi tập [@bilyk2008, Conjecture 2.3].

Bậc của $D^*_n$ với $d \ge 3$ còn mở vào ngày 30 tháng 12 năm 2026. Một bản tiền ấn phẩm của N. Wengiel (tháng 11 năm 2026) khẳng định rằng $n D^*_n \ge c (\log n)^{3/2}$ khi $d = 3$, và rằng có những tập có $n D^*_n = O_d((\log n)^{d - 1 - 1/16})$ [@wengiel2026]; vào ngày 30 tháng 12 năm 2026, bản này chưa được bình duyệt. Khẳng định thứ hai, nếu đúng, sẽ chỉ ra rằng bậc cổ điển $(\log n)^{d-1}$ không tối ưu. Ngay cả khi cả hai khẳng định đều đúng, bậc vẫn còn mở khi $d = 3$, vì các số mũ $3/2$ và $2 - 1/16$ khác nhau.

::: check chk:qmcd-lower

1. Với $n = 100$ điểm, chứng minh dùng $m$ nào, và có ít nhất bao nhiêu hình chữ nhật dạng $r$ rỗng?
2. Vì sao hệ số Haar của $A([0, \cdot))$ bằng không trên một hình chữ nhật rỗng, nhưng không như vậy trên một hình chữ nhật chứa một điểm?
3. Phần nào của chứng minh không dùng được trong một chiều, nơi các trung điểm có $D_2 = 1/(\sqrt{12} \, n)$?
:::
