---
title: "Van der Corput và Halton"
source: content/C13-monte-carlo-methods/05-quasi-monte-carlo/04-qmcd-halton.md
source_hash: "0d96ea0f"
translator: agent
reviewed_by: ""
---

Dãy đầu tiên có độ lệch bậc $(\log n)/n$ đến từ một mẹo với các chữ số: viết $i$ trong cơ số $b$, rồi viết các chữ số của nó theo thứ tự ngược lại ở sau dấu chấm. Khi đó mỗi điểm mới rơi vào khoảng trống lớn nhất mà các điểm trước để lại.

::: definition def:qmcd-radical-inverse (Nghịch đảo cơ số) {lean="none: defined in the Lean exercise of this chapter from Nat.digits; not in Mathlib"}
Cho $b \ge 2$, và cho $i = \sum_{k \ge 0} a_k b^k$ với các chữ số $a_k \in \{0, \dots, b - 1\}$, trong đó chỉ có hữu hạn chữ số khác không. *Nghịch đảo cơ số* của $i$ trong cơ số $b$ là

$$ \varphi_b(i) = \sum_{k \ge 0} a_k b^{-k-1} . $$
:::

Ví dụ, $6 = 110_2$, nên $\varphi_2(6) = 0.011_2 = 3/8$. Tổng này hữu hạn, và nó không quá $\sum_k (b - 1) b^{-k-1} < 1$, nên $\varphi_b(i) \in [0, 1)$. Các số $i$ khác nhau có các dãy chữ số khác nhau, nên $\varphi_b$ là đơn ánh; @exr:qmcd-lean-radical-inverse chứng minh cả hai điều này trong Lean.

::: definition def:qmcd-van-der-corput (Dãy van der Corput) {lean="none: not in Mathlib"}
Ta gọi dãy $x_i = \varphi_b(i)$, $i = 0, 1, 2, \dots$, là **dãy van der Corput** cơ số $b$.
:::

::: definition def:qmcd-halton (Dãy Halton) {lean="none: not in Mathlib"}
Cho $b_1, \dots, b_d \ge 2$ đôi một nguyên tố cùng nhau. Ta gọi dãy $x_i = (\varphi_{b_1}(i), \dots, \varphi_{b_d}(i))$, $i = 0, 1, 2, \dots$, là **dãy Halton** với các cơ số này. Cách chọn thường dùng là $d$ số nguyên tố đầu tiên.
:::

## Các điểm đầu tiên

Trong cơ số 2, tám điểm đầu tiên là

$$ 0, \ \tfrac{1}{2}, \ \tfrac{1}{4}, \ \tfrac{3}{4}, \ \tfrac{1}{8}, \ \tfrac{5}{8}, \ \tfrac{3}{8}, \ \tfrac{7}{8} . $$

Theo thứ tự tăng, chúng là $(i - 1)/8$ với $i = 1, \dots, 8$, và mỗi điểm nằm dưới trung điểm $(2i - 1)/16$ một khoảng $1/16$. Theo @prop:qmcd-one-dimension, $D^*_8 = 1/16 + 1/16 = 1/8$. Tổng quát, tại $n = 2^k$, các điểm là các bội của $2^{-k}$, và $n D^*_n = 1$. Giữa các lũy thừa của 2, giá trị này tăng một chút: chương trình cho $n D^*_n = 1.5$, $1.75$, $1.5$ và $1.75$ với $n = 3, 5, 6, 7$. Kết quả tiếp theo chặn giá trị này.

12 điểm Halton với các cơ số 2 và 3 là các điểm của @fig:qmcd-local-discrepancy:

$$ \begin{aligned} & (0, 0), \ (\tfrac{1}{2}, \tfrac{1}{3}), \ (\tfrac{1}{4}, \tfrac{2}{3}), \ (\tfrac{3}{4}, \tfrac{1}{9}), \ (\tfrac{1}{8}, \tfrac{4}{9}), \ (\tfrac{5}{8}, \tfrac{7}{9}), \\ & (\tfrac{3}{8}, \tfrac{2}{9}), \ (\tfrac{7}{8}, \tfrac{5}{9}), \ (\tfrac{1}{16}, \tfrac{8}{9}), \ (\tfrac{9}{16}, \tfrac{1}{27}), \ (\tfrac{5}{16}, \tfrac{10}{27}), \ (\tfrac{13}{16}, \tfrac{19}{27}) . \end{aligned} $$

## Cận trong một chiều

Chứng minh dựa vào một sự kiện về các chữ số. Các điểm rơi vào một khoảng có độ dài $b^{-k}$ với các đầu mút thuộc $b^{-k} \mathbb{Z}$ có chỉ số thuộc một lớp thặng dư modulo $b^k$.

::: proposition prop:qmcd-van-der-corput (Độ lệch của dãy van der Corput) {lean="none: not in Mathlib"}
Với $n \ge 1$ điểm đầu tiên của dãy van der Corput cơ số $b$,

$$ n D^*_n \le 1 + (b - 1) \Big( \frac{\log n}{\log b} + 1 \Big) . $$

Vậy $D^*_n \le \big( b + \frac{b-1}{\log b} \big) \frac{\log n}{n}$ với $n \ge 3$.
:::

::: proof
*Bước 1.* Với $k \ge 0$ và $0 \le c < b^k$, ta gọi $E = [c b^{-k}, (c + 1) b^{-k})$ là một khoảng sơ cấp mức $k$. Ta chỉ ra rằng $\varphi_b(i) \in E$ khi và chỉ khi $i \equiv r \pmod{b^k}$, với một số $r$ chỉ phụ thuộc vào $E$. Viết $i = \sum_l a_l b^l$. Khi đó

$$ \varphi_b(i) = \sum_{l < k} a_l b^{-l-1} + b^{-k} \varphi_b(\lfloor i/b^k \rfloor) , $$

và số hạng cuối nằm trong $[0, b^{-k})$. Vậy $\lfloor b^k \varphi_b(i) \rfloor = \sum_{l < k} a_l b^{k-1-l}$. Số này chỉ phụ thuộc vào $i \bmod b^k = \sum_{l < k} a_l b^l$, và nó chính là số dư đó với $k$ chữ số viết theo thứ tự ngược lại. Phép đảo ngược là một song ánh của $\{0, \dots, b^k - 1\}$, nên $\varphi_b(i) \in E$ khi và chỉ khi $i \bmod b^k$ bằng số đảo ngược $r$ của $c$. Trong các số $0, \dots, n - 1$, một lớp thặng dư modulo $M$ có $\lfloor n/M \rfloor$ hoặc $\lceil n/M \rceil$ phần tử. Vậy số điểm trong $E$ chênh lệch với $n \lambda(E) = n b^{-k}$ ít hơn $1$.

*Bước 2.* Đặt $m = \max(1, \lceil \log n/\log b \rceil)$, khi đó $b^m \ge n$, và $m < \log n/\log b + 1$ hoặc $m = 1$. Một số $v \in [0, 1)$ có $b^m v \in \mathbb{Z}$ thì có $m$ chữ số $v = \sum_{k=1}^m v_k b^{-k}$, và $[0, v)$ là hợp rời của $v_k$ khoảng sơ cấp mức $k$ với $k = 1, \dots, m$, tổng cộng nhiều nhất $(b - 1) m$ khoảng. Với $v = 1$, $[0, 1)$ là một khoảng mức $0$. Theo Bước 1, $\lvert A([0, v)) - nv \rvert \le (b - 1) m$ với mọi $v$ như vậy.

*Bước 3.* Cho $u \in [0, 1]$, $v = \lfloor b^m u \rfloor b^{-m}$ và $w = \min(1, v + b^{-m})$. Khi đó $[0, v) \subseteq [0, u) \subseteq [0, w)$ và $w - v \le b^{-m} \le 1/n$. Bước 2 áp dụng được cho $v$ và cho $w$, nên

$$ A([0, u)) \ge A([0, v)) \ge nv - (b - 1) m \ge nu - 1 - (b - 1) m , $$

và tương tự $A([0, u)) \le nw + (b - 1)m \le nu + 1 + (b - 1) m$. Vậy $n \lvert \delta(u) \rvert \le 1 + (b - 1) m$, và cận của $m$ cho khẳng định thứ nhất. Với $n \ge 3$, $\log n \ge 1$, nên $1 + (b - 1) \le b \log n$, và điều này cho khẳng định thứ hai.
:::

Ví dụ, tại $n = 10^4$, $n D^*_n = 3.420$, trong khi cận là $15.29$. Hằng số không phải là tốt nhất, nhưng điều quan trọng ở đây là bậc $(\log n)/n$. @exr:qmcd-halton-one-dim chứng minh cận tốt hơn $n D^*_n \le s_b(n)$, với $s_b(n)$ là tổng các chữ số của $n$ trong cơ số $b$.

## Các điểm Halton

Trong $d$ chiều, cùng chứng minh đó dùng được theo từng tọa độ. Điểm mới là: một hộp tạo từ các khoảng sơ cấp trong các cơ số khác nhau vẫn chỉ chứa các điểm có chỉ số thuộc một lớp thặng dư, vì các cơ số nguyên tố cùng nhau.

::: theorem thm:qmcd-halton-bound (Độ lệch của dãy Halton) {lean="none: not in Mathlib"}
Với $n \ge 1$ điểm đầu tiên của dãy Halton có các cơ số $b_1, \dots, b_d$ đôi một nguyên tố cùng nhau,

$$ n D^*_n \le d + \prod_{j=1}^d (b_j - 1) \Big( \frac{\log n}{\log b_j} + 1 \Big) . $$
:::

::: proof
*Kế hoạch.* Với một hộp $[0, u)$, xấp xỉ mỗi $u_j$ từ dưới và từ trên bằng các tổng của những số $c b_j^{-k}$. Theo định lý phần dư Trung Hoa, mỗi tích các khoảng sơ cấp $\prod_j [c_j b_j^{-k_j}, (c_j + 1) b_j^{-k_j})$ chứa đúng các điểm có chỉ số thuộc một lớp thặng dư modulo $\prod_j b_j^{k_j}$. Vậy số đếm của nó lệch ít hơn $1$. Đếm các hộp trong phép xấp xỉ.

Đặt $m_j = \max(1, \lceil \log n/\log b_j \rceil)$, khi đó $b_j^{m_j} \ge n$. Với $u \in [0, 1]^d$, đặt $v_j = \lfloor b_j^{m_j} u_j \rfloor b_j^{-m_j}$ và $w_j = \min(1, v_j + b_j^{-m_j})$, và đặt $V = [0, v)$ và $W = [0, w)$. Khi đó $V \subseteq [0, u) \subseteq W$.

Theo Bước 2 của chứng minh @prop:qmcd-van-der-corput, mỗi $[0, v_j)$ là hợp rời của nhiều nhất $(b_j - 1) m_j$ khoảng sơ cấp trong cơ số $b_j$. Khai triển tích: $V$ là hợp rời của nhiều nhất $\Pi = \prod_j (b_j - 1) m_j$ hộp $E = \prod_j E_j$, với $E_j$ có mức $k_j$. Theo Bước 1 của chứng minh đó, $\varphi_{b_j}(i) \in E_j$ khi và chỉ khi $i \equiv r_j \pmod{b_j^{k_j}}$. Các modulo $b_j^{k_j}$ đôi một nguyên tố cùng nhau, nên theo định lý phần dư Trung Hoa, $d$ điều kiện này cùng nhau tương đương với $i \equiv r \pmod{M}$ với một số $r$, trong đó $M = \prod_j b_j^{k_j}$. Vậy số đếm của $E$ chênh lệch với $n/M = n \lambda(E)$ ít hơn $1$, và $\lvert A(V) - n \lambda(V) \rvert \le \Pi$. Điều tương tự đúng với $W$.

Các thể tích thỏa mãn $\lambda(W) - \lambda(V) \le \sum_j (w_j - v_j) \le \sum_j b_j^{-m_j} \le d/n$, theo bất đẳng thức $\lvert \prod_j u_j - \prod_j w_j \rvert \le \sum_j \lvert u_j - w_j \rvert$ cho các số trong $[0, 1]$. Vậy

$$ A([0, u)) \ge A(V) \ge n \lambda(V) - \Pi \ge n \lvert u \rvert_\times - d - \Pi , $$

và tương tự $A([0, u)) \le n \lvert u \rvert_\times + d + \Pi$. Cuối cùng, $m_j \le \log n/\log b_j + 1$.
:::

Khi $d = 1$, định lý cho cận của @prop:qmcd-van-der-corput. Với 12 điểm ở trên, nó cho $12 D^*_{12} \le 31.91$, trong khi giá trị đúng là $12 D^*_{12} = 3$. Với $n$ nhỏ, cận này còn xa giá trị đúng, nhưng nó có dạng đúng. Halton đưa ra các điểm này năm 1960 [@halton1960]. Người ta đã biết những hằng số nhỏ hơn, và Atanassov tìm được các cận có hằng số thậm chí giảm khi $d$ tăng [@dick2013, Section 2.12].

::: definition def:qmcd-low-discrepancy (Dãy có độ lệch thấp) {lean="none: not in Mathlib"}
Một dãy trong $[0, 1)^d$ được gọi là **dãy có độ lệch thấp** nếu có một hằng số $C$ sao cho $D^*_n \le C (\log n)^d/n$ với mọi $n \ge 2$.
:::

Với $n \ge 3$, định lý cho $n D^*_n \le d (\log n)^d + \prod_j (b_j - 1)(1/\log b_j + 1) (\log n)^d$, nên các dãy Halton là các dãy có độ lệch thấp. Cùng với bất đẳng thức Koksma-Hlawka, quy tắc Halton có sai số $O((\log n)^d/n)$ với mọi $f$ có biến phân bị chặn, một cách tất định.

## Khi các cơ số lớn

Hằng số tăng như $\prod_j b_j$, và số nguyên tố thứ $d$ xấp xỉ $d \log d$. Trong 20 chiều, cận này không cho thông tin hữu ích nào cho đến khi $n$ lớn khủng khiếp. Các điểm cho thấy lý do. Với $i < 47$, các tọa độ trong các cơ số 47 và 53 là $i/47$ và $i/53$, nên 47 điểm đầu tiên của phép chiếu này nằm trên một đường thẳng qua $0$. @fig:qmcd-halton-projections cho thấy 256 điểm: với các cơ số 2 và 3, chương trình cho $D^*_{256} = 0.0188$, và với các cơ số 47 và 53, nó cho $0.0891$.

::: figure fig:qmcd-halton-projections {fig=c13-qmcd-halton-projections width=0.85}
256 điểm Halton đầu tiên chiếu lên hai tọa độ. Bên trái: các cơ số 2 và 3. Bên phải: các cơ số 47 và 53, là số nguyên tố thứ 15 và thứ 16, và ở đó các điểm nằm trên một vài đường thẳng.
:::

::: check chk:qmcd-halton

1. Tính $\varphi_3(5)$ và $\varphi_2(12)$.
2. Vì sao các cơ số của một dãy Halton phải nguyên tố cùng nhau? Điều gì hỏng với các cơ số 2 và 4?
3. Với những $n$ nào thì dãy van der Corput cơ số 2 có $n D^*_n = 1$?
:::
