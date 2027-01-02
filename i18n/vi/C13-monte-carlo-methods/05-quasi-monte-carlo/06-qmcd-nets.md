---
title: "Lưới chữ số"
source: content/C13-monte-carlo-methods/05-quasi-monte-carlo/06-qmcd-nets.md
source_hash: "87aeeb2a"
translator: agent
reviewed_by: ""
---

Chứng minh cận Halton đếm các điểm trong những hộp có các cạnh là các khoảng dạng $[c b^{-k}, (c + 1) b^{-k})$. Một lưới là một tập điểm mà các số đếm đó là chính xác, cùng lúc với mọi hộp có một thể tích cho trước. Các lưới trong cơ số 2 là các điểm mà phần lớn phần mềm tựa Monte Carlo dùng.

## Khoảng sơ cấp và lưới

::: definition def:qmcd-elementary-interval (Khoảng sơ cấp) {lean="none: not in Mathlib"}
Cho $b \ge 2$. Một *khoảng sơ cấp* trong cơ số $b$ là một hộp

$$ E = \prod_{j=1}^d \big[ c_j b^{-k_j}, (c_j + 1) b^{-k_j} \big) , \qquad k_j \ge 0 , \quad 0 \le c_j < b^{k_j} . $$

Thể tích của nó là $b^{-(k_1 + \dots + k_d)}$.
:::

Khi $d = 2$ và cơ số là 2, các khoảng sơ cấp có thể tích $1/16$ có năm dạng: $1 \times \frac{1}{16}$, $\frac{1}{2} \times \frac{1}{8}$, $\frac{1}{4} \times \frac{1}{4}$, $\frac{1}{8} \times \frac{1}{2}$ và $\frac{1}{16} \times 1$. Mỗi dạng lát kín hình vuông bằng 16 hộp.

::: definition def:qmcd-digital-net (Lưới, dãy và lưới chữ số) {lean="none: not in Mathlib"}
Cho $0 \le t \le m$ là các số nguyên.

1. Một *lưới $(t, m, d)$* trong cơ số $b$ là một danh sách gồm $b^m$ điểm trong $[0, 1)^d$ sao cho mọi khoảng sơ cấp có thể tích $b^{t-m}$ chứa đúng $b^t$ điểm.
2. Một *dãy $(t, d)$* trong cơ số $b$ là một dãy $x_0, x_1, \dots$ trong $[0, 1)^d$ sao cho với mọi $m \ge t$ và $l \ge 0$, khối $x_{l b^m}, \dots, x_{(l+1) b^m - 1}$ là một lưới $(t, m, d)$ trong cơ số $b$.
3. Cho $b$ nguyên tố, và cho $C_1, \dots, C_d$ là các ma trận $m \times m$ trên trường $\mathbb{Z}_b$. Với $0 \le i < b^m$, viết $i = i_1 + i_2 b + \dots + i_m b^{m-1}$, tính $y = C_j (i_1, \dots, i_m)^{\mathsf{T}}$ modulo $b$, và đặt $x_{ij} = y_1 b^{-1} + \dots + y_m b^{-m}$. Ta nói các điểm $x_0, \dots, x_{b^m - 1}$ tạo thành một **lưới chữ số** (digital net) với các ma trận sinh $C_j$.
:::

Các định nghĩa này theo Dick, Kuo và Sloan [@dick2013, Definitions 2.11 to 2.13]. Số $t$ đo chất lượng: $t$ nhỏ nghĩa là các số đếm chính xác trên những hộp nhỏ. Dãy van der Corput cơ số $b$ là một dãy $(0, 1)$ (@exr:qmcd-vdc-sequence); đó là dãy chữ số có ma trận là ma trận đơn vị. Với một lưới chữ số, điểm $x_i$ nằm trong một khoảng sơ cấp khi và chỉ khi một số chữ số của các tọa độ có những giá trị cho trước. Đây là các phương trình tuyến tính theo các chữ số của $i$. Cố định $k_1 + \dots + k_d = m - t$, và lấy $k_1$ hàng đầu của $C_1$, $k_2$ hàng đầu của $C_2$, và cứ thế. Lưới là một lưới $(t, m, d)$ khi và chỉ khi với mọi cách chọn như vậy, các hàng này độc lập tuyến tính trên $\mathbb{Z}_b$ [@dick2013, Lemma 2.14].

## Một lưới có mười sáu điểm

Lấy $b = 2$, $m = 4$ và các điểm $x_i = (\varphi_2(i), i/16)$ với $i = 0, \dots, 15$. Nhân với 16, chúng là

$$ \begin{aligned} & (0, 0), (8, 1), (4, 2), (12, 3), (2, 4), (10, 5), (6, 6), (14, 7), \\ & (1, 8), (9, 9), (5, 10), (13, 11), (3, 12), (11, 13), (7, 14), (15, 15) . \end{aligned} $$

Lấy một khoảng sơ cấp dạng $2^{-k} \times 2^{k-4}$. Điều kiện trên $x_{i2} = i/16$ cố định $4 - k$ chữ số nhị phân cao nhất của $i$. Điều kiện trên $x_{i1} = \varphi_2(i)$ cố định $k$ chữ số thấp nhất, vì $k$ chữ số nhị phân đầu tiên của $\varphi_2(i)$ là $k$ chữ số thấp nhất của $i$ theo thứ tự ngược lại. Vậy có đúng một $i$ thỏa mãn cả hai điều kiện, và các điểm tạo thành một lưới $(0, 4, 2)$. @fig:qmcd-nets cho thấy lưới này cùng với các hộp thuộc hai trong năm dạng. Chương trình tìm được $16 D^*_{16} = 2.75$.

::: figure fig:qmcd-nets {fig=c13-qmcd-nets width=0.9}
Lưới $(0, 4, 2)$ gồm các điểm $(\varphi_2(i), i/16)$ trong cơ số 2. Bên trái: 16 khoảng sơ cấp dạng $\frac{1}{4} \times \frac{1}{4}$. Bên phải: 16 khoảng dạng $\frac{1}{8} \times \frac{1}{2}$. Mỗi khoảng chứa đúng một điểm.
:::

::: proposition prop:qmcd-net-exact (Lưới tính đúng tích phân trên các khoảng sơ cấp) {lean="none: not in Mathlib"}
Cho $P$ là một lưới $(t, m, d)$ trong cơ số $b$, và cho $E$ là một khoảng sơ cấp có thể tích ít nhất $b^{t-m}$. Khi đó $Q_n(\mathbb{1}_E) = \lambda(E)$, với $n = b^m$.
:::

::: proof
Cho $E$ có thể tích $b^{-q}$ với $q \le m - t$. Chia cạnh thứ nhất $[c_1 b^{-k_1}, (c_1 + 1) b^{-k_1})$ của $E$ thành $b^{m-t-q}$ khoảng mức $k_1 + m - t - q$ nằm trong nó. Cách này viết $E$ thành hợp rời của $b^{m-t-q}$ khoảng sơ cấp có thể tích $b^{t-m}$. Mỗi khoảng chứa $b^t$ điểm, nên $E$ chứa $b^{m-q} = n \lambda(E)$ điểm.
:::

## Độ lệch của một lưới

Chứng minh cận Halton dùng mọi khoảng sơ cấp của một hộp, và mỗi khoảng gây ra một sai số bằng 1. Với một lưới, các khoảng có thể tích ít nhất $b^{t-m}$ không gây ra sai số nào. Chỉ những lát mỏng ở các mép của hộp gây ra sai số, và một phép quy nạp theo $d$ đếm chúng.

::: proposition prop:qmcd-net-bound (Độ lệch của một lưới) {lean="none: not in Mathlib"}
Cho $P$ là một lưới $(t, m, d)$ trong cơ số $b$, gồm $n = b^m$ điểm, và đặt $q = m - t$. Khi đó

$$ n D^*_n \le b^t \sum_{i=0}^{d-1} \binom{q}{i} (b - 1)^i . $$

Vậy với $b$, $t$ và $d$ cố định, $D^*_n = O((\log n)^{d-1}/n)$.
:::

::: proof
Viết $S_d(q)$ cho tổng này. Ta chứng minh $\lvert A([0, a)) - n \lvert a \rvert_\times \rvert \le b^t S_d(q)$ với mọi $a \in [0, 1]^d$ bằng quy nạp theo $d$.

*Trường hợp $d = 1$.* Đặt $v = \lfloor b^q a \rfloor b^{-q}$ nếu $a < 1$, và $v = 1 - b^{-q}$ nếu $a = 1$. Khi đó $[0, v)$ là hợp của các khoảng sơ cấp có thể tích $b^{-q}$, và theo @prop:qmcd-net-exact, nó chứa đúng $nv$ điểm. Phần còn lại $[v, a)$ nằm trong một khoảng có thể tích $b^{-q}$, và khoảng này chứa $b^t$ điểm. Vậy $A([v, a))$ và $n(a - v)$ đều nằm trong $[0, b^t]$, và $\lvert A([0, a)) - na \rvert \le b^t = b^t S_1(q)$.

*Bước từ $d - 1$ sang $d$.* Viết $a = (a', a_d)$. Khai triển $a_d$ trong cơ số $b$ đến $q$ chữ số như trên: $a_d = \sum_{k=1}^q \alpha_k b^{-k} + \rho$, với các chữ số $\alpha_k$ và $0 \le \rho \le b^{-q}$, trong đó $\rho = b^{-q}$ chỉ khi $a_d = 1$. Khi đó $[0, a_d)$ là hợp rời của $\alpha_k$ khoảng sơ cấp $I$ mức $k$, với $k = 1, \dots, q$, và một phần còn lại $[a_d - \rho, a_d)$ nằm trong một khoảng mức $q$.

Cố định một khoảng $I$ mức $k \le q$. $b^{m-k}$ điểm có $x_{id} \in I$ có các tọa độ đầu $x_i'$ tạo thành một lưới $(t, m - k, d - 1)$. Thật vậy, nếu $E'$ là khoảng sơ cấp có thể tích $b^{t - m + k}$ trong $d - 1$ tọa độ, thì $E' \times I$ là khoảng sơ cấp có thể tích $b^{t-m}$, nên nó chứa $b^t$ điểm. Theo giả thiết quy nạp cho lưới này,

$$ \big\lvert A([0, a') \times I) - b^{m-k} \lvert a' \rvert_\times \big\rvert \le b^t S_{d-1}(q - k) , $$

và $b^{m-k} \lvert a' \rvert_\times = n \lambda([0, a') \times I)$. Trên phần còn lại, số đếm và $n \lvert a' \rvert_\times \rho$ đều nằm trong $[0, b^t]$, như trong trường hợp $d = 1$. Cộng các sai số, với $\alpha_k \le b - 1$:

$$ \lvert A([0, a)) - n \lvert a \rvert_\times \rvert \le b^t \Big( 1 + (b - 1) \sum_{k=1}^q S_{d-1}(q - k) \Big) . $$

Mà $\sum_{k=1}^q S_{d-1}(q - k) = \sum_{i=0}^{d-2} (b - 1)^i \sum_{j=0}^{q-1} \binom{j}{i} = \sum_{i=0}^{d-2} (b - 1)^i \binom{q}{i+1}$, theo đồng nhất thức $\sum_{j<q} \binom{j}{i} = \binom{q}{i+1}$. Vậy biểu thức trong ngoặc là $1 + \sum_{i=0}^{d-2} (b - 1)^{i+1} \binom{q}{i+1} = S_d(q)$.

Cuối cùng, $\binom{q}{i} \le q^i$ và $q \le m = \log n/\log b$, nên $S_d(q) \le d (1 + (b - 1) \log n/\log b)^{d-1}$.
:::

Với lưới $(0, 4, 2)$, cận là $1 + 4 = 5$, so với giá trị đúng $2.75$. Theo cùng lập luận, các điểm Hammersley $(\varphi_2(i), i/2^m)$ tạo thành một lưới $(0, m, 2)$ với mọi $m$, nên $n D^*_n \le m + 1 = \log_2 n + 1$. Cùng với định lý Schmidt trong @sec:qmcd-lower, đây là bậc chính xác khi $d = 2$. Một dãy $(t, d)$ cho thêm một thừa số $\log n$, vì $n$ điểm đầu tiên của nó tách thành các lưới có kích thước khác nhau, như trong @exr:qmcd-halton-one-dim.

## Các điểm Sobol'

Sobol' đưa ra các dãy chữ số đầu tiên trong cơ số 2 cho mọi số chiều [@sobol1967]. Ta theo cách mô tả của [@dick2013, Example 2.18]. Tọa độ $j$ dùng một đa thức nguyên thủy trên $\mathbb{Z}_2$,

$$ p_j(x) = x^{e} + a_1 x^{e-1} + \dots + a_{e-1} x + 1 , $$

và các số nguyên lẻ $m_1, \dots, m_e$ với $m_k < 2^k$. Các số sau tuân theo hệ thức truy hồi

$$ m_k = 2 a_1 m_{k-1} \oplus 2^2 a_2 m_{k-2} \oplus \dots \oplus 2^{e-1} a_{e-1} m_{k-e+1} \oplus 2^e m_{k-e} \oplus m_{k-e} , $$

trong đó $\oplus$ là phép hoặc loại trừ trên các chữ số nhị phân. Các số chỉ hướng là $v_k = m_k/2^k$. Với $i = i_0 + 2 i_1 + 4 i_2 + \dots$, tọa độ $j$ của $x_i$ là $i_0 v_1 \oplus i_1 v_2 \oplus i_2 v_3 \oplus \dots$, với $\oplus$ trên các chữ số nhị phân sau dấu chấm. Tọa độ thứ nhất có mọi $m_k = 1$; đó là dãy van der Corput.

Cách chọn các $m_k$ ảnh hưởng đến chất lượng của các phép chiếu hai chiều. Joe và Kuo đã tìm các giá trị tốt [@joe2008]. Dưới đây là các dòng đầu của bảng `new-joe-kuo-6.21201` của họ, với $s = e$ là bậc và $a$ là số nhị phân $a_1 a_2 \cdots a_{e-1}$:

| tọa độ | $e$ | $a$ | $m_1, \dots, m_e$ |
| --- | --- | --- | --- |
| 2 | 1 | 0 | 1 |
| 3 | 2 | 1 | 1, 3 |
| 4 | 3 | 1 | 1, 3, 1 |
| 5 | 3 | 2 | 1, 1, 1 |

Với tọa độ 2, đa thức là $x + 1$, và hệ thức truy hồi $m_k = 2 m_{k-1} \oplus m_{k-1}$ cho $1, 3, 5, 15, 17, 51, 85, 255$. Với tọa độ 3, đa thức là $x^2 + x + 1$, và $m_3 = 2 \cdot 3 \oplus 4 \cdot 1 \oplus 1 = 6 \oplus 4 \oplus 1 = 3$. Tám điểm đầu tiên trong ba chiều là

$$ \begin{aligned} & (0, 0, 0), (\tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2}), (\tfrac{1}{4}, \tfrac{3}{4}, \tfrac{3}{4}), (\tfrac{3}{4}, \tfrac{1}{4}, \tfrac{1}{4}), \\ & (\tfrac{1}{8}, \tfrac{5}{8}, \tfrac{3}{8}), (\tfrac{5}{8}, \tfrac{1}{8}, \tfrac{7}{8}), (\tfrac{3}{8}, \tfrac{3}{8}, \tfrac{5}{8}), (\tfrac{7}{8}, \tfrac{7}{8}, \tfrac{1}{8}) . \end{aligned} $$

Một dãy Sobol' dựng từ các đa thức nguyên thủy bậc $e_j$ là một dãy $(t, d)$ với $t = \sum_j (e_j - 1)$, với mọi cách chọn các $m_k$ [@dick2013, Example 2.18]. Bảng của Joe và Kuo đặt dãy van der Corput ở đầu làm tọa độ 1. Bậc của các tọa độ 2 đến 5 là 1, 2, 3 và 3, nên năm tọa độ đầu có $t \le 5$. Với $2^m$ điểm đầu tiên, $m = 4, 6, 8, 10$, chương trình tìm được giá trị nhỏ hơn $t = 2$ hoặc $3$. Với 256 điểm đầu tiên khi $d = 2$, nó tìm được $256 D^*_{256} = 3.734$, so với cận $9$ của @prop:qmcd-net-bound.

::: pitfall pit:qmcd-sobol-n (Dùng $n = 2^m$ điểm Sobol')
Tính chất lưới đúng với các khối gồm $2^m$ điểm. 1000 điểm đầu tiên không phải là một lưới: chỉ 512 điểm đầu là lưới, và 488 điểm còn lại tách thành các lưới nhỏ hơn gồm 256, 128, 64, 32 và 8 điểm. Sai số tại $n = 1000$ thường kém hơn rõ rệt so với tại $n = 1024$. Hãy dùng các lũy thừa của 2, và đừng bỏ điểm đầu tiên $x_0 = 0$.
:::

::: check chk:qmcd-nets

1. Khi $d = 3$ và cơ số là 2, có bao nhiêu khoảng sơ cấp có thể tích $1/8$?
2. Kiểm tra rằng các điểm của lưới $(0, 4, 2)$ có $x_{i1} \in [0, \frac{1}{4})$ có $x_{i2}$ nằm trong bốn phần tư khác nhau của $[0, 1)$.
3. Tính $m_4$ cho tọa độ 3 của dãy Sobol'.
:::
