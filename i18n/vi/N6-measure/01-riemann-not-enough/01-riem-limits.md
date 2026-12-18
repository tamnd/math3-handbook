---
title: Những giới hạn mà tích phân Riemann đánh mất
source: content/N6-measure/01-riemann-not-enough/01-riem-limits.md
source_hash: "5aa84518"
translator: agent
reviewed_by: ""
---

Tích phân Riemann xử lý tốt một loại giới hạn: nếu $f_n \to f$ đều trên $[a, b]$ và mỗi $f_n$ khả tích, thì $f$ khả tích và $\int f_n \to \int f$ (@thm:uniform-limit-integral). Phần lớn các giới hạn không đều. Mục này đưa ra ba ví dụ mà tích phân Riemann không theo kịp một giới hạn.

## Các gai tại các số hữu tỉ

Liệt kê các [[rational-number|số hữu tỉ]] của $[0, 1]$ theo mẫu số ở dạng tối giản, và với cùng một mẫu số thì từ trái sang phải:
$$ r_1 = 0, \quad r_2 = 1, \quad r_3 = \tfrac12, \quad r_4 = \tfrac13, \quad r_5 = \tfrac23, \quad r_6 = \tfrac14, \quad r_7 = \tfrac34, \quad r_8 = \tfrac15, \quad \dots $$
Mỗi số hữu tỉ của $[0, 1]$ xuất hiện đúng một lần, vì chỉ có hữu hạn phân số với một mẫu số cho trước. Gọi $f_n$ là hàm trên $[0, 1]$ bằng $1$ tại $r_1, \dots, r_n$ và bằng $0$ ở mọi điểm khác. @fig:riem-rational-spikes vẽ $f_3$, $f_7$ và $f_{23}$, cùng với giới hạn.

::: figure fig:riem-rational-spikes {fig=n6-riem-rational-spikes width=1.0}
Các hàm $f_3$, $f_7$ và $f_{23}$, bằng $1$ tại các số hữu tỉ của $[0, 1]$ có mẫu số không quá $2$, $4$ và $8$, và bằng $0$ ở mọi điểm khác. Mỗi hàm có tích phân Riemann bằng $0$. Giới hạn theo từng điểm $D$ của chúng bằng $1$ tại mọi số hữu tỉ và bằng $0$ tại mọi số vô tỉ, được vẽ thành hai đường chấm.
:::

Hàm $f_n$ bằng $0$ trừ tại $n$ điểm. Thay đổi một hàm tại một điểm không làm thay đổi tính khả tích lẫn tích phân của nó (@exr:ri-change-one-point), nên sau $n$ lần thay đổi, $f_n$ khả tích với $\int_0^1 f_n = \int_0^1 0 = 0$. Dãy này tăng: $f_n \le f_{n+1}$, vì $f_{n+1}$ có thêm một gai. Tại một điểm hữu tỉ $x = r_m$ ta có $f_n(x) = 1$ với mọi $n \ge m$, và tại một điểm vô tỉ thì $f_n(x) = 0$ với mọi $n$. Vậy $f_n$ hội tụ tại mọi điểm tới hàm Dirichlet
$$ D(x) = \begin{cases} 1 & \text{nếu } x \text{ hữu tỉ}, \\ 0 & \text{nếu } x \text{ vô tỉ}, \end{cases} \qquad x \in [0, 1] . $$
Mỗi mẩu của mỗi phân hoạch của $[0, 1]$ đều chứa cả số hữu tỉ lẫn số vô tỉ. Vậy mọi tổng trên của $D$ bằng $1$ và mọi tổng dưới bằng $0$, nên $D$ không khả tích Riemann (@prop:ri-dirichlet).

::: theorem thm:riem-limit-not-integrable (Một giới hạn đơn điệu không có tích phân Riemann)
Tồn tại các hàm khả tích Riemann $0 \le f_1 \le f_2 \le \dots \le 1$ trên $[0, 1]$, mỗi hàm có $\int_0^1 f_n = 0$, sao cho $f_n(x)$ hội tụ tại mọi $x$ tới một hàm không khả tích Riemann.
:::

::: proof
Lấy các $f_n$ ở trên; giới hạn của chúng là $D$.
:::

Mọi tích phân hợp lý đều nên cho $\int_0^1 D = 0$. Tích phân Riemann không làm được điều đó, vì sự hội tụ không đều: $D - f_n$ bằng $1$ tại $r_{n+1}$.

## Dãy Cauchy không có giới hạn

Khoảng cách của N3 giữa các hàm khả tích trên $[0, 1]$ là $d_1(f, g) = \int_0^1 |f - g|$ (@eq:leb-d1). Trong N3, các bước $S_k$ của tập Cantor béo cho một dãy Cauchy $\varphi_k = \mathbf 1_{S_k}$ đối với $d_1$ không có giới hạn khả tích Riemann (@prop:leb-l1-not-complete). Bước $S_k$ có được từ $S_{k-1}$ bằng cách bỏ một khoảng mở độ dài $4^{-k}$ ở giữa mỗi mẩu trong $2^{k-1}$ mẩu của nó, và $|S_k| = \frac12 + 2^{-k-1}$ (@eq:leb-fat-length). @fig:riem-volterra vẽ các bước đầu tiên.

Rắc rối không đến từ các bước nhảy của $\varphi_k$: điều tương tự xảy ra với các hàm liên tục.

::: theorem thm:riem-not-complete (Các hàm liên tục không có giới hạn khả tích Riemann)
Tồn tại các hàm liên tục $g_k \colon [0, 1] \to [0, 1]$ lập thành một dãy Cauchy đối với $d_1$, sao cho không có hàm khả tích Riemann $g$ nào trên $[0, 1]$ với $d_1(g_k, g) \to 0$.
:::

::: proof
Cho $g_k$ bằng $1$ trên $S_k$, bằng $0$ tại các điểm cách $S_k$ ít nhất $\delta_k = 8^{-k}$, và tuyến tính trên các dốc ở giữa. Các khe của $S_k$ có độ dài ít nhất $4^{-k} \ge 2\delta_k$, nên $g_k$ liên tục, và nó khác $\varphi_k$ không quá $1$ trên không quá $2^{k+1}$ dốc có độ dài $\delta_k$. Vậy
$$ d_1(g_k, \varphi_k) \le 2^{k+1} \, 8^{-k} = 2 \cdot 4^{-k} \le 2^{-k} \qquad (k \ge 1) , $$
và $g_0 = \varphi_0 = 1$. Với $l > k$, bất đẳng thức tam giác và cận $d_1(\varphi_k, \varphi_l) < 2^{-k-1}$ trong chứng minh của @prop:leb-l1-not-complete cho
$$ d_1(g_k, g_l) \le d_1(g_k, \varphi_k) + d_1(\varphi_k, \varphi_l) + d_1(\varphi_l, g_l) \le 2^{-k} + 2^{-k-1} + 2^{-l} < 2^{1-k} . $$
Vậy $(g_k)$ là một dãy Cauchy. Nếu một hàm khả tích Riemann $g$ có $d_1(g_k, g) \to 0$, thì
$$ d_1(\varphi_k, g) \le d_1(\varphi_k, g_k) + d_1(g_k, g) \le 2^{-k} + d_1(g_k, g) \to 0 , $$
điều mà @prop:leb-l1-not-complete loại trừ.
:::

Vậy [[complete-metric-space|bổ sung đầy đủ]] của $C[0, 1]$ đối với $d_1$ lớn hơn tập các hàm khả tích Riemann. Giới hạn mà dãy muốn có là hàm chỉ thị của tập Cantor béo $S = \bigcap_k S_k$, với tích phân $\lim \int \varphi_k = \frac12$. Để gán cho nó tích phân đó, ta phải nói rằng $S$, một tập không chứa khoảng nào, có độ dài $\frac12$.

## Một đạo hàm không có tích phân

Nếu $F$ khả vi trên $[a, b]$ và $F'$ khả tích Riemann, thì $\int_a^b F' = F(b) - F(a)$. Tính khả tích của $F'$ là một giả thiết thật sự, ngay cả khi $F'$ bị chặn.

::: remark rem:riem-volterra (Hàm Volterra)
Volterra đã dựng một hàm khả vi $V$ trên $[0, 1]$ có đạo hàm bị chặn nhưng không khả tích Riemann [@volterra1881] (@rem:leb-volterra, @exr:leb-volterra). Hàm này bằng $0$ trên tập Cantor béo $S$, và trên mỗi khoảng $(a, b)$ bị bỏ đi để tạo ra $S$, gần $a$ nó trông giống $(x - a)^2 \sin \frac{1}{x - a}$ và gần $b$ giống ảnh đối xứng của hàm đó. Gần mỗi đầu mút $a$, đạo hàm $2(x - a) \sin \frac{1}{x - a} - \cos \frac{1}{x - a}$ dao động giữa các giá trị gần $-1$ và $1$ (@fig:riem-volterra). Mọi điểm của $S$ là giới hạn của những đầu mút như thế, nên $V'$, vốn bằng $0$ trên $S$, gián đoạn trên $S$, một tập có độ dài $\frac12$, và $V'$ không khả tích Riemann theo @thm:leb-criterion.
:::

::: figure fig:riem-volterra {fig=n6-riem-volterra width=0.95}
Trái: các bước $S_0, \dots, S_5$ của tập Cantor béo, có độ dài $\frac12 + 2^{-k-1}$. Phải: gần đầu mút trái $a$ của một khoảng bị bỏ đi, hàm Volterra là $V(x) = (x - a)^2 \sin \frac{1}{x - a}$, được vẽ dưới dạng $8V$ bằng màu mực. Đạo hàm $V'$ của nó (màu nhấn) dao động giữa các giá trị gần $-1$ và $1$ dù ta nhìn gần $a$ đến đâu.
:::

Vậy $\int_0^1 V' = V(1) - V(0)$ không thể viết ra bằng tích phân Riemann. Chương 10 chứng minh rằng với tích phân Lebesgue, một hàm có đạo hàm bị chặn luôn là tích phân của đạo hàm của nó.

Cả ba ví dụ có chung một gốc: một giới hạn, hay một đạo hàm, sinh ra một hàm mà các điểm gián đoạn lấp đầy một tập không có [[measure-zero|độ đo không]]. Tích phân Riemann chỉ nhìn miền xác định qua các khoảng, và không xử lý được một tập như thế.

::: check chk:riem-limits
1. Tìm $r_9, \dots, r_{13}$ trong danh sách các số hữu tỉ của $[0, 1]$.
2. Cho $h_n(x) = x^n$ trên $[0, 1]$. Dãy $h_n$ có hội tụ theo từng điểm tới một hàm khả tích Riemann không? Sự hội tụ có đều không?
3. Trong chứng minh của @thm:riem-not-complete, hãy tính chính xác $d_1(g_1, \varphi_1)$.
:::
