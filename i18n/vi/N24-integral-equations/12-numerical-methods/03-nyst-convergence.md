---
title: "Vì sao phương pháp hội tụ"
source: content/N24-integral-equations/12-numerical-methods/03-nyst-convergence.md
source_hash: "b22948d8"
translator: agent
reviewed_by: ""
---

Cho một dãy công thức cầu phương hội tụ trên $[a, b]$, như trong @sec:fdet-series. Công thức thứ $n$ có các nút $x_{n,j}$ và các trọng số $w_{n,j}$, các tổng $\sum_j |w_{n,j}|$ có một cận chung $W$, và các công thức hội tụ tới tích phân với mỗi hàm liên tục. Các công thức Gauss, các công thức hình thang và các công thức Simpson thuộc loại này. Trọng số của các công thức ấy dương, nên $\sum_j |w_{n,j}| = b - a$. Với các trọng số tùy ý, cận chung được suy ra từ sự hội tụ, theo định lý Banach-Steinhaus (@prop:omap-quadrature).

Gọi $K_n$ là các toán tử @eq:nyst-operator của các công thức này. Chúng không hội tụ tới $K$ theo chuẩn. Chúng có hai tính chất yếu hơn, và hai tính chất này cùng nhau là đủ.

::: definition def:nyst-collectively-compact (Compact chung)
Cho $X$ là một không gian Banach. Một dãy toán tử $K_n \in B(X)$ được gọi là **compact chung** nếu tập
$$ \mathcal{S} = \{ K_n u : n \ge 1 , \; u \in X , \; \lVert u \rVert \le 1 \} $$
có bao đóng compact.
:::

Từng toán tử của một dãy như vậy đều compact. Chữ *chung* nói rằng một tập compact duy nhất chứa ảnh của hình cầu đơn vị qua tất cả các toán tử ấy.

::: proposition prop:nyst-collective (Các toán tử của Nyström) {lean="none: thư viện không có công thức cầu phương cho phương trình tích phân"}
Cho $k$ liên tục trên $[a, b]^2$, và cho $K_n$ là các toán tử ứng với một dãy công thức cầu phương hội tụ. Khi đó $K_n u \to Ku$ theo chuẩn cực đại với mỗi $u \in C[a, b]$, và dãy $K_n$ là compact chung.
:::

::: proof
Đặt $M = \max |k|$ và $\omega(\delta) = \sup \{ |k(x, y) - k(x', y)| : |x - x'| \le \delta \}$. Vì $k$ liên tục đều, $\omega(\delta) \to 0$ khi $\delta \to 0$. Với $\lVert u \rVert \le 1$,
$$ \lVert K_n u \rVert \le WM , \qquad |(K_n u)(x) - (K_n u)(x')| \le W \, \omega(|x - x'|) . $$
Vậy tập $\mathcal{S}$ bị chặn và đồng liên tục. Theo @thm:asc-arzela-ascoli, bao đóng của $\mathcal{S}$ compact.

Bây giờ cố định $u$. Với mỗi $x$, hàm $k(x, \cdot) u$ liên tục, nên $(K_n u)(x) \to (Ku)(x)$. Đây là sự hội tụ tại mỗi điểm. Để được sự hội tụ theo chuẩn cực đại, cho $\varepsilon > 0$, và chọn các điểm $p_1, \dots, p_r$ sao cho mỗi $x$ cách một trong các điểm ấy một khoảng không vượt quá $\delta$, với $(W + b - a) \, \omega(\delta) \lVert u \rVert \le \varepsilon$. Với $n$ đủ lớn, hiệu $K_n u - Ku$ có môđun không vượt quá $\varepsilon$ tại các điểm $p_i$, và do đó không vượt quá $2\varepsilon$ tại mọi điểm.
:::

@fig:nyst-compact cho thấy sự khác nhau giữa hai tập hợp. Các hàm $u$ trong hình cầu đơn vị là tùy ý. Ảnh của chúng qua tất cả các toán tử $K_n$ nằm trong một họ đường cong hẹp.

::: figure fig:nyst-compact {fig=n24-nyst-compact width=0.95}
Trái: 12 hàm liên tục $u$ với $\lVert u \rVert \le 1$. Phải: các ảnh $K_n u$ của chúng với nhân $\frac12 e^{xy}$ và các công thức hình thang có $n = 4$, $8$ và $16$ bước. Cả 36 đường cong có hệ số góc không vượt quá $.52$, nên có một vài đường cong sao cho mọi đường cong khác đều gần một trong số đó.
:::

::: lemma lem:nyst-product (Các tích hội tụ theo chuẩn) {lean="none: thư viện không có dãy toán tử compact chung"}
Cho dãy $K_n \in B(X)$ là compact chung, và giả sử $K_n u \to Ku$ với mỗi $u \in X$. Khi đó $K$ compact, $\sup_n \lVert K_n \rVert < \infty$, và
$$ \lVert (K_n - K) K_n \rVert \to 0 , \qquad \lVert (K_n - K) K \rVert \to 0 . $$
:::

::: proof
Bao đóng $\overline{\mathcal{S}}$ compact, nên tập này bị chặn, và $\sup_n \lVert K_n \rVert < \infty$. Với $\lVert u \rVert \le 1$, giới hạn $Ku$ của $K_n u$ thuộc $\overline{\mathcal{S}}$. Vậy $K$ bị chặn, và $K$ compact.

Đặt $T_n = K_n - K$ và $c = \sup_n \lVert T_n \rVert < \infty$. Cho $\varepsilon > 0$. Vì $\overline{\mathcal{S}}$ compact, có hữu hạn phần tử $s_1, \dots, s_r \in \overline{\mathcal{S}}$ sao cho mỗi $s \in \overline{\mathcal{S}}$ cách một trong các phần tử ấy một khoảng không vượt quá $\varepsilon$. Khi đó
$$ \lVert T_n s \rVert \le \lVert T_n (s - s_i) \rVert + \lVert T_n s_i \rVert \le c \, \varepsilon + \max_{i \le r} \lVert T_n s_i \rVert . $$
Số hạng cuối tiến tới 0, vì chỉ có hữu hạn phần tử $s_i$ và $T_n s_i \to 0$ với mỗi phần tử ấy. Vậy $\sup_{s \in \overline{\mathcal{S}}} \lVert T_n s \rVert \to 0$. Với $\lVert u \rVert \le 1$, cả $K_n u$ và $Ku$ đều thuộc $\overline{\mathcal{S}}$. Từ đó suy ra hai giới hạn cần chứng minh.
:::

Bổ đề cho biết vì sao $\lVert (K_n - K) K_n \rVert$ nhỏ mà $\lVert K_n - K \rVert$ thì không. Các hàm xấu của @prop:nyst-no-norm có các khe hẹp. Các hàm $K_n u$ có một môđun liên tục chung, nên không hàm nào trong số đó có thể có những khe như vậy. Trên một tập compact, sự hội tụ tại mỗi phần tử là sự hội tụ đều.

## Định lý Anselone

Nếu $\lVert K_n - K \rVert \to 0$, thì ta sẽ được toán tử ngược của $I - K_n$ từ chuỗi Neumann quanh $(I - K)^{-1}$. Ta chỉ có các tích. Vì vậy ta cần một công thức mà trong đó $K_n - K$ luôn đứng trước $K_n$.

::: theorem thm:nyst-anselone (Anselone) {lean="none: thư viện không có dãy toán tử compact chung"}
Cho $X$ là một không gian Banach, cho dãy $K_n \in B(X)$ là compact chung, và giả sử $K_n u \to Ku$ với mỗi $u \in X$. Giả sử $u - Ku = 0$ chỉ có nghiệm $u = 0$. Khi đó $L = (I - K)^{-1}$ tồn tại trong $B(X)$, và
$$ \delta_n = \lVert L \rVert \, \lVert (K_n - K) K_n \rVert \to 0 . $$

1. Với mỗi $n$ có $\delta_n < 1$, toán tử $I - K_n$ là một song ánh của $X$, và
$$ \lVert (I - K_n)^{-1} \rVert \le \frac{1 + \lVert L \rVert \, \lVert K_n \rVert}{1 - \delta_n} . $$ {#eq:nyst-anselone-inverse}
2. Cho $g \in X$, $u = Lg$ và $u_n = (I - K_n)^{-1} g$. Khi đó
$$ \frac{\lVert K_n u - Ku \rVert}{1 + \lVert K_n \rVert} \le \lVert u_n - u \rVert \le \lVert (I - K_n)^{-1} \rVert \, \lVert K_n u - Ku \rVert . $$ {#eq:nyst-anselone-error}

Nói riêng, $u_n \to u$, và có các số $n_0$ và $C$ không phụ thuộc vào $g$ sao cho $\lVert u_n - u \rVert \le C \lVert K_n u - Ku \rVert$ với mọi $n \ge n_0$.
:::

::: proof
Kế hoạch gồm bốn bước.

1. Đồng nhất thức $(I - K)^{-1} = I + (I - K)^{-1} K$ gợi ý một toán tử có thể là toán tử ngược của $I - K_n$.
2. Toán tử được gợi ý là một nghịch đảo trái, với một sai số chỉ chứa $(K_n - K) K_n$.
3. Vậy $I - K_n$ là đơn ánh. Toán tử này là toàn ánh theo định lý luân phiên Fredholm, vì $K_n$ compact.
4. Phương trình cho $u_n - u$ có vế phải $K_n u - Ku$.

*Bước 1.* Theo @lem:nyst-product, $K$ compact. Theo @thm:fred-alternative, $I - K$ là một song ánh có toán tử ngược bị chặn $L$, và $L = I + LK$. Bổ đề cũng cho $\delta_n \to 0$. Đặt $B_n = I + LK_n$.

*Bước 2.* Ta tính
$$ B_n (I - K_n) = I - K_n + L K_n - L K_n K_n = I - L \big( (I - K) K_n - K_n + K_n K_n \big) = I - L (K_n - K) K_n . $$ {#eq:nyst-left-inverse}
Trong dấu bằng thứ hai, $K_n$ được viết thành $L (I - K) K_n$.

*Bước 3.* Cho $v \in X$ và $h = v - K_n v$. Theo @eq:nyst-left-inverse, $v = B_n h + L (K_n - K) K_n v$, nên $\lVert v \rVert \le \lVert B_n \rVert \lVert h \rVert + \delta_n \lVert v \rVert$. Nếu $\delta_n < 1$, thì
$$ \lVert v \rVert \le \frac{\lVert B_n \rVert}{1 - \delta_n} \, \lVert v - K_n v \rVert \qquad (v \in X) . $$
Vậy $I - K_n$ là đơn ánh. Vì $K_n$ compact, @thm:fred-alternative nói rằng toán tử này là toàn ánh. Khi đó bất đẳng thức trên chính là cận @eq:nyst-anselone-inverse, vì $\lVert B_n \rVert \le 1 + \lVert L \rVert \lVert K_n \rVert$.

*Bước 4.* Từ $u_n - K_n u_n = g = u - Ku$ ta được
$$ (I - K_n)(u_n - u) = g - u + K_n u = K_n u - Ku . $$ {#eq:nyst-error-equation}
Đẳng thức này cho cả hai bất đẳng thức của @eq:nyst-anselone-error, trong đó bất đẳng thức thứ nhất dùng $\lVert I - K_n \rVert \le 1 + \lVert K_n \rVert$. Theo @lem:nyst-product, các số $\lVert K_n \rVert$ có một cận $\kappa$. Lấy $n_0$ sao cho $\delta_n \le \frac12$ với $n \ge n_0$, và lấy $C = 2 (1 + \lVert L \rVert \kappa)$.
:::

Bước 3 đã dùng tính compact của $K_n$ lần thứ hai. Một nghịch đảo trái chỉ cho thấy rằng một toán tử là đơn ánh. Toán tử dịch phải trên $\ell^2$ có một nghịch đảo trái nhưng không là toàn ánh.

Định lý đưa câu hỏi về phương trình về một câu hỏi về một tích phân. Số $\lVert K_n u - Ku \rVert$ là sai số lớn nhất của công thức cầu phương đối với các hàm $y \mapsto k(x, y) u(y)$, trong đó $u$ là nghiệm đúng. Phương pháp tốt ngang với công thức cầu phương, và theo bất đẳng thức thứ nhất của @eq:nyst-anselone-error, nó không tốt hơn. Toán tử $K$ không nhất thiết phải nhỏ. Định lý chỉ cần $I - K$ là đơn ánh.

## Một cận mà chương trình kiểm tra được

Ta có thể tính các số trong định lý. Gọi $e_n(x, s)$ là sai số của công thức cầu phương đối với hàm $y \mapsto k(x, y) k(y, s)$, tức là $\sum_i w_i k(x, x_i) k(x_i, s) - \int_a^b k(x, y) k(y, s) \, dy$. Khi đó $((K_n - K) K_n u)(x) = \sum_j w_j e_n(x, x_j) u(x_j)$. Giống như với @eq:nyst-operator-norm, ta được
$$ \lVert (K_n - K) K_n \rVert = \max_{a \le x \le b} \, \sum_{j} |w_j| \, |e_n(x, x_j)| . $$ {#eq:nyst-defect}

::: example ex:nyst-bound (Cận đối với nhân của Mục 1)
Với $k(x, y) = \frac12 e^{xy}$ trên $[0, 1]$, ta có $\lVert K \rVert = \frac12 (e - 1) = .8591$. Vậy $\lVert L \rVert \le \frac{1}{1 - .8591} = 7.10$. Trong định lý, ta lấy số này thay cho $\lVert L \rVert$. Một chương trình tính @eq:nyst-defect cho công thức hình thang, với các giá trị lớn nhất lấy trên 201 điểm.

| số bước | $\lVert K_n - K \rVert$ | $\lVert (K_n - K) K_n \rVert$ | $\delta_n$ | $\lVert K_n u - Ku \rVert$ | cận của $\lVert u_n - u \rVert$ | $\lVert u_n - u \rVert$ |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.79 | .1426 | 1.012 | .500 | không có | 2.21 |
| 2 | 1.74 | .0321 | .228 | .131 | 1.23 | .355 |
| 4 | 1.72 | .0078 | .055 | .0331 | .250 | .0814 |
| 8 | 1.72 | .0019 | .014 | .0083 | .0599 | .0199 |
| 16 | 1.72 | .0005 | .0034 | .0021 | .0148 | .0050 |

Cột thứ hai không tiến tới 0. Cột thứ ba giảm như sai số của công thức cầu phương. Định lý áp dụng được từ 2 bước trở lên, và cận của định lý lớn gấp khoảng ba lần sai số thật.
:::

Ở đây $\lVert K \rVert < 1$, nên chuỗi Neumann cũng đủ dùng. Nói chung, ta không biết $\lVert L \rVert$. Khi đó một chương trình có thể tính ma trận $(I - A)^{-1}$ với một $n$ nào đó và lấy chuẩn của ma trận này làm ước lượng cho $\lVert L \rVert$. Nếu ước lượng này lớn, chẳng hạn vì một trị riêng của $K$ gần 1, thì ta cần nhiều nút hơn.

::: pitfall pit:nyst-small-n (Cận chỉ có hiệu lực từ $n_0$)
Với $n < n_0$, ma trận $I - A$ có thể suy biến, mặc dù phương trình có đúng một nghiệm với mỗi $g$. Lấy $k(x, y) = \frac12 \cdot \frac{1}{1 + (x - y)^2}$ trên $[-1, 1]$, với $\lVert K \rVert = \arctan 1 = .785$, và lấy công thức cầu phương chỉ có một nút là 0 với trọng số 2. Đây là công thức Gauss có một nút, và nó tính đúng tích phân của các hàm tuyến tính. Nhưng ma trận $I - A$ là số $1 - 2 \cdot \frac12 = 0$. Với hai nút thì phương pháp dùng được, và @ex:nyst-gauss-rate cho các sai số của nó. Kết quả với một $n$ duy nhất không chứng minh được gì. Hãy tính với $n$ nút và với $2n$ nút rồi so sánh.
:::

::: check chk:nyst-convergence
1. Vì sao bổ đề không nói gì về $\lVert K_n - K \rVert$? Muốn có kết luận về số này, tập nào phải compact?
2. Cho $X$ có số chiều hữu hạn. Chỉ ra rằng mọi dãy toán tử bị chặn đều là compact chung, và rằng nếu $K_n u \to Ku$ với mỗi $u$ thì $\lVert K_n - K \rVert \to 0$.
3. Giả sử các toán tử $K_n$ bị chặn, với $\lVert (K_n - K) K_n \rVert \to 0$, nhưng không compact. Bước nào trong chứng minh của @thm:nyst-anselone không còn đúng?
:::
