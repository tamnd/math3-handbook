---
title: Hàm Weierstrass
source: content/N5-complex-analysis/13-elliptic/03-ell-weierstrass-p.md
source_hash: "c288306e"
translator: agent
reviewed_by: ""
---

Một hàm eliptic cần cấp ít nhất $2$. Lựa chọn đơn giản nhất là một cực điểm kép tại mỗi điểm dàn với phần chính $1/(z - \omega)^2$ và không có thặng dư. Tổng $\sum_\omega (z - \omega)^{-2}$ không hội tụ, nhưng một hiệu chỉnh nhỏ làm cho nó hội tụ. Mục này dựng hàm đó, chứng minh rằng nó là hàm eliptic, và tìm chuỗi Laurent của nó. Trong suốt mục này, $\Lambda$ là một dàn, $h$ là số của @eq:ell-height, và $\sum'$ ký hiệu một tổng trên $\omega \in \Lambda \setminus \{ 0 \}$.

## Tổng trên dàn

::: proposition prop:ell-lattice-sum (Sự hội tụ của các tổng trên dàn)
Chuỗi $\sum'_{\omega \in \Lambda} |\omega|^{-s}$ hội tụ với $s > 2$ và phân kỳ với $s \le 2$. Với $s > 2$ và $N \ge 1$,
$$ \sum_{\max(|m|, |n|) > N} |m \omega_1 + n \omega_2|^{-s} \le \frac{8}{(s - 2) \, h^s N^{s - 2}} . $$ {#eq:ell-tail}
:::

::: proof
Nhóm các điểm dàn thành các vành: vành $k \ge 1$ chứa $8k$ điểm $m \omega_1 + n \omega_2$ với $\max(|m|, |n|) = k$. Trên vành $k$ ta có $|\omega| \ge h k$ theo @lem:ell-lattice-bound, và $|\omega| \le k (|\omega_1| + |\omega_2|) = C k$. Vậy vành $k$ đóng góp một lượng nằm giữa $8k (C k)^{-s}$ và $8k (h k)^{-s}$. Tổng của $k^{1 - s}$ hội tụ khi và chỉ khi $s > 2$. Với phần đuôi, $\sum_{k > N} k^{1-s} \le \int_N^\infty x^{1 - s} \, dx = \frac{N^{2 - s}}{s - 2}$, điều này cho @eq:ell-tail.
:::

Vậy $\sum' |\omega|^{-3}$ hội tụ, còn $\sum' |\omega|^{-2}$ phân kỳ, giống như $\int \! \int (x^2 + y^2)^{-1} \, dx \, dy$ trên mặt phẳng bên ngoài một đĩa.

## Định nghĩa

::: definition def:ell-wp (Hàm Weierstrass)
**Hàm ℘ Weierstrass** của dàn $\Lambda$ là
$$ \wp(z) = \frac{1}{z^2} + {\sum_{\omega \in \Lambda}}' \left( \frac{1}{(z - \omega)^2} - \frac{1}{\omega^2} \right) . $$ {#eq:ell-wp}
Khi cần nhấn mạnh dàn, ta viết $\wp(z; \Lambda)$.
:::

Các hằng số bị trừ đi $1/\omega^2$ làm cho các số hạng nhỏ. Với $|\omega| \ge 2|z|$,
$$ \left| \frac{1}{(z - \omega)^2} - \frac{1}{\omega^2} \right| = \frac{|z| \, |2\omega - z|}{|\omega|^2 \, |z - \omega|^2} \le \frac{|z| \cdot \frac52 |\omega|}{|\omega|^2 \cdot \frac14 |\omega|^2} = \frac{10 |z|}{|\omega|^3} . $$ {#eq:ell-wp-term}
Cố định $R > 0$. Chỉ có hữu hạn $\omega$ có $|\omega| < 2R$. Với các điểm còn lại, @eq:ell-wp-term chặn các số hạng trên $\bar D(0, R)$ bởi $10R / |\omega|^3$, và các cận này có tổng hữu hạn theo @prop:ell-lattice-sum. Theo tiêu chuẩn M (@prop:nsp-m-test), chuỗi bỏ đi hữu hạn số hạng đó hội tụ đều trên $\bar D(0, R)$ tới một hàm chỉnh hình (@thm:cif-weierstrass). Hữu hạn số hạng bị bỏ ra là các hàm hữu tỉ với cực điểm kép tại các điểm dàn của chúng.

Vậy $\wp$ phân hình trên $\mathbb{C}$. Nó có một cực điểm kép tại mỗi điểm dàn, với phần chính $(z - \omega)^{-2}$, và không có cực điểm nào khác. Theo cùng định lý đó, ta có thể lấy đạo hàm từng số hạng:
$$ \wp'(z) = -2 \sum_{\omega \in \Lambda} \frac{1}{(z - \omega)^3} , $$ {#eq:ell-wp-prime}
trong đó tổng giờ chạy trên toàn $\Lambda$ và hội tụ tuyệt đối theo @prop:ell-lattice-sum.

## Tính tuần hoàn

::: theorem thm:ell-wp-elliptic (℘ là hàm eliptic)
Hàm $\wp$ chẵn và là hàm eliptic đối với $\Lambda$, cấp $2$. Đạo hàm $\wp'$ của nó lẻ và là hàm eliptic đối với $\Lambda$, cấp $3$.
:::

::: proof
Ánh xạ $\omega \mapsto -\omega$ là một song ánh của $\Lambda \setminus \{ 0 \}$, và chuỗi @eq:ell-wp hội tụ tuyệt đối, nên có thể sắp xếp lại các số hạng của nó. Thay $z$ bởi $-z$ và $\omega$ bởi $-\omega$ biến mỗi số hạng thành chính nó, vì $(-z + \omega)^2 = (z - \omega)^2$. Vậy $\wp(-z) = \wp(z)$, và lấy đạo hàm cho $\wp'(-z) = -\wp'(z)$.

Ánh xạ $\omega \mapsto \omega - \omega_1$ là một song ánh của $\Lambda$, nên @eq:ell-wp-prime cho $\wp'(z + \omega_1) = \wp'(z)$. Tương tự $\wp'(z + \omega_2) = \wp'(z)$, nên $\wp'$ là hàm eliptic.

Khi đó $\wp(z + \omega_1) - \wp(z)$ có đạo hàm $0$ trên tập liên thông $\mathbb{C} \setminus \Lambda$, nên nó là một hằng số $c$. Tại $z = -\omega_1/2$, không phải một điểm dàn, ta được $c = \wp(\omega_1/2) - \wp(-\omega_1/2) = 0$, vì $\wp$ chẵn. Lập luận tương tự áp dụng cho $\omega_2$. Trong mỗi hình bình hành cơ bản, $\wp$ có một cực điểm kép và $\wp'$ có một cực điểm bội ba, nên cấp của chúng là $2$ và $3$.
:::

@fig:ell-wp-real cho thấy $\wp$ của dàn vuông $\mathbb{Z} + \mathbb{Z} i$ trên hai đường thẳng nằm ngang. Trên trục thực, $\wp$ thực, vì dàn đối xứng qua phép liên hợp phức và do đó $\wp(\bar z) = \overline{\wp(z)}$. Trên đường thẳng $\operatorname{Im} z = \frac12$ nó cũng thực, vì $\overline{\wp(x + \frac{i}{2})} = \wp(x - \frac{i}{2}) = \wp(x + \frac{i}{2})$ theo tính tuần hoàn.

::: figure fig:ell-wp-real {fig=n5-ell-wp-real width=1}
Hàm $\wp$ của dàn $\mathbb{Z} + \mathbb{Z} i$. Trái: trên $(0, 1)$ nó giảm từ $+\infty$ xuống $e_1 = \wp(\frac12) \approx 6.8752$ rồi lại tăng. Phải: trên đường thẳng qua $\frac{i}{2}$ nó tăng từ $e_3 = \wp(\frac{i}{2}) = -e_1$ lên $e_2 = \wp(\frac{1 + i}{2}) = 0$ rồi giảm trở lại.
:::

Các giá trị $e_1$, $e_2$, $e_3$ trong hình là các giá trị của $\wp$ tại ba nửa chu kỳ $\frac{\omega_1}{2}$, $\frac{\omega_1 + \omega_2}{2}$, $\frac{\omega_2}{2}$. Chúng đóng vai trò trung tâm trong @sec:ell-differential-equation. @fig:ell-wp-levels cho thấy $|\wp|$ trên một hình bình hành cơ bản của một dàn xiên. Theo @thm:ell-zeros-poles, $\wp$ có hai không điểm ở đó, đếm theo bội. Vì $\wp$ chẵn, chúng là $z_0$ và $-z_0$ modulo $\Lambda$.

::: figure fig:ell-wp-levels {fig=n5-ell-wp-levels width=0.6}
Các đường mức của $\log |\wp|$ đối với dàn có cơ sở $1$ và $0.4 + 1.1i$, trên hình bình hành gồm các điểm $s\omega_1 + t\omega_2$ với $|s|, |t| \le \frac12$. Cực điểm kép nằm tại $0$ và hai không điểm nằm tại $\pm z_0$. Tại ba nửa chu kỳ (chấm rỗng), $\wp' = 0$.
:::

## Chuỗi Eisenstein và chuỗi Laurent

::: definition def:ell-eisenstein (Chuỗi Eisenstein)
Với số nguyên $k \ge 3$, **chuỗi Eisenstein** trọng số $k$ của dàn $\Lambda$ là
$$ G_k(\Lambda) = {\sum_{\omega \in \Lambda}}' \frac{1}{\omega^k} . $$ {#eq:ell-eisenstein}
:::

Chuỗi hội tụ tuyệt đối theo @prop:ell-lattice-sum. Với $k$ lẻ, các số hạng của $\omega$ và $-\omega$ triệt tiêu nhau, nên $G_k = 0$. Một phép đổi tỉ lệ nhân chuỗi với một lũy thừa: $G_k(c\Lambda) = c^{-k} G_k(\Lambda)$ với $c \ne 0$.

::: proposition prop:ell-wp-laurent (Chuỗi Laurent của ℘)
Cho $r = \min \{ |\omega| : \omega \in \Lambda, \omega \ne 0 \}$. Với $0 < |z| < r$,
$$ \wp(z) = \frac{1}{z^2} + \sum_{n = 1}^{\infty} (2n + 1) \, G_{2n + 2} \, z^{2n} = \frac{1}{z^2} + 3 G_4 z^2 + 5 G_6 z^4 + 7 G_8 z^6 + \cdots . $$ {#eq:ell-wp-laurent}
:::

::: proof
Với $|z| < |\omega|$, chuỗi hình học cho $\frac{1}{(1 - u)^2} = \sum_{k \ge 0} (k + 1) u^k$ với $u = z/\omega$, nên
$$ \frac{1}{(z - \omega)^2} - \frac{1}{\omega^2} = \frac{1}{\omega^2} \left( \frac{1}{(1 - z/\omega)^2} - 1 \right) = \sum_{k = 1}^{\infty} (k + 1) \frac{z^k}{\omega^{k + 2}} . $$
Cố định $z$ với $|z| = \rho < r$. Chuỗi kép $\sum'_\omega \sum_k (k + 1) \rho^k |\omega|^{-k-2}$ hội tụ. Thật vậy, $|\omega|^{-k-2} \le r^{-k+1} |\omega|^{-3}$ với $k \ge 1$, và cả $\sum_k (k + 1)(\rho/r)^k$ lẫn $\sum'_\omega |\omega|^{-3}$ đều hội tụ. Vậy ta có thể lấy tổng theo $\omega$ trước, điều này cho hệ số $(k + 1) G_{k + 2}$ của $z^k$. Các $k$ lẻ biến mất, vì với chúng $G_{k + 2} = 0$.
:::

Số hạng hằng của chuỗi bằng $0$. Điều này cố định hằng số cộng mà @cor:ell-same-poles để ngỏ: $\wp$ là hàm eliptic duy nhất có các phần chính $(z - \omega)^{-2}$ và có $\wp(z) - z^{-2} \to 0$ khi $z \to 0$.

::: check chk:ell-wp
(a) Viết chuỗi Laurent của $\wp'$ tại $0$ tới số hạng chứa $z^3$. (b) Chứng minh rằng $\wp(iz; \Lambda) = -\wp(z; \Lambda)$ khi $i\Lambda = \Lambda$, như với dàn vuông. Suy ra rằng $G_6(\mathbb{Z} + \mathbb{Z} i) = 0$ và $e_2 = 0$ trong @fig:ell-wp-real.
:::
