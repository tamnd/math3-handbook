---
title: "Các nhân và cận yếu"
source: content/N13-harmonic-analysis/04-singular-integrals/03-hcz-weak.md
source_hash: "d0829fb0"
translator: agent
reviewed_by: ""
---

Một nhân phải thỏa mãn điều gì để các phần xấu không gây hại? Cho $b$ là một hàm trên một hình lập phương $Q$ có tâm $z$, với $\int b \, dy = 0$. Ở xa $Q$ ta có thể trừ một hằng số khỏi nhân:
$$ \int_Q K(x, y) \, b(y) \, dy = \int_Q \big( K(x, y) - K(x, z) \big) \, b(y) \, dy . $$ {#eq:hcz-subtract}
Vậy chỉ độ biến đổi của $K$ trên hình lập phương mới đáng kể. Với $K(x, y) = \frac{1}{\pi (x - y)}$ trên đường thẳng, nhân có độ lớn $\frac{1}{|x|}$ ở xa $0$, nhưng độ biến đổi của nó trên $[-1, 1]$ có độ lớn $\frac{1}{|x|^2}$. Hàm thứ hai khả tích ở xa khoảng, còn hàm thứ nhất thì không. Trong @fig:hcz-cancellation ta minh họa điều này cho một $b$.

::: figure fig:hcz-cancellation {fig=n13-hcz-cancellation width=0.95}
Trái: hàm $b$ với các giá trị $1$ trên $[-1, 0)$ và $-1$ trên $[0, 1)$, và biến đổi Hilbert của nó. Phải, với các thang lôgarit: $|Hb(x)|$ và, cho khối $|b| = 1_{[-1, 1)}$ không có sự triệt tiêu, $|H|b|(x)|$. Với $x$ lớn chúng gần như $\frac{1}{\pi x^2}$ và $\frac{2}{\pi x}$, nên các hệ số góc là $-2$ và $-1$.
:::

Từ đây một nhân là một hàm Borel $K$ trên tập các cặp $(x, y)$ trong $\mathbb{R}^n \times \mathbb{R}^n$ với $x \ne y$, bị chặn trên tập mà ở đó $|x - y| \ge d$, với mỗi $d > 0$. Khi đó $\int |K(x, y) f(y)| \, dy < \infty$ nếu $f \in L^1$ bằng $0$ ngoài một tập compact $E$ và $x \notin E$.

::: definition def:hcz-hormander (Điều kiện Hörmander) {lean="none: Mathlib has no conditions on singular kernels"}
Một nhân $K$ thỏa mãn **điều kiện Hörmander** với hằng số $A$ nếu
$$ \int_{|x - z| > 2|y - z|} |K(x, y) - K(x, z)| \, dx \le A \qquad \text{với mọi } y, z \in \mathbb{R}^n . $$ {#eq:hcz-hormander}
:::

Với $K(x, y) = k(x - y)$ ta đặt $z = 0$ nhờ một phép tịnh tiến. Khi đó điều kiện là $\int_{|x| > 2|y|} |k(x - y) - k(x)| \, dx \le A$ với mọi $y$. Trong hầu hết các ví dụ ta kiểm tra những cận mạnh hơn tại mỗi điểm.

::: definition def:hcz-kernel (Nhân Calderón-Zygmund) {lean="none: Mathlib has no singular kernels; the Carleson project defines them"}
Một nhân $K$ là một **nhân Calderón-Zygmund** với các hằng số $A$ và $\delta$, $0 < \delta \le 1$, nếu

1. bất đẳng thức $|K(x, y)| \le A \, |x - y|^{-n}$ đúng với mọi $x \ne y$;
2. bất đẳng thức $|K(x, y) - K(x, z)| \le A \, \frac{|y - z|^\delta}{|x - z|^{n + \delta}}$ đúng nếu $|x - z| > 2 |y - z|$;
3. bất đẳng thức $|K(x, y) - K(w, y)| \le A \, \frac{|x - w|^\delta}{|x - y|^{n + \delta}}$ đúng nếu $|x - y| > 2 |x - w|$.
:::

Theo @prop:cvar-power-integrable, với $r = |y - z|$, điều kiện 2 cho
$$ \int_{|x - z| > 2r} |K(x, y) - K(x, z)| \, dx \le A \, r^\delta \, \frac{n \omega_n}{\delta} (2r)^{-\delta} = \frac{n \omega_n}{2^\delta \delta} \, A . $$ {#eq:hcz-kernel-hormander}
Vậy một nhân Calderón-Zygmund thỏa mãn điều kiện Hörmander, và theo điều kiện 3 nhân $K(y, x)$ cũng vậy. Một hàm $k \in C^1(\mathbb{R}^n \setminus \{0\})$ với $|k(x)| \le A |x|^{-n}$ và $|\nabla k(x)| \le A |x|^{-n-1}$ cho một nhân Calderón-Zygmund $k(x - y)$ với $\delta = 1$, theo @exr:hcz-gradient.

::: definition def:hcz-operator (Toán tử có một nhân ngoài đường chéo) {lean="none: Mathlib has no singular kernels; the Carleson project has a related definition"}
Cho $T$ là một toán tử tuyến tính bị chặn trên $L^2(\mathbb{R}^n)$, và cho $K$ là một nhân. Toán tử $T$ có nhân $K$ ngoài đường chéo nếu với mỗi tập compact $E$ và mỗi $f \in L^2(\mathbb{R}^n)$ với $f = 0$ ngoài $E$,
$$ Tf(x) = \int K(x, y) f(y) \, dy \qquad \text{với hầu khắp } x \notin E . $$ {#eq:hcz-off-diagonal}
Nếu $K$ là một nhân Calderón-Zygmund với các hằng số $A$ và $\delta$, và $\lVert Tf \rVert_2 \le A \lVert f \rVert_2$ với mọi $f$, thì $T$ là một **toán tử Calderón-Zygmund** với các hằng số $A$ và $\delta$.
:::

::: pitfall
Nhân không xác định $T$. Toán tử đồng nhất $I$ có nhân $K = 0$ ngoài đường chéo, và phép nhân với một hàm bị chặn bất kỳ cũng vậy. Cận trên $L^2$ là một giả thiết riêng, và nó không suy ra từ các điều kiện 1 đến 3: xem @ex:hcz-no-cancellation.
:::

## Từ $L^2$ đến $L^1$

Một cận yếu trên một tập trù mật là đủ để định nghĩa $T$ trên toàn bộ $L^1$. Không gian $L^1$ yếu không có chuẩn, nên ta chứng minh điều này một cách trực tiếp.

::: lemma lem:hcz-extension (Thác triển nhờ một cận yếu) {lean="none: new; Mathlib has no weak Lp spaces"}
Cho $T$ là một ánh xạ tuyến tính từ $L^1(\mathbb{R}^n) \cap L^2(\mathbb{R}^n)$ vào các hàm đo được, với $|\{|Tf| > \alpha\}| \le \frac{M}{\alpha} \lVert f \rVert_1$ với mọi $f$ và $\alpha > 0$. Khi đó $T$ có đúng một thác triển tuyến tính lên $L^1(\mathbb{R}^n)$ với cận này. Nếu $f_i \to f$ trong $L^1$, thì $Tf_i \to Tf$ theo độ đo.
:::

::: proof
Cho $f \in L^1$. Chọn $f_i \in L^1 \cap L^2$ với $\lVert f_i - f \rVert_1 \le 4^{-i}$, và cho $h_i = f_{i+1} - f_i$, nên $\lVert h_i \rVert_1 \le 2 \cdot 4^{-i}$. Tập mà trên đó $|Th_i| > 2^{-i}$ có độ đo không quá $2M \cdot 2^{-i}$, và các số này có tổng hữu hạn. Theo @prop:mct-borel-cantelli hầu khắp $x$ chỉ nằm trong hữu hạn tập trong số đó. Vậy $Tf = Tf_1 + \sum_i Th_i$ hội tụ hầu khắp nơi. Ngoài một tập có độ đo không quá $4M \cdot 2^{-i}$ ta có $|Tf - Tf_i| \le \sum_{j \ge i} 2^{-j} = 2^{1-i}$, nên $Tf_i \to Tf$ theo độ đo.

Cho $f_i'$ là một dãy khác như vậy. Khi đó $f_i - f_i' \to 0$ trong $L^1$, nên $T(f_i - f_i') \to 0$ theo độ đo nhờ cận yếu, và cả hai dãy cho cùng một $Tf$. Vậy $Tf$ được định nghĩa đúng đắn, nó tuyến tính theo $f$, và nó là $Tf$ cũ với $f \in L^1 \cap L^2$. Với $0 < s < 1$,
$$ |\{|Tf| > \alpha\}| \le |\{|Tf_i| > (1 - s) \alpha\}| + |\{|Tf - Tf_i| > s \alpha\}| . $$
Cho $i \to \infty$ rồi cho $s \to 0$, ta được cận với hằng số $M$. Khẳng định cuối suy ra từ cận cho $T(f_i - f)$, và nó cho thấy chỉ có một thác triển.
:::

::: theorem thm:hcz-weak (Các cận từ một cận trên $L^2$) {lean="none: new; the Carleson project has a weak bound for truncated operators, but Mathlib does not"}
Cho $T$ là một toán tử tuyến tính trên $L^2(\mathbb{R}^n)$ với $\lVert Tf \rVert_2 \le A \lVert f \rVert_2$, và có một nhân $K$ ngoài đường chéo thỏa mãn điều kiện Hörmander với cùng hằng số $A$.

1. Với $f \in L^1 \cap L^2$ và $\alpha > 0$,
$$ |\{|Tf| > \alpha\}| \le \frac{C_n A}{\alpha} \lVert f \rVert_1 , \qquad C_n = 2^{n+2} + (2 \sqrt n)^n + 4 . $$ {#eq:hcz-weak}
Vậy theo @lem:hcz-extension, $T$ được xác định trên $L^1(\mathbb{R}^n)$, với cùng cận đó.
2. Với $1 < p < 2$ có một hằng số $C(n, p)$ sao cho $\lVert Tf \rVert_p \le C(n, p) \, A \, \lVert f \rVert_p$ với $f \in L^p(\mathbb{R}^n)$.
3. Giả sử $K(y, x)$ cũng thỏa mãn điều kiện Hörmander với hằng số $A$. Khi đó với mỗi $p$ mà $1 < p < \infty$,
$$ \lVert Tf \rVert_p \le C_n \, A \max(p, p') \, \lVert f \rVert_p \qquad (f \in L^2 \cap L^p) , $$ {#eq:hcz-weak-lp}
với một hằng số $C_n$ lớn hơn. Vậy $T$ có đúng một thác triển liên tục lên $L^p(\mathbb{R}^n)$.
:::

Trong phần 2, $Tf$ được xác định vì $L^p \subseteq L^1 + L^2$: thác triển lên $L^1$ và toán tử trên $L^2$ trùng nhau trên $L^1 \cap L^2$, nên $T(f_1 + f_2) = Tf_1 + Tf_2$ không phụ thuộc vào cách chọn các phần. Các thác triển trong các phần 1 đến 3 trùng nhau trên $L^p \cap L^q$ với $1 \le p, q < \infty$. Với $f$ thuộc cả hai không gian, cho $f_i = f$ ở nơi $|x| \le i$ và $|f(x)| \le i$, và $f_i = 0$ ở nơi khác. Khi đó $f_i \in L^2$, và $f_i \to f$ theo cả hai chuẩn. Vậy $Tf_i$ tiến tới cả hai giá trị của $Tf$ theo độ đo. Ta viết $Tf$ cho tất cả các thác triển này.

Trong phần 1, phần tốt được xử lý bằng cận trên $L^2$. Với phần xấu ta bỏ đi một tập quanh các hình lập phương, một tập nhỏ, và ở ngoài tập này ta dùng @eq:hcz-subtract.

::: proof
Ta có thể chia $T$ và $K$ cho $A$. Vậy cho $A = 1$.

*Phần 1.* Cho $f = g + b$ là phân tích của @thm:hcz-decomposition ở độ cao $\alpha$. Khi đó $Tf = Tg + Tb$, và
$$ |\{|Tf| > \alpha\}| \le |\{|Tg| > \tfrac\alpha2\}| + |\{|Tb| > \tfrac\alpha2\}| . $$
Với phần tốt, cận trên $L^2$ cho
$$ |\{|Tg| > \tfrac\alpha2\}| \le \frac{4}{\alpha^2} \lVert Tg \rVert_2^2 \le \frac{4}{\alpha^2} \lVert g \rVert_2^2 \le \frac{2^{n+2}}{\alpha} \lVert f \rVert_1 . $$

*Một phần xấu.* Gọi $z_k$ là tâm của $Q_k$ và $\ell_k$ là cạnh của nó. Gọi $Q_k^*$ là hình lập phương đóng có tâm $z_k$ và cạnh $2 \sqrt n \, \ell_k$. Với $y \in Q_k$ và $x \notin Q_k^*$ ta có $|y - z_k| \le \frac{\sqrt n}{2} \ell_k$ và $|x - z_k| > \sqrt n \, \ell_k$, nên $|x - z_k| > 2 |y - z_k|$. Vì $f \in L^2$, phần 4 của @thm:hcz-decomposition cho thấy $b_k \in L^2$. Ngoài ra $b_k = 0$ ở ngoài bao đóng của $Q_k$, một tập compact nằm trong $Q_k^*$. Vậy @eq:hcz-off-diagonal đúng cho $b_k$ tại hầu khắp $x \notin Q_k^*$. Ta trừ đi $K(x, z_k) \int b_k \, dy = 0$ và dùng định lý Tonelli:
$$ \int_{\mathbb{R}^n \setminus Q_k^*} |Tb_k| \, dx \le \int_{Q_k} |b_k(y)| \int_{|x - z_k| > 2|y - z_k|} |K(x, y) - K(x, z_k)| \, dx \, dy \le \lVert b_k \rVert_1 . $$ {#eq:hcz-bad-part}

*Mọi phần xấu.* Theo phần 4 của @thm:hcz-decomposition tổng $b = \sum_k b_k$ hội tụ trong $L^2$. Vậy $Tb = \sum_k Tb_k$ trong $L^2$, và một dãy con của các tổng riêng hội tụ tới $Tb$ hầu khắp nơi (@prop:lsp-riesz-subsequence). Do đó $|Tb| \le \sum_k |Tb_k|$ hầu khắp nơi. Cho $G = \bigcup_k Q_k^*$. Khi đó
$$ |G| \le (2 \sqrt n)^n \sum_k |Q_k| \le \frac{(2 \sqrt n)^n}{\alpha} \lVert f \rVert_1 , \qquad \int_{\mathbb{R}^n \setminus G} |Tb| \, dx \le \sum_k \lVert b_k \rVert_1 \le 2 \lVert f \rVert_1 . $$
Vậy phần của $\{|Tb| > \frac\alpha2\}$ nằm ngoài $G$ có độ đo không quá $\frac4\alpha \lVert f \rVert_1$. Tổng của ba cận là phần 1.

*Phần 2.* Toán tử $T$ tuyến tính trên $L^1 + L^2$. Nó có kiểu yếu $(1, 1)$ với hằng số $C_n$ và có kiểu $(2, 2)$ với hằng số $1$. Bây giờ @thm:hip-marcinkiewicz với $p_0 = q_0 = 1$ và $p_1 = q_1 = 2$ cho $\lVert Tf \rVert_p \le C(n, p) \lVert f \rVert_p$ với
$$ C(n, p) = 2 C_n \Big( \frac{p}{p - 1} + \frac{p}{2 - p} \Big)^{1/p} = 2 C_n \Big( \frac{p}{(p - 1)(2 - p)} \Big)^{1/p} . $$ {#eq:hcz-constant}
Với $1 < p \le \frac32$ dấu ngoặc cuối không quá $\frac{3}{p - 1}$, nên $C(n, p) \le \frac{6 C_n}{p - 1} \le 6 C_n \, p'$.

*Phần 3.* Chuyển vị $T'$ của $T$ là toán tử trên $L^2$ với
$$ \int (Tf) \, h \, dx = \int f \, (T'h) \, dx \qquad (f, h \in L^2) . $$ {#eq:hcz-transpose}
Đó là $T'h = \overline{T^{\mathsf a} \bar h}$ với [[hilbert-adjoint|toán tử liên hợp]] $T^{\mathsf a}$, nên chuẩn của nó trên $L^2$ không quá $1$. Cho $h \in L^2$ bằng $0$ ngoài một tập compact $E$, và cho $F$ là một tập compact với $F \cap E = \emptyset$. Với mỗi $f \in L^2$ bằng $0$ ngoài $F$, cả hai vế của @eq:hcz-transpose là $\int_F f(y) \int_E K(x, y) h(x) \, dx \, dy$, vì $K$ bị chặn trên $E \times F$ và định lý Fubini áp dụng được. Vậy $T'h(y) = \int K(x, y) h(x) \, dx$ với hầu khắp $y \in F$. Phần bù của $E$ là một hợp đếm được các tập $F$ như vậy. Do đó $T'$ có nhân $K(y, x)$ ngoài đường chéo, và phần 1 và phần 2 đúng cho $T'$.

Cho $p \ge 3$, nên $p' \le \frac32$. Với $f \in L^2 \cap L^p$ và một hàm đơn giản $h$ bằng $0$ ngoài một tập có độ đo hữu hạn,
$$ \Big| \int (Tf) \, h \, dx \Big| = \Big| \int f \, (T'h) \, dx \Big| \le \lVert f \rVert_p \lVert T'h \rVert_{p'} \le \frac{6 C_n}{p' - 1} \lVert f \rVert_p \lVert h \rVert_{p'} . $$
Theo @lem:hip-converse, $\lVert Tf \rVert_p \le 6 C_n (p - 1) \lVert f \rVert_p$. Vì $L^2 \cap L^p$ trù mật trong $L^p$, thác triển lên $L^p$ tồn tại và duy nhất (@thm:cmpl-extension).

Với $\frac32 < p < 3$ ta nội suy một lần nữa. Toán tử $T$ tuyến tính trên $L^{4/3} + L^4$ (cắt $f$ ở một độ cao: cả hai phần thuộc $L^2$ nếu chính $f$ cũng vậy). Thật vậy, trên $L^{4/3} \cap L^4$, vốn nằm trong $L^2$, cả hai định nghĩa của $T$ là toán tử trên $L^2$. Theo các trường hợp trên, $T$ có kiểu $(\frac43, \frac43)$ và có kiểu $(4, 4)$ với hằng số $24 C_n$. Vậy @thm:hip-marcinkiewicz cho hằng số $2 \big( \frac{p}{p - 4/3} + \frac{p}{4 - p} \big)^{1/p} \cdot 24 C_n$. Số này không quá $2 \cdot 12 \cdot 24 C_n$ với các $p$ này.
:::

Hằng số trong phần 3 có độ lớn đúng ở cả hai đầu. Với $H$ khối $1_{[0, 1]}$ cho thấy nó phải tăng ít nhất như $\frac{1}{p - 1}$ khi $p \to 1$, vì $|H 1_{[0, 1]}| \ge \frac{1}{\pi x}$ với $x > 1$ và $\big( \int_1^\infty x^{-p} dx \big)^{1/p} = (p - 1)^{-1/p}$. Theo đối ngẫu nó tăng ít nhất như $p$ khi $p \to \infty$.

Các chương sau thường dùng công thức với nhân cho các hàm chỉ thuộc $L^p$ và không có giá compact.

::: proposition prop:hcz-kernel-formula (Nhân với các hàm trong $L^p$) {lean="none: new; Mathlib has no operators with singular kernels"}
Cho $T$ là một toán tử Calderón-Zygmund với nhân $K$. Cho $1 \le p < \infty$ và cho $f \in L^p(\mathbb{R}^n)$ bằng $0$ hầu khắp nơi trên một tập mở $U$. Khi đó với hầu khắp $x \in U$ tích phân $\int K(x, y) f(y) \, dy$ hội tụ tuyệt đối và bằng $Tf(x)$.
:::

::: proof
Cho $f_i = f$ ở nơi $|x| \le i$ và $|f(x)| \le i$, và $f_i = 0$ ở nơi khác. Hàm $f_i$ thuộc $L^2$, và sai khác một tập có độ đo không thì nó bằng $0$ ngoài tập compact $\{|x| \le i\} \setminus U$. Theo @eq:hcz-off-diagonal hầu khắp $x \in U$ thỏa mãn $Tf_i(x) = \int K(x, y) f_i(y) \, dy$ với mọi $i$. Cho $x$ là một điểm như vậy, và cho $d > 0$ với $B_d(x) \subseteq U$. Hàm $y \mapsto |x - y|^{-n}$ trên $\{|x - y| \ge d\}$ bị chặn, và nó thuộc $L^{p'}$. Vậy $\int |K(x, y)| |f(y)| \, dy < \infty$ theo bất đẳng thức Hölder, và hội tụ bị trội cho $Tf_i(x) \to \int K(x, y) f(y) \, dy$. Mặt khác $f_i \to f$ trong $L^p$. Vậy $Tf_i \to Tf$ trong $L^p$ với $p > 1$ và theo độ đo với $p = 1$, và một dãy con hội tụ hầu khắp nơi.
:::

::: check chk:hcz-weak
1. Chứng minh của phần 1 dùng $\int b_k \, dx = 0$ một lần. Ở đâu? Tổng theo $k$ sẽ cho gì nếu không có điều đó?
2. Cho $T$ là phép nhân với một hàm bị chặn $a$. Tìm $K$, và kiểm tra phần 1 của @thm:hcz-weak một cách trực tiếp.
3. Vì sao chứng minh bắt đầu với $f \in L^1 \cap L^2$ chứ không phải với $f \in L^1$?
:::
