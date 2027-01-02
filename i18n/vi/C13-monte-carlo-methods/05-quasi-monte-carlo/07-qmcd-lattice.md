---
title: "Các quy tắc dàn"
source: content/C13-monte-carlo-methods/05-quasi-monte-carlo/07-qmcd-lattice.md
source_hash: "faa7f3b7"
translator: agent
reviewed_by: ""
---

Các quy tắc cho đến giờ có sai số bậc $(\log n)^d/n$ với mọi hàm có biến phân bị chặn. Với các hàm tuần hoàn, có một họ tập điểm thứ hai với một công thức sai số chính xác. Các điểm là các bội của một vectơ modulo 1, và sai số là một tổng các hệ số Fourier trên một dàn.

## Các dàn hạng 1

::: definition def:qmcd-rank-one-lattice (Quy tắc dàn hạng 1) {lean="none: not in Mathlib"}
Cho $n \ge 2$ và $z \in \{1, \dots, n - 1\}^d$. Ta gọi quy tắc $Q_n$ với các điểm

$$ x_k = \Big\{ \frac{k z}{n} \Big\} , \qquad k = 0, 1, \dots, n - 1 , $$

là **quy tắc dàn hạng 1** với $n$ điểm và vectơ sinh $z$, trong đó $\{y\}$ lấy phần lẻ của mỗi tọa độ của $y$.
:::

Các điểm là các bội của $x_1 = z/n$ trên xuyến $[0, 1)^d$, nên chúng tạo thành một nhóm với phép cộng modulo 1. Khi $d = 2$, các dàn Fibonacci là một lựa chọn tốt: với các số Fibonacci $F_k$, lấy $n = F_k$ và $z = (1, F_{k-1})$. @fig:qmcd-lattice cho thấy dàn với $n = 55$ và $z = (1, 34)$.

Với một hàm khả tích $f$ trên $[0, 1]^d$ và $h \in \mathbb{Z}^d$, hệ số Fourier là $\hat{f}(h) = \int_{[0,1]^d} f(x) e^{-2 \pi i h \cdot x} \, dx$, với $h \cdot x = h_1 x_1 + \dots + h_d x_d$. Trong $e^{2 \pi i h \cdot x}$, ở đây và trong @sec:qmcd-randomized, chữ $\pi$ là số $3.14159\ldots$, không phải phân phối đều.

::: proposition prop:qmcd-character-sum (Tổng đặc trưng) {lean="none: not in Mathlib; the case d = 1 follows from geom_sum_eq and Complex.exp_eq_one_iff, for the planned Math3/C13/Ch05QuasiMonteCarlo.lean"}
Với $h \in \mathbb{Z}^d$,

$$ \frac{1}{n} \sum_{k=0}^{n-1} e^{2 \pi i k \, h \cdot z/n} = \begin{cases} 1 & \text{nếu } h \cdot z \equiv 0 \pmod{n} , \\ 0 & \text{trong trường hợp còn lại.} \end{cases} $$
:::

::: proof
Đặt $w = e^{2 \pi i \, h \cdot z/n}$. Tổng là $\frac{1}{n} \sum_{k<n} w^k$. Nếu $n$ chia hết $h \cdot z$ thì $w = 1$ và tổng bằng $1$. Nếu không thì $w \ne 1$, vì $e^{2 \pi i y} = 1$ chỉ khi $y \in \mathbb{Z}$. Nhưng $w^n = e^{2 \pi i \, h \cdot z} = 1$, nên $\sum_{k<n} w^k = (w^n - 1)/(w - 1) = 0$.
:::

Vì $e^{2 \pi i h \cdot \{y\}} = e^{2 \pi i h \cdot y}$ với $h$ nguyên, tổng này cũng là quy tắc $Q_n$ áp dụng cho hàm $e^{2 \pi i h \cdot x}$. Vậy quy tắc tính đúng tích phân của hàm này, trừ khi $h$ thuộc tập

$$ L^\perp = \{ h \in \mathbb{Z}^d : h \cdot z \equiv 0 \pmod{n} \} , $$

và $h \ne 0$. Ta gọi $L^\perp$ là dàn đối ngẫu của quy tắc.

::: proposition prop:qmcd-lattice-error (Sai số của một quy tắc dàn) {lean="none: not in Mathlib"}
Cho $f(x) = \sum_{h \in \mathbb{Z}^d} \hat{f}(h) e^{2 \pi i h \cdot x}$ với mọi $x \in [0, 1]^d$, với $\sum_h \lvert \hat{f}(h) \rvert < \infty$. Khi đó quy tắc dàn hạng 1 có sai số

$$ Q_n(f) - \pi(f) = \sum_{h \in L^\perp \setminus \{0\}} \hat{f}(h) . $$
:::

::: proof
Chuỗi hội tụ tuyệt đối và đều, nên ta có thể lấy tích phân từng số hạng. Vì $\int_{[0,1]^d} e^{2 \pi i h \cdot x} \, dx$ bằng $1$ khi $h = 0$ và bằng $0$ trong trường hợp còn lại, nên $\pi(f) = \hat{f}(0)$. Quy tắc là một tổng hữu hạn, nên

$$ Q_n(f) = \sum_{h \in \mathbb{Z}^d} \hat{f}(h) \, \frac{1}{n} \sum_{k=0}^{n-1} e^{2 \pi i k \, h \cdot z/n} = \sum_{h \in L^\perp} \hat{f}(h) , $$

theo @prop:qmcd-character-sum. Trừ đi $\hat{f}(0)$.
:::

Vậy dàn là tốt khi $L^\perp$ không có vectơ khác không nào nhỏ, vì với một hàm trơn $f$, các hệ số $\hat{f}(h)$ chỉ lớn khi $h$ nhỏ. Một thước đo cổ điển khi $d = 2$ là chỉ số Zaremba $\rho = \min \{ \max(1, \lvert h_1 \rvert) \max(1, \lvert h_2 \rvert) : h \in L^\perp \setminus \{0\} \}$ [@zaremba1968]. Với $n = 55$ và $z = (1, 34)$, vectơ $(21, 1)$ thuộc $L^\perp$, vì $21 + 34 = 55$, và chương trình tìm được $\rho = 21$. Với vectơ xấu $z = (1, 1)$, cả 55 điểm nằm trên đường chéo, $(-1, 1) \in L^\perp$ và $\rho = 1$.

::: figure fig:qmcd-lattice {fig=c13-qmcd-lattice width=0.85}
Bên trái: dàn Fibonacci với $n = 55$ và $z = (1, 34)$. Bên phải: dàn đối ngẫu $L^\perp$ trong cửa sổ $[-25, 25]^2$, với gốc tọa độ vẽ rỗng. Mọi vectơ đối ngẫu khác không có $\max(1, \lvert h_1 \rvert) \max(1, \lvert h_2 \rvert) \ge 21$, nên quy tắc tính đúng tích phân của mọi tần số thấp.
:::

## Không gian Korobov có trọng

Để so sánh các vectơ sinh, ta cần một lớp hàm và sai số xấu nhất trên lớp đó. Ta dùng không gian Korobov có trọng của Dick, Kuo và Sloan [@dick2013, Section 5.8], với trọng số dạng tích. Cho $\alpha > 1/2$ là độ trơn và $\gamma_1 \ge \gamma_2 \ge \dots > 0$ là các trọng số. Với $h \in \mathbb{Z}^d$, đặt

$$ r(h) = \prod_{j : h_j \ne 0} \frac{\lvert h_j \rvert^{2\alpha}}{\gamma_j} , $$

với $r(0) = 1$. Không gian $H$ gồm các hàm $f = \sum_h \hat{f}(h) e^{2 \pi i h \cdot x}$ có $\lVert f \rVert^2 = \sum_h r(h) \lvert \hat{f}(h) \rvert^2 < \infty$. Một $\gamma_j$ nhỏ làm cho sự phụ thuộc của $f$ vào $x_j$ trở nên đắt, nên các hàm của $H$ có chuẩn không quá $1$ chỉ phụ thuộc ít vào $x_j$. Với $\alpha$ nguyên, chuẩn này kiểm soát $\alpha$ đạo hàm theo mỗi tọa độ.

Sai số xấu nhất của quy tắc là $e_n(z) = \sup \{ \lvert Q_n(f) - \pi(f) \rvert : \lVert f \rVert \le 1 \}$. Theo @prop:qmcd-lattice-error và bất đẳng thức Cauchy-Schwarz,

$$ \Big\lvert \sum_{h \in L^\perp \setminus \{0\}} \hat{f}(h) \Big\rvert \le \Big( \sum_h r(h) \lvert \hat{f}(h) \rvert^2 \Big)^{1/2} \Big( \sum_{h \in L^\perp \setminus \{0\}} \frac{1}{r(h)} \Big)^{1/2} . $$

Cùng bất đẳng thức đó với mọi $h$ chỉ ra rằng $\sum_h \lvert \hat{f}(h) \rvert < \infty$, vì $\sum_h 1/r(h) = \prod_j (1 + 2 \zeta(2\alpha) \gamma_j)$ hữu hạn; ở đây $\zeta(t) = \sum_{k \ge 1} k^{-t}$ với $t > 1$. Dấu bằng xảy ra khi $\hat{f}(h) = c/r(h)$ trên $L^\perp \setminus \{0\}$ và $\hat{f} = 0$ ở những nơi khác. Vậy

$$ e_n^2(z) = \sum_{h \in L^\perp \setminus \{0\}} \frac{1}{r(h)} = -1 + \frac{1}{n} \sum_{k=0}^{n-1} \prod_{j=1}^d \Big( 1 + \gamma_j \sum_{h \ne 0} \frac{e^{2 \pi i h k z_j/n}}{\lvert h \rvert^{2\alpha}} \Big) , \tag{1} $$

trong đó dạng thứ hai khai triển tích và dùng @prop:qmcd-character-sum [@dick2013, Section 5.8]. Với $\alpha = 1$, tổng bên trong có một công thức tường minh [@dick2013, (5.6), (5.7)]:

$$ \omega(x) = \sum_{h \ne 0} \frac{e^{2 \pi i h x}}{h^2} = 12 \, \zeta(2) \Big( x^2 - x + \frac{1}{6} \Big) , \qquad 0 \le x \le 1 . $$

Vậy với $\alpha = 1$, (1) tốn $O(nd)$ phép tính. Hàm $f^\star(x) = \prod_j (1 + \gamma_j \omega(x_j))$ có $\hat{f^\star}(h) = 1/r(h)$, nên sai số của quy tắc trên $f^\star$ đúng bằng $e_n^2(z)$. Với $n = 55$, $\alpha = 1$ và $\gamma_1 = \gamma_2 = 1$, chương trình tìm được $e_n^2 = 0.038148$ với $z = (1, 34)$ và $e_n^2 = 2.173976$ với $z = (1, 1)$.

## Cách dựng từng thành phần

Có $(n - 1)^d$ vectơ sinh, quá nhiều để tìm hết. Cách dựng tiếp theo chọn từng tọa độ một.

::: definition def:qmcd-cbc (Cách dựng từng thành phần) {lean="none: not in Mathlib"}
Trong **cách dựng từng thành phần** (component-by-component construction), ta đặt $z_1 = 1$. Với $s = 2, \dots, d$, ta giữ $z_1, \dots, z_{s-1}$ và chọn $z_s \in \{1, \dots, n - 1\}$ làm nhỏ nhất bình phương sai số xấu nhất $e_{n,s}^2(z_1, \dots, z_s)$ của quy tắc trong $s$ tọa độ đầu.
:::

Theo (1), nếu ta lưu các tích theo các tọa độ trước, thì một bước tốn $O(n^2)$ phép tính, nên cả cách dựng tốn $O(d n^2)$. Một phiên bản nhanh dùng phép biến đổi Fourier nhanh tốn $O(d n \log n)$ [@dick2013, Section 5.5]. Định lý tiếp theo là trường hợp $n$ nguyên tố và trọng số dạng tích của [@dick2013, Theorem 5.12].

::: theorem thm:qmcd-cbc (Cận sai số của cách dựng từng thành phần) {lean="none: not in Mathlib"}
Cho $n$ nguyên tố, $\alpha > 1/2$, và cho $z$ đến từ cách dựng từng thành phần. Khi đó với mọi $s \le d$ và mọi $\lambda \in (1/(2\alpha), 1]$,

$$ e_{n,s}^2(z_1, \dots, z_s) \le \Big( \frac{1}{n - 1} \Big( \prod_{j=1}^s \big( 1 + 2 \zeta(2\alpha\lambda) \gamma_j^\lambda \big) - 1 \Big) \Big)^{1/\lambda} . $$
:::

::: proof
*Kế hoạch.* Dùng quy nạp theo $s$. Tọa độ mới thêm một số hạng $\theta(z_s)$ vào bình phương sai số, và $z_s$ được chọn làm số hạng này nhỏ nhất, nên $\theta(z_s)^\lambda$ không quá trung bình của nó trên mọi $z_s$. Chặn trung bình bằng tổng đặc trưng, bằng cách tách các tần số $h_s$ thành các bội của $n$ và phần còn lại; với $n$ nguyên tố, phần còn lại trải đều trên các số dư. Bất đẳng thức $(\sum_k c_k)^\lambda \le \sum_k c_k^\lambda$ với $c_k \ge 0$ và $\lambda \le 1$ đưa các tổng về dạng đã phát biểu.

Ta dùng bất đẳng thức $(\sum_k c_k)^\lambda \le \sum_k c_k^\lambda$ với $c_k \ge 0$ và $\lambda \in (0, 1]$. Nó đúng vì cả hai vế là thuần nhất bậc $\lambda$, và khi $\sum_k c_k = 1$, mỗi $c_k \le 1$ cho $c_k^\lambda \ge c_k$. Với $u \subseteq \{1, \dots, s\}$, viết $\gamma_u = \prod_{j \in u} \gamma_j$ và $\kappa = 2 \zeta(2 \alpha \lambda)$; số này hữu hạn vì $2\alpha\lambda > 1$. Khai triển $r(h)$ theo tập $u$ các tọa độ khác không của $h$, dạng thứ nhất của (1) trở thành

$$ e_{n,s}^2 = \sum_{\emptyset \ne u \subseteq \{1, \dots, s\}} \gamma_u \sum_{h \in (\mathbb{Z} \setminus \{0\})^u, \, h \cdot z_u \equiv 0} \ \prod_{j \in u} \lvert h_j \rvert^{-2\alpha} , $$

trong đó $h \cdot z_u = \sum_{j \in u} h_j z_j$ và $\equiv$ là modulo $n$. Khẳng định cần chứng minh là $e_{n,s}^{2\lambda} \le \frac{1}{n-1} \sum_{\emptyset \ne u \subseteq \{1, \dots, s\}} \gamma_u^\lambda \kappa^{\lvert u \rvert}$, và đó chính là định lý, vì tổng này bằng $\prod_{j \le s} (1 + \kappa \gamma_j^\lambda) - 1$.

*Trường hợp $s = 1$.* Ở đây $z_1 = 1$, và $h_1 \equiv 0$ nghĩa là $h_1 = mn$ với $m \ne 0$. Vậy $e_{n,1}^2 = \gamma_1 \cdot 2\zeta(2\alpha) n^{-2\alpha}$. Theo bất đẳng thức trên, $(2 \zeta(2\alpha))^\lambda = (\sum_{h \ne 0} \lvert h \rvert^{-2\alpha})^\lambda \le \kappa$, và $n^{2\alpha\lambda} > n > n - 1$. Vậy $e_{n,1}^{2\lambda} \le \gamma_1^\lambda \kappa/(n - 1)$.

*Bước từ $s - 1$ sang $s$.* Tách tổng theo $u$ tùy theo $s \in u$ hay không: $e_{n,s}^2 = e_{n,s-1}^2 + \theta(z_s)$, trong đó với $s \in u$ ta viết $v = u \setminus \{s\}$ và

$$ \theta(z_s) = \sum_{s \in u} \gamma_u \sum_{h_s \ne 0} \lvert h_s \rvert^{-2\alpha} \, T_v(-h_s z_s) , \qquad T_v(c) = \sum_{h \in (\mathbb{Z} \setminus \{0\})^v, \, h \cdot z_v \equiv c} \ \prod_{j \in v} \lvert h_j \rvert^{-2\alpha} . $$

Với $v = \emptyset$, $T_\emptyset(c)$ bằng $1$ nếu $c \equiv 0$ và bằng $0$ trong trường hợp còn lại. Cách dựng làm nhỏ nhất $e_{n,s}^2$, nên nó làm nhỏ nhất $\theta$. Giá trị nhỏ nhất không quá trung bình, nên khi áp dụng bất đẳng thức trên cho mọi số hạng của $\theta$, ta có

$$ \theta(z_s)^\lambda \le \frac{1}{n-1} \sum_{y=1}^{n-1} \theta(y)^\lambda \le \sum_{s \in u} \gamma_u^\lambda \sum_{h_s \ne 0} \lvert h_s \rvert^{-2\alpha\lambda} \, \frac{1}{n-1} \sum_{y=1}^{n-1} T_v^{(\lambda)}(-h_s y) , $$

trong đó $T_v^{(\lambda)}$ là $T_v$ với $2\alpha$ thay bằng $2\alpha\lambda$. Bây giờ tách $h_s$.

- Nếu $n$ chia hết $h_s$ thì $T_v^{(\lambda)}(-h_s y) = T_v^{(\lambda)}(0)$ với mọi $y$, và $\sum_{h_s = mn, \, m \ne 0} \lvert h_s \rvert^{-2\alpha\lambda} = \kappa n^{-2\alpha\lambda} \le \kappa/(n - 1)$.
- Nếu $n$ không chia hết $h_s$ thì $y \mapsto -h_s y$ là một song ánh của các số dư khác không modulo $n$, vì $n$ nguyên tố. Vậy trung bình theo $y$ là $\frac{1}{n-1} \sum_{c=1}^{n-1} T_v^{(\lambda)}(c)$, và tổng của $\lvert h_s \rvert^{-2\alpha\lambda}$ trên các $h_s$ này không quá $\kappa$.

Cả hai phần cùng nhau cho nhiều nhất $\frac{\kappa}{n-1} \sum_{c=0}^{n-1} T_v^{(\lambda)}(c)$. Tổng cuối chạy qua mọi $h \in (\mathbb{Z} \setminus \{0\})^v$ không có điều kiện nào, nên nó bằng $\kappa^{\lvert v \rvert}$. Do đó $\theta(z_s)^\lambda \le \frac{1}{n-1} \sum_{s \in u} \gamma_u^\lambda \kappa^{\lvert u \rvert}$. Cuối cùng, theo bất đẳng thức trên và giả thiết quy nạp,

$$ e_{n,s}^{2\lambda} \le e_{n,s-1}^{2\lambda} + \theta(z_s)^\lambda \le \frac{1}{n-1} \sum_{\emptyset \ne u \subseteq \{1, \dots, s-1\}} \gamma_u^\lambda \kappa^{\lvert u \rvert} + \frac{1}{n-1} \sum_{s \in u \subseteq \{1, \dots, s\}} \gamma_u^\lambda \kappa^{\lvert u \rvert} . $$

Hai tổng cùng nhau chạy qua mọi $u \subseteq \{1, \dots, s\}$ khác rỗng, và đó là khẳng định với $s$.
:::

Lấy $\lambda$ gần $1/(2\alpha)$. Khi đó cận có bậc $n^{-1/\lambda}$, gần $n^{-2\alpha}$ với $e_n^2$ và gần $n^{-\alpha}$ với $e_n$. Hằng số không phụ thuộc vào $d$ khi $\sum_j \gamma_j^\lambda < \infty$, vì khi đó tích hội tụ khi $d \to \infty$. Đây là kết quả đầu tiên trong chương này mà cận sai số không tăng theo số chiều. Với $n = 31$, $d = 4$, $\alpha = 1$ và $\gamma_j = 1/j^2$, chương trình tìm được $z = (1, 12, 7, 5)$ với $e_{31,4}^2 = 0.127999$. Cận của @thm:qmcd-cbc tại $\lambda = 1$ là $0.395705$. Một phép tìm đầy đủ trên cả $30^3$ vectơ có $z_1 = 1$ cho cùng giá trị nhỏ nhất, tại 8 vectơ $(1, \pm 12, \pm 7, \pm 5)$ modulo 31.

::: pitfall pit:qmcd-lattice-periodic (Các quy tắc dàn cần hàm dưới dấu tích phân tuần hoàn)
Công thức sai số cần một chuỗi Fourier hội tụ tuyệt đối. Một hàm trơn $f$ nhận các giá trị khác nhau trên hai mặt đối diện của hình lập phương có các hệ số chỉ giảm như $1/\lvert h_j \rvert$, và quy tắc mất bậc cao của nó. Hãy làm cho $f$ tuần hoàn bằng một phép đổi biến [@dick2013, Section 5.10], hoặc dùng một phép dịch ngẫu nhiên (@sec:qmcd-randomized). Với $f$ không tuần hoàn có các đạo hàm riêng hỗn hợp cấp một bình phương khả tích, một quy tắc dàn theo cách dựng từng thành phần, được dịch ngẫu nhiên, có sai số bình phương trung bình bậc gần $n^{-2}$ [@dick2013, Theorem 5.8].
:::

::: check chk:qmcd-lattice

1. Liệt kê các điểm của quy tắc dàn với $n = 5$ và $z = (1, 2)$, và tìm một $h \in L^\perp$ khác không có các thành phần nhỏ.
2. Vì sao quy tắc với $z = (1, 1)$ tính sai tích phân của phần thực của $e^{2 \pi i (x_1 - x_2)}$?
3. Trong chứng minh của @thm:qmcd-cbc, giả thiết $n$ nguyên tố được dùng ở đâu?
:::
