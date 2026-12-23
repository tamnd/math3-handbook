---
title: Phổ khác rỗng
source: content/N7-functional-analysis/08-spectrum/04-sptr-nonempty.md
source_hash: "1ec62bf5"
translator: agent
reviewed_by: ""
---

Một ma trận phức có một trị riêng, vì đa thức đặc trưng của nó có một nghiệm. Một toán tử không có đa thức đặc trưng, và @ex:sptr-shift-no-eigenvalue cho thấy nó không nhất thiết có trị riêng. Mục này chứng minh rằng phổ của nó vẫn khác rỗng. Chứng minh gồm bốn bước, và từ giải tích phức nó chỉ dùng định lý Green của N2. Trong mục này $X$ là một không gian Banach phức với $X \ne \{0\}$, và $T \in B(X)$.

## Bước 1: đẳng thức giải thức

::: proposition prop:sptr-resolvent-identity (Đẳng thức giải thức)
Cho $z$ và $w$ thuộc tập giải của $T$. Khi đó
$$ R(z) - R(w) = (w - z) \, R(z) R(w) , $$ {#eq:sptr-resolvent-identity}
và $R(z) R(w) = R(w) R(z)$.
:::

::: proof
Chèn $(w - T) R(w) = I$ vào bên phải và $R(z) (z - T) = I$ vào bên trái:
$$ R(z) - R(w) = R(z) \big( (w - T) - (z - T) \big) R(w) = (w - z) \, R(z) R(w) . $$
Đổi chỗ $z$ và $w$. Ta được $R(w) - R(z) = (z - w) R(w) R(z)$. Cộng hai đẳng thức lại, ta được $0 = (w - z) \big( R(z) R(w) - R(w) R(z) \big)$, nên hai tích bằng nhau khi $z \ne w$. Khi $z = w$ thì không có gì phải chứng minh.
:::

::: lean prop:sptr-resolvent-identity
:::

Chia @eq:sptr-resolvent-identity cho $z - w$, và cho $z \to w$. Vì giải thức liên tục (@thm:sptr-closed-bounded),
$$ \frac{R(z) - R(w)}{z - w} = - R(z) R(w) \to - R(w)^2 . $$
Vậy giải thức có đạo hàm phức, với giá trị trong $B(X)$.

## Bước 2: các phương trình Cauchy-Riemann

Ta biến các toán tử thành các số. Cố định $x \in X$ và một phiếm hàm bị chặn $f \in X^*$, và đặt $g(z) = f(R(z) x)$ trên tập giải. Viết $z = s + i t$ với $s, t$ thực. Một hàm $h$ của $z$ thỏa các phương trình Cauchy-Riemann nếu $\partial h/\partial t = i \, \partial h/\partial s$.

::: lemma lem:sptr-cauchy-riemann (Giải thức thỏa các phương trình Cauchy-Riemann)
1. Hàm $g(z) = f(R(z) x)$ có các đạo hàm riêng liên tục trên tập giải của $T$, với
$$ \frac{\partial g}{\partial s} = - f \big( R(z)^2 x \big) , \qquad \frac{\partial g}{\partial t} = - i \, f \big( R(z)^2 x \big) = i \, \frac{\partial g}{\partial s} . $$
2. Cho $h$ có các đạo hàm riêng liên tục trên một tập mở $\Omega$, với $\partial h/\partial t = i \, \partial h/\partial s$. Cho $0 < r_1 < r_2$, và giả sử $\Omega$ chứa hình vành khăn đóng $r_1 \le |z| \le r_2$. Khi đó các giá trị trung bình
$$ m(r) = \frac{1}{2 \pi} \int_0^{2\pi} h(r e^{i\theta}) \, d\theta $$
tại $r = r_1$ và tại $r = r_2$ bằng nhau.
:::

::: proof
Với phần 1, áp dụng $f$ cho @eq:sptr-resolvent-identity, tại $z = w + \tau$ và tại $z = w + i \tau$, khi số thực $\tau \to 0$:
$$ \frac{g(w + \tau) - g(w)}{\tau} = - f \big( R(w + \tau) R(w) x \big) , \qquad \frac{g(w + i \tau) - g(w)}{\tau} = - i \, f \big( R(w + i \tau) R(w) x \big) . $$
Theo tính liên tục của $R$, các tỉ số này dần tới $- f(R(w)^2 x)$ và tới $- i f(R(w)^2 x)$. Các đạo hàm riêng liên tục, vì $|f(R(z)^2 x) - f(R(w)^2 x)| \le \lVert f \rVert \lVert R(z)^2 - R(w)^2 \rVert \lVert x \rVert$.

Với phần 2, tập mở $\Omega' = \Omega \setminus \{0\}$ chứa hình vành khăn $\Gamma = \{ z : r_1 \le |z| \le r_2 \}$. Đặt $\varphi(z) = h(z)/z$ trên $\Omega'$. Hàm $1/z$ thỏa các phương trình Cauchy-Riemann, và quy tắc tích cho $\partial_t \varphi = (\partial_t h)/z + h \, \partial_t (1/z) = i \, \partial_s \varphi$. Xét trường $(P, Q) = (- i \varphi, \varphi)$ trên $\Omega'$. Rot của nó là
$$ \frac{\partial Q}{\partial s} - \frac{\partial P}{\partial t} = \partial_s \varphi + i \, \partial_t \varphi = \partial_s \varphi - \partial_s \varphi = 0 . $$
Trên đường tròn $C_r$ định hướng ngược chiều kim đồng hồ, $z = r e^{i\theta}$, $ds = - r \sin\theta \, d\theta$ và $dt = r \cos\theta \, d\theta$. Vậy $P \, ds + Q \, dt = - i \varphi (ds + i \, dt) = - i \varphi \cdot i z \, d\theta = h \, d\theta$. Áp dụng định lý Green (@thm:green-general) cho phần thực và phần ảo của trường, trên hình vành khăn, như trong @eq:green-annulus:
$$ 2 \pi \, m(r_2) - 2 \pi \, m(r_1) = \int_{C_{r_2}} P \, ds + Q \, dt - \int_{C_{r_1}} P \, ds + Q \, dt = \iint_\Gamma 0 \, dA = 0 . $$
:::

::: lean lem:sptr-cauchy-riemann
:::

Giá trị trung bình $m(r)$ là trung bình của $h$ trên đường tròn theo góc $\theta$. Nó không phải là tích phân chu tuyến $\int h \, dz$ của N5, nhưng phần 2 có vai trò đối với các giá trị trung bình giống như vai trò của định lý Cauchy trên một hình vành khăn đối với các tích phân chu tuyến. @fig:sptr-circles minh họa các đường tròn cho một ma trận.

::: example ex:sptr-means-diagonal (Giá trị trung bình cho một ma trận đường chéo)
Cho $T$ là ma trận đường chéo với các phần tử $1$ và $2$, cho $x = (1, 1)$, và cho $f(y) = y_1 + y_2$. Khi đó $g(z) = \frac{1}{z - 1} + \frac{1}{z - 2}$. Với $|z| = r > |a|$, chuỗi hình học $\frac{1}{z - a} = \sum_{n \ge 0} a^n z^{-n-1}$ hội tụ đều theo $\theta$, và mỗi số hạng có giá trị trung bình $0$. Với $r < |a|$, $\frac{1}{z - a} = - \sum_{n \ge 0} z^n a^{-n-1}$, với giá trị trung bình $-1/a$. Vậy $m(r) = -\frac32$ khi $0 < r < 1$, $m(r) = -\frac12$ khi $1 < r < 2$, và $m(r) = 0$ khi $r > 2$. Giá trị trung bình chỉ thay đổi tại nơi đường tròn cắt phổ.
:::

::: figure fig:sptr-circles {fig=n7-sptr-circles width=0.95}
Trái: phổ $\{1, 2\}$ của ma trận đường chéo của @ex:sptr-means-diagonal (các chấm), với các đường tròn tâm $0$ có bán kính $\frac12$, $\frac32$ và $\frac52$, và hình vành khăn $\frac54 \le |z| \le \frac74$ được tô màu. Phải: giá trị trung bình $m(r)$ của $g$ trên đường tròn bán kính $r$. Nó không đổi trên mỗi khoảng của $r$ mà ở đó hình vành khăn không chứa điểm nào của phổ.
:::

## Bước 3 và bước 4: các giới hạn của giá trị trung bình

::: theorem thm:sptr-nonempty (Phổ khác rỗng)
Cho $X \ne \{0\}$ là một không gian Banach phức, và cho $T \in B(X)$. Khi đó $\sigma(T)$ khác rỗng.
:::

::: proof
Giả sử $\sigma(T)$ rỗng, tức là tập giải là $\mathbb{C}$. Cố định $x \in X$ và $f \in X^*$, và đặt $g(z) = f(R(z) x)$. Theo @lem:sptr-cauchy-riemann, giá trị trung bình $m(r)$ của $g$ trên đường tròn bán kính $r$ là cùng một số $m$ với mọi $r > 0$.

Cho $r \to 0$. Hàm $g$ liên tục, nên nó liên tục đều trên đĩa $|z| \le 1$, và $g(r e^{i\theta}) \to g(0)$ đều theo $\theta$. Vậy $m = g(0) = f(R(0) x)$. Ở đây $R(0) = (-T)^{-1} = - T^{-1}$, nên $m = - f(T^{-1} x)$.

Cho $r \to \infty$. Với $r \ge 2 \lVert T \rVert$ và $|z| = r$, @eq:sptr-neumann cho $\lVert R(z) \rVert \le 1/(r - \lVert T \rVert) \le 2/r$. Vậy $|m| \le 2 \lVert f \rVert \lVert x \rVert / r$ với mọi $r$ đủ lớn, và $m = 0$.

Vậy $f(T^{-1} x) = 0$ với mọi $x \in X$ và $f \in X^*$. Lấy $x \ne 0$, phần tử này tồn tại vì $X \ne \{0\}$. Khi đó $T^{-1} x \ne 0$. Một phiếm hàm đạt chuẩn của Mục 4.3, ở dạng phức (@exr:hahn-complex-real), cho một $f \in X^*$ với $f(T^{-1} x) = \lVert T^{-1} x \rVert \ne 0$. Điều này mâu thuẫn.
:::

::: lean thm:sptr-nonempty
:::

Chứng minh cần đến vô hướng phức hai lần. Các phương trình Cauchy-Riemann so sánh các đạo hàm theo các hướng $1$ và $i$, và các đường tròn $r e^{i\theta}$ nằm trong mặt phẳng phức. Phép quay của Mục 8.1 cho thấy định lý sai với vô hướng thực. Mục 8.7 đưa ra một chứng minh ngắn hơn bằng định lý Liouville của N5.

::: check chk:sptr-nonempty
1. Kiểm tra đẳng thức giải thức với $T = 0$ trên $X = \mathbb{C}$.
2. Với ma trận của @ex:sptr-means-diagonal, lấy $x = (1, 0)$ và $f(y) = y_1$. Tìm $m(r)$ với $r \ne 1$.
3. Chứng minh của @thm:sptr-nonempty dùng giả thiết $X \ne \{0\}$ ở đâu? $\sigma(T)$ là gì với toán tử duy nhất trên $X = \{0\}$?
:::
