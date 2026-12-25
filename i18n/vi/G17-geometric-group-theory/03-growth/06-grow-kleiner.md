---
title: "Định lý Kleiner"
source: content/G17-geometric-group-theory/03-growth/06-grow-kleiner.md
source_hash: "bfdc344e"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{Z}^2$, các hàm Lipschitz điều hòa có số chiều $3$. Mục này cho thấy số chiều là hữu hạn trong mỗi nhóm có tăng trưởng đa thức. Ý tưởng là phối hợp hai bất đẳng thức. Bất đẳng thức thứ nhất nói rằng một hàm có gradient nhỏ thì gần với trung bình cộng của nó. Bất đẳng thức thứ hai nói rằng một hàm điều hòa không thể có gradient lớn mà bản thân nó không lớn. Với một tổng trên một tập hữu hạn $E \subseteq G$, ta viết $\sum_E f = \sum_{x \in E} f(x)$.

::: lemma lem:grow-poincare (Bất đẳng thức Poincaré)
Cho $R \geq 1$ là một số nguyên, $f \colon G \to \mathbb{R}$, và cho $m$ là trung bình cộng của $f$ trên $B(R)$. Khi đó ta có
$$ \sum_{B(R)} |f - m|^2 \leq 2R^2 \, \frac{b(2R)}{b(R)} \sum_{B(2R)} |\nabla f|^2 . $$ {#eq:grow-poincare}
:::

::: proof
Khai triển các bình phương, ta thấy
$$ \sum_{x \in B(R)} |f(x) - m|^2 = \frac{1}{2b(R)} \sum_{x, y \in B(R)} |f(y) - f(x)|^2 . $$
Viết $y = xg$. Khi đó $g \in B(2R)$. Với mỗi $g$ như vậy, cố định một từ $s_1 \cdots s_k$ có độ dài $k = |g| \leq 2R$, và đặt $g_i = s_1 \cdots s_i$. Theo bất đẳng thức Cauchy-Schwarz, ta có
$$ |f(xg) - f(x)|^2 \leq k \sum_{i=1}^{k} |f(xg_{i-1}s_i) - f(xg_{i-1})|^2 \leq k \sum_{i=1}^{k} |\nabla f|^2(xg_{i-1}) . $$
Giả sử $x$ và $xg$ đều nằm trong $B(R)$. Điểm $xg_{i-1}$ có khoảng cách $i - 1$ đến $x$ và khoảng cách không quá $k - i + 1$ đến $xg$. Số nhỏ hơn trong hai số này không quá $\frac{k}{2} \leq R$, nên $xg_{i-1} \in B(2R)$. Với $g$ và $i$ cố định, ánh xạ $x \mapsto xg_{i-1}$ là đơn ánh. Vậy tổng theo mọi $x$ như thế không quá $k^2 \sum_{B(2R)} |\nabla f|^2 \leq 4R^2 \sum_{B(2R)} |\nabla f|^2$. Có $b(2R)$ phần tử $g$. Nhân với $\frac{1}{2b(R)}$ ta được điều cần chứng minh.
:::

Nhân tử $b(2R)/b(R)$ bị chặn nếu sự tăng trưởng là đa thức và bán kính là tốt. Trong một nhóm tự do hạng $2$, nó vào khoảng $3^R$, và bất đẳng thức nói rất ít.

::: lemma lem:grow-reverse-poincare (Bất đẳng thức ngược cho hàm điều hòa)
Cho $R \geq 1$ là một số nguyên và cho $f \colon G \to \mathbb{R}$ là hàm điều hòa. Khi đó ta có
$$ \sum_{B(R)} |\nabla f|^2 \leq \frac{|S|}{R^2} \sum_{B(2R + 1)} f^2 . $$ {#eq:grow-reverse}
:::

::: proof
Đặt $\chi(x) = 1$ khi $|x| \leq R + 1$, $\chi(x) = 0$ khi $|x| \geq 2R + 1$, và $\chi(x) = (2R + 1 - |x|)/R$ ở giữa. Dọc theo một cạnh, $\chi$ thay đổi không quá $\frac1R$. Với $x \in G$ và $s \in S$, viết $a = f(x)$, $a' = f(xs)$, $c = \chi(x)$ và $c' = \chi(xs)$. Nhân ra, ta kiểm tra được
$$ (c'a' - ca)^2 = (a' - a)(c'^2a' - c^2a) + aa'(c' - c)^2 . $$ {#eq:grow-product-rule}
Ta lấy tổng đẳng thức này theo mọi cặp $(x, s)$. Mọi tổng đều hữu hạn. Đặt $h = \chi^2 f$. Số hạng thứ nhất ở vế phải cho
$$ \sum_{x, s} (f(xs) - f(x))(h(xs) - h(x)) = -2 \sum_x h(x) \sum_s (f(xs) - f(x)) = 0 . $$
Ở đây phần có $h(xs)$ trở thành phần có $-h(x)$ khi ta thay $(x, s)$ bằng $(xs, s^{-1})$, và tổng cuối là $0$ vì $f$ là điều hòa. Trong số hạng thứ hai, $c' \neq c$ chỉ khi cả $x$ và $xs$ đều nằm trong $B(2R + 1)$. Vì $aa' \leq \frac12(a^2 + a'^2)$, số hạng này không quá
$$ \frac{1}{R^2} \sum_{\substack{x, s \\ x, xs \in B(2R + 1)}} \frac12 \big( f(x)^2 + f(xs)^2 \big) \leq \frac{|S|}{R^2} \sum_{B(2R + 1)} f^2 . $$
Ở vế trái của @eq:grow-product-rule, ta chỉ giữ lại các $x \in B(R)$. Tại đó $c = c' = 1$, nên ta được $\sum_{B(R)} |\nabla f|^2$.
:::

Ta đã thử cả hai bổ đề trong $H(\mathbb{Z})$ với tám hàm điều hòa trên $B(9)$, trong đó năm hàm có các giá trị ngẫu nhiên trên mặt cầu. Với các hàm này, vế trái của @eq:grow-reverse không bao giờ vượt quá $0.028$ lần vế phải.

## Không gian này hữu hạn chiều

::: theorem thm:grow-kleiner (Định lý Kleiner)
Cho $b(n) \leq Cn^d$ với mọi $n \geq 1$. Khi đó các hàm Lipschitz điều hòa trên $G$ tạo thành một không gian vectơ hữu hạn chiều. Số chiều không quá một số chỉ phụ thuộc vào $d$ và $|S|$.
:::

*Kế hoạch.* Cho $W$ là một không gian gồm các hàm như vậy, có số chiều hữu hạn $D$. Với $f \in W$, đặt $Q_R(f) = \sum_{B(R)} f^2$. Phủ $B(R)$ bằng $N$ hình cầu nhỏ (@fig:grow-covering). Nếu $f$ có trung bình cộng $0$ trên mỗi hình cầu đó, thì hai bổ đề làm cho $Q_R(f)$ nhỏ hơn $Q_{8R}(f)$ rất nhiều. Đây chỉ là $N$ điều kiện. Vậy nếu $D$ lớn hơn $N$ nhiều, thì $Q_{8R}$ lớn hơn $Q_R$ rất nhiều theo phần lớn các hướng của $W$. Nhưng tăng trưởng đa thức nói rằng $Q_{8R}$ không thể lớn như thế ở mọi tỉ lệ $R$. Do đó $D$ không quá $2N$.

::: figure fig:grow-covering {fig=g17-grow-covering width=1.0}
Phép phủ trong chứng minh cho $\mathbb{Z}^2$, với $R = 16$ và $r = 2$. (a) Các hình cầu rời nhau $B(x_i, r)$ có tâm trong $B(R)$. Không thể đặt thêm hình cầu nào như vậy vào giữa chúng. (b) Các hình cầu $B(x_i, 2r)$ phủ $B(R)$. Một điểm có thể nằm trong nhiều hình cầu, nhưng số hình cầu đó bị chặn.
:::

::: proof
*Bước 1: phép phủ.* Cho $r \geq 1$ và $R = lr$ với các số nguyên $r$ và $l \geq 4$. Chọn nhiều điểm $x_1, \dots, x_N$ nhất có thể trong $B(R)$ sao cho các hình cầu $B(x_i, r)$ rời nhau. Các hình cầu này nằm trong $B(R + r)$, nên $N \leq b(2R)/b(r)$. Với $x \in B(R)$, hình cầu $B(x, r)$ cắt một $B(x_i, r)$ nào đó, nên $x \in B(x_i, 2r)$. Vậy các hình cầu $B(x_i, 2r)$ phủ $B(R)$. Nếu $x$ nằm trong $B(x_i, 4r)$ với $q$ chỉ số $i$ khác nhau, thì $q$ hình cầu rời nhau $B(x_i, r)$ nằm trong $B(x, 5r)$. Vậy $q \leq b(5r)/b(r)$.

Cho $f$ là hàm điều hòa có trung bình cộng $0$ trên mỗi $B(x_i, 2r)$, và cho $K_1 \geq b(8r)/b(r)$. Nhóm tác động bằng các phép đẳng cự, nên @lem:grow-poincare đúng cho các hình cầu quanh $x_i$. Với bán kính $2r$, ta được
$$ Q_R(f) \leq \sum_{i=1}^{N} \sum_{B(x_i, 2r)} f^2 \leq \sum_{i=1}^{N} 8r^2 K_1 \sum_{B(x_i, 4r)} |\nabla f|^2 \leq 8r^2 K_1^2 \sum_{B(2R)} |\nabla f|^2 , $$
vì $B(x_i, 4r) \subseteq B(R + 4r) \subseteq B(2R)$, và mỗi điểm được đếm không quá $K_1$ lần. Theo @lem:grow-reverse-poincare với bán kính $2R$, và vì $4R + 1 \leq 8R$, ta có
$$ Q_R(f) \leq 8r^2 K_1^2 \cdot \frac{|S|}{4R^2} \, Q_{8R}(f) = \frac{2 K_1^2 |S|}{l^2} \, Q_{8R}(f) . $$ {#eq:grow-small-form}

*Bước 2: các hằng số.* Ta có thể tăng $C$ và giả sử $C \geq 1$. Đặt
$$ K_1 = 2^{12(d+1)} , \qquad K_3 = 2^{12(d+3)} , \qquad l = 2^a , \qquad K_2 = 2^{4(a+1)(d+1)} , $$
trong đó $a \geq 2$ là số nguyên nhỏ nhất với $2K_1^2|S| \, l^{-2} \leq K_3^{-2}$. Mọi số này chỉ phụ thuộc vào $d$ và $|S|$. Ta chứng tỏ $D \leq 2K_2$ với mỗi không gian $W$ gồm các hàm Lipschitz điều hòa có số chiều hữu hạn $D$. Khi đó cả không gian có số chiều không quá $2K_2$.

*Bước 3: các tỉ lệ tốt.* Các dạng toàn phương $Q_R$ trên $W$ tăng theo $R$. Các không gian $\{ f \in W : Q_R(f) = 0 \}$ nhỏ dần khi $R$ tăng, và chỉ có $f = 0$ nằm trong tất cả các không gian đó. Vậy có $j_0$ sao cho $Q_R$ xác định dương trên $W$ với $R \geq 2^{j_0}$. Cố định một cơ sở của $W$, và cho $h(R) > 0$ là định thức của ma trận của $Q_R$ với $R \geq 2^{j_0}$. Với $j \geq j_0$, đặt
$$ u_j = \log_2 b(2^j) , \qquad v_j = \frac1D \log_2 h(2^j) . $$
Cả hai dãy đều không giảm. Với $u_j$, ta có $u_j \leq dj + \log_2 C$. Các hàm của cơ sở thỏa mãn $|f(x)| \leq c(1 + |x|)$ với một $c$ nào đó. Vậy các phần tử của ma trận của $Q_R$ không quá $c^2(1 + R)^2 b(R)$, và $h(R) \leq D! \, \big( c^2 (1 + R)^2 b(R) \big)^D$. Do đó $v_j \leq (d + 2)j + c'$ với một $c'$ nào đó không phụ thuộc vào $j$.

Cho $w_j$ là một dãy không giảm với $w_j \leq ej + c''$. Với các số nguyên $p \geq 1$ và $n$, xét tổng của các hiệu $w_{j+p} - w_j$ theo $j_0 \leq j < j_0 + n$. Tổng này không quá $p(w_{j_0+n+p} - w_{j_0})$, vì nó tách thành $p$ tổng mà trong mỗi tổng các số hạng liên tiếp triệt tiêu nhau. Số này không quá $pen$ cộng với một hằng số. Vậy với $n$ đủ lớn, phần gồm các $j$ này có $w_{j+p} - w_j > 4p(e + 1)$ chiếm chưa đến $\frac14$. Ta dùng điều này ba lần.

- Ta có $u_{j+3} - u_j \leq 12(d + 1)$, nên $b(8r) \leq K_1 b(r)$ với $r = 2^j$.
- Ta có $u_{j+a+1} - u_j \leq 4(a + 1)(d + 1)$, nên $N \leq b(2R)/b(r) \leq K_2$ với $R = 2^a r$.
- Ta có $v_{j+a+3} - v_{j+a} \leq 12(d + 3)$, nên $h(8R) \leq K_3^D \, h(R)$.

Mỗi điều trong ba điều này sai với ít hơn một phần tư số các $j$ (với điều cuối, hãy dịch $j_0$ đi $a$). Vậy có $j \geq j_0$ thỏa mãn cả ba. Cố định số $j$ này.

*Bước 4: so sánh các định thức.* Chọn một cơ sở $e_1, \dots, e_D$ của $W$ trực chuẩn đối với $Q_{8R}$ và trực giao đối với $Q_R$, và đặt $\lambda_i = Q_R(e_i)$. Khi đó $0 < \lambda_i \leq 1$ và ta có
$$ \lambda_1 \lambda_2 \cdots \lambda_D = \frac{h(R)}{h(8R)} \geq K_3^{-D} . $$
Cho $E$ là bao tuyến tính của các $e_i$ với $\lambda_i > K_3^{-2}$. Với $f \neq 0$ trong $E$, ta có $Q_R(f) > K_3^{-2} Q_{8R}(f)$. Cho $W_0$ là không gian gồm các $f \in W$ có trung bình cộng $0$ trên mỗi hình cầu trong $N$ hình cầu $B(x_i, 2r)$. Theo @eq:grow-small-form và cách chọn $a$, ta có $Q_R(f) \leq K_3^{-2} Q_{8R}(f)$ trên $W_0$. Vậy $E \cap W_0 = 0$. Đối chiều của $W_0$ không quá $N$, nên $\dim E \leq N$. Nếu $D > N$, thì ít nhất $D - N$ số trong các $\lambda_i$ không quá $K_3^{-2}$. Khi đó $K_3^{-D} \leq K_3^{-2(D - N)}$, nên $D \geq 2(D - N)$, tức là $D \leq 2N$. Trong mỗi trường hợp, $D \leq 2N \leq 2K_2$.
:::

Hãy xem sự tăng trưởng của nhóm được dùng ở những chỗ nào. Nó cho các tỉ lệ tốt đối với các hình cầu, và nó cho một cận cho định thức. Các hàm điều hòa chỉ được dùng qua @eq:grow-reverse và qua cận $|f(x)| \leq c(1 + |x|)$. Khi thay cận này bằng $c(1 + |x|)^k$, chứng minh đó vẫn dùng được. Vậy các hàm điều hòa có tăng trưởng đa thức với một bậc cho trước cũng tạo thành một không gian hữu hạn chiều.

Cận này còn xa giá trị đúng. Với $\mathbb{Z}^2$, $d = 2$ và $|S| = 4$, nó là $2^{1189}$, còn số chiều là $3$. Ta chỉ cần biết rằng số chiều là hữu hạn.

::: check chk:grow-kleiner
1. Tính cả hai vế của @eq:grow-poincare với $G = \mathbb{Z}$, $S = \{ \pm 1 \}$, $f(x) = x$ và $R = 1$.
2. Tìm một hàm trên $\mathbb{Z}$ mà với nó @eq:grow-reverse không đúng. Vì sao đây không phải là một mâu thuẫn?
3. Ta có $b(n) \leq Cn^d$ với mọi $n$. Vì sao điều này không cho một cận của $b(8r)/b(r)$ với mỗi $r$?
:::
