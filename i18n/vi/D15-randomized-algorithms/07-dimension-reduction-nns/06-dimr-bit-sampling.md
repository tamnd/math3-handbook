---
title: "Không gian Hamming"
source: content/D15-randomized-algorithms/07-dimension-reduction-nns/06-dimr-bit-sampling.md
source_hash: "0d47d533"
translator: agent
reviewed_by: ""
---

Họ nhạy địa phương đơn giản nhất nằm trong các từ bit. Cho $M = \{0, 1\}^d$ với khoảng cách Hamming $\operatorname{dist}(x, y)$, tức là số các vị trí mà tại đó $x$ và $y$ khác nhau. Với $i \in \{1, \dots, d\}$, đặt $h_i(x) = x_i$, bit tại vị trí $i$, và rút $i$ ngẫu nhiên đều. Việc lấy mẫu một vị trí ngẫu nhiên đều theo cách này là **lấy mẫu bit** [@harpeledindykmotwani2012, Proposition 3.8]. Hai từ xung đột khi chúng trùng nhau tại vị trí được rút, nên
$$ \mathbb{P}\bigl(h_i(x) = h_i(y)\bigr)
    = 1 - \frac{\operatorname{dist}(x, y)}{d} . $$

::: proposition prop:dimr-bit-sampling (Lấy mẫu bit) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Cho $r \ge 1$, $c > 1$ và $cr < d$. Phép lấy mẫu bit là nhạy $(r, cr, 1 - r/d, 1 - cr/d)$, và số mũ của nó thỏa mãn $\rho \le 1/c$.
:::

::: proof
Xác suất xung đột $1 - \operatorname{dist}(x, y)/d$ giảm khi khoảng cách tăng. Vậy nó ít nhất là $1 - r/d$ với các khoảng cách nhiều nhất là $r$, và nhỏ hơn $1 - cr/d$ với các khoảng cách lớn hơn $cr$. Đặt $a = r/d$, nên $0 < a < ca < 1$. Cả $\ln(1 - a)$ và $\ln(1 - ca)$ đều âm, nên
$$ \rho = \frac{\ln(1 - a)}{\ln(1 - ca)} \le \frac1c \iff c \ln(1 - a)
    \ge \ln(1 - ca) \iff (1 - a)^c \ge 1 - ca . $$
Đặt $\varphi(t) = (1 - t)^c - 1 + ct$. Khi đó $\varphi(0) = 0$ và $\varphi'(t) = c\bigl(1 - (1 - t)^{c-1}\bigr) \ge 0$ với $0 \le t < 1$, vì $c - 1 > 0$. Vậy $\varphi(a) \ge 0$.
:::

Cùng với @thm:dimr-lsh, phép lấy mẫu bit trả lời một truy vấn bằng $O(n^{1/c} \log n)$ lần tính giá trị băm và $O(n^{1/c})$ phép tính khoảng cách. Mỗi lần tính giá trị băm đọc một bit.

::: example ex:dimr-bits-16 (Các từ 16 bit)
Cho $d = 16$, $n = 1000$, $r = 2$ và $c = 2$. Khi đó $p_1 = 7/8$, $p_2 = 3/4$ và $\rho = \ln(8/7)/\ln(4/3) = 0.4642$. Tiếp theo, $\log_{4/3} 1000 = 24.01$, nên $k = 25$, và $1000^\rho/p_1 = 28.22$, nên $L = 29$. Một từ ở khoảng cách $2$ tính từ $q$ chung thùng với $q$ trong một bảng nào đó với xác suất ít nhất là $1 - (1 - (7/8)^{25})^{29} = 0.6494$. Với một từ ở khoảng cách $5$, xác suất này nhiều nhất là $1 - (1 - (11/16)^{25})^{29} = 0.0025$. @fig:dimr-lsh vẽ cả hai đường cong theo khoảng cách.
:::

::: figure fig:dimr-lsh {fig=d15-dimr-lsh width=0.85}
Lấy mẫu bit trên các từ $16$ bit. Xác suất để một từ ở khoảng cách $t$ tính từ $q$ chung thùng với $q$ trong một bảng nào đó: nét đứt cho một hàm $h_i$, nét liền cho $k = 25$ và $L = 29$. Các đường thẳng đứng đánh dấu $r = 2$ và $cr = 4$.
:::

Chúng tôi đã chạy các bảng trên $1000$ từ $16$ bit ngẫu nhiên, với $1000$ truy vấn ngẫu nhiên; các hạt giống là $(2026, 16)$ cho các từ, $(2026, 17)$ cho các vị trí và $(2026, 18)$ cho các truy vấn. Trong $1000$ truy vấn, $880$ truy vấn có một từ nằm trong khoảng cách $2$, và các bảng tìm được một từ nằm trong khoảng cách $4$ cho $865$ truy vấn trong số đó. Không có câu trả lời nào xa hơn $4$. Một truy vấn tính trung bình $0.99$ khoảng cách và nhiều nhất $2$ khoảng cách, và trung bình $155$ giá trị băm, so với $1000$ khoảng cách của một phép tìm kiếm toàn bộ. Định lý chỉ hứa thành công với xác suất $0.38$; ở đây tỷ lệ thành công là $865/880 = 98.3\%$ (khoảng tin cậy $95\%$ là $\pm 0.9\%$).

::: check chk:dimr-bit-sampling

1. Trong ví dụ, xác suất xung đột của một hàm $h_i$ với hai từ ở khoảng cách $5$ là bao nhiêu?
2. Vì sao @prop:dimr-bit-sampling đòi $cr < d$?
:::
