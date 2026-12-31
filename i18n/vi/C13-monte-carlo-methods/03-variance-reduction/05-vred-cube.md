---
title: "Phân tầng hình lập phương"
source: content/C13-monte-carlo-methods/03-variance-reduction/05-vred-cube.md
source_hash: "99bbb946"
translator: agent
reviewed_by: ""
---

Bây giờ ta lấy cách phân tầng mịn nhất của hình lập phương: $n = k^d$ hình lập phương nhỏ và một điểm trong mỗi hình. Với một hàm $f$ trơn, phương sai bên trong một hình lập phương nhỏ là nhỏ, và sai số giảm nhanh hơn $n^{-1/2}$. Mục này chứng minh tốc độ $n^{-1/2 - 1/d}$ mà @sec:mcin-randomized đã hứa.

Cho $k \ge 1$ và $n = k^d$. Với $c \in \{0, 1, \dots, k - 1\}^d$, đặt $C_c = \prod_j [c_j/k, (c_j + 1)/k)$ là hình lập phương nhỏ có đỉnh $c/k$, và gọi $m_c$ là tâm của nó. Cho các $U_c$ độc lập, với $U_c$ đều trên $C_c$. Ước lượng là

$$ \hat{\theta}_{\mathrm{cube}} = \frac{1}{n} \sum_{c} f(U_c) . $$

Đây là ước lượng phân tầng của @def:vred-stratified-estimator với $n$ hình lập phương làm các tầng, $p_c = 1/n$ và một điểm trong mỗi tầng.

::: theorem thm:vred-stratified-lipschitz (Một điểm trong mỗi hình lập phương cho các hàm Lipschitz) {lean="none: not in Mathlib"}
Cho $f : [0, 1]^d \to \mathbb{R}$ thỏa $\lvert f(x) - f(y) \rvert \le L \lvert x - y \rvert$ với chuẩn Euclid, và cho $n = k^d$. Khi đó $\hat{\theta}_{\mathrm{cube}}$ không chệch, và

$$ \Big( \mathbb{E} \big( \hat{\theta}_{\mathrm{cube}} - \theta \big)^2 \Big)^{1/2} \le \frac{L \sqrt{d}}{\sqrt{12}} \, n^{-1/2 - 1/d} \le \frac{L \sqrt{d}}{2} \, n^{-1/2 - 1/d} . $$
:::

::: proof
*Không chệch.* $U_c$ có mật độ $n$ trên $C_c$, nên $\mathbb{E} f(U_c) = n \int_{C_c} f$. Các hình lập phương nhỏ phủ $[0, 1)^d$, và phần còn lại của hình lập phương đóng là một tập có độ đo không. Vậy $\mathbb{E}\hat{\theta}_{\mathrm{cube}} = \sum_c \int_{C_c} f = \theta$.

*Phương sai.* Các số hạng độc lập, nên theo @thm:variance-of-sum,

$$ \operatorname{Var} \hat{\theta}_{\mathrm{cube}} = \frac{1}{n^2} \sum_c \operatorname{Var} f(U_c) . $$

Phương sai của một biến ngẫu nhiên không lớn hơn trung bình bình phương khoảng cách của nó tới một hằng số bất kỳ. Với hằng số $f(m_c)$ và cận Lipschitz,

$$ \operatorname{Var} f(U_c) \le \mathbb{E}(f(U_c) - f(m_c))^2 \le L^2 \, \mathbb{E} \lvert U_c - m_c \rvert^2 = L^2 \sum_{j=1}^{d} \mathbb{E}(U_{c,j} - m_{c,j})^2 = \frac{L^2 d}{12 k^2} , $$

vì mỗi $U_{c,j} - m_{c,j}$ đều trên $[-\frac{1}{2k}, \frac{1}{2k}]$, với mômen bậc hai $\frac{1}{12k^2}$. Có $n$ hình lập phương nhỏ, và $k^2 = n^{2/d}$. Vậy

$$ \operatorname{Var} \hat{\theta}_{\mathrm{cube}} \le \frac{1}{n^2} \cdot n \cdot \frac{L^2 d}{12 \, n^{2/d}} = \frac{L^2 d}{12} \, n^{-1 - 2/d} . $$

Lấy căn bậc hai, và dùng $\sqrt{12} > 2$.
:::

Thừa số $n^{-1/2}$ đến từ $n$ số hạng độc lập, còn thừa số thêm $n^{-1/d} = 1/k$ đến từ kích thước của các hình lập phương nhỏ. Khi số chiều cao, thừa số thêm này gần bằng 1, và $n = k^d$ tăng nhanh theo $d$. @fig:vred-strata so sánh một mẫu phân tầng với một mẫu thô.

::: figure fig:vred-strata {fig=c13-vred-strata width=0.85}
(a) Một điểm đều trong mỗi ô vuông của một lưới $8 \times 8$, lấy bằng bộ sinh của NumPy với hạt giống 3600. (b) Sáu mươi bốn điểm đều độc lập với hạt giống 3601, trên cùng lưới đó. Trong (b), 23 trong 64 ô vuông là trống, và ô vuông nhiều điểm nhất chứa bốn điểm. Số ô vuông trống trung bình với 64 điểm thô là $64(63/64)^{64} = 23.4$.
:::

## Liên hệ với Chương 1

Chương 1 định nghĩa lớp $F_d$ các hàm trên $[0, 1]^d$ có hằng số Lipschitz 1 đối với chuẩn sup, và sai số xấu nhất $e_{\mathrm{ran}}$ của một quy tắc ngẫu nhiên hóa (@def:mcin-randomized-rule). Ước lượng $\hat{\theta}_{\mathrm{cube}}$ là một quy tắc như vậy: các nút $U_c$ và các trọng số $1/n$ của nó không phụ thuộc vào $f$.

Với $f \in F_d$, chứng minh ở trên cho một cận chặt hơn, không có thừa số $\sqrt{d}$. Thật vậy, $\lvert f(U_c) - f(m_c) \rvert \le \max_j \lvert U_{c,j} - m_{c,j} \rvert \le \frac{1}{2k}$, nên $\operatorname{Var} f(U_c) \le \frac{1}{4k^2}$, và các bước như trên cho

$$ e_{\mathrm{ran}}(\hat{\theta}_{\mathrm{cube}}, F_d) \le \frac{1}{2} \, n^{-1/2 - 1/d} . $$

Đây là cận trên mà @sec:mcin-randomized đã báo trước. Với cận dưới, Chương 1 làm hai việc khác nhau. Trong @exr:mcin-randomized-lower, nó chứng minh rằng mọi quy tắc ngẫu nhiên hóa của @def:mcin-randomized-rule có $e_{\mathrm{ran}}(Q, F_d) \ge n^{-1/2 - 1/d}/((d + 1) 2^{d + 3 + 1/d})$. Đây là các quy tắc có nút không phụ thuộc vào các giá trị của $f$. Các quy tắc khác chọn nút sau khi thấy các giá trị của $f$, hoặc dùng các giá trị đó theo cách phi tuyến. Với các quy tắc này, Chương 1 chỉ phát biểu cận dưới cùng bậc, cùng với nguồn của nó [@novak2016, Theorem 3]. Vậy với các quy tắc của @def:mcin-randomized-rule, bậc $n^{-1/2 - 1/d}$ là chính xác, với các hằng số khác nhau một thừa số phụ thuộc vào $d$. Trường hợp $d = 1$ là @exr:mcin-stratified-one.

## Kiểm tra cận

Lấy $d = 2$ và $f(x) = x_1 + x_2$. Hằng số Lipschitz Euclid của nó là $L = \sqrt{2}$, nên định lý cho cận $2 n^{-1}/\sqrt{12}$. Sai số chính xác nhỏ hơn. Mỗi $f(U_c)$ có phương sai $\frac{2}{12k^2}$, nên căn sai số bình phương trung bình là $1/(\sqrt{6} \, n)$. Sai số thô là $1/\sqrt{6n}$, vì $\operatorname{Var} f = \frac{1}{6}$. Chương trình chạy $10^5$ giá trị ước lượng cho mỗi $k$, với các hạt giống $(9, k)$.

| $k$ | $n$ | sai số chính xác | sai số mô phỏng | sai số thô |
| --- | --- | --- | --- | --- |
| 2 | 4 | $1.021 \cdot 10^{-1}$ | $(1.024 \pm 0.002) \cdot 10^{-1}$ | $2.041 \cdot 10^{-1}$ |
| 4 | 16 | $2.552 \cdot 10^{-2}$ | $(2.545 \pm 0.006) \cdot 10^{-2}$ | $1.021 \cdot 10^{-1}$ |
| 8 | 64 | $6.379 \cdot 10^{-3}$ | $(6.389 \pm 0.014) \cdot 10^{-3}$ | $5.103 \cdot 10^{-2}$ |
| 16 | 256 | $1.595 \cdot 10^{-3}$ | $(1.591 \pm 0.003) \cdot 10^{-3}$ | $2.552 \cdot 10^{-2}$ |

Cận lớn hơn sai số thật một thừa số $\sqrt{2}$, vì cận $\lvert x - m \rvert^2$ bỏ qua việc $f$ chỉ thay đổi dọc theo đường chéo. Bậc thì đúng: sai số giảm 4 lần khi $k$ tăng gấp đôi, còn sai số thô giảm 2 lần. @exr:vred-cube-sharp chỉ ra, với $f(x) = x_1$, rằng không thể cải thiện bậc $n^{-1/2 - 1/d}$ cho ước lượng này.

::: check chk:vred-cube

1. Với $d = 3$ và $L = 1$, giá trị $k$ nào cho cận không quá $10^{-4}$ trong định lý? Khi đó có bao nhiêu điểm?
2. Vì sao phương sai của một biến ngẫu nhiên không lớn hơn trung bình bình phương khoảng cách của nó tới một hằng số?
3. $\hat{\theta}_{\mathrm{cube}}$ có không chệch với một hàm $f$ không Lipschitz mà chỉ khả tích không?
:::
