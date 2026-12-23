---
title: Định lý Morera và giới hạn
source: content/N5-complex-analysis/04-integral-formula/04-cif-morera.md
source_hash: "ab33d37d"
translator: agent
reviewed_by: ""
---

Định lý Goursat nói rằng tích phân của một hàm chỉnh hình trên biên của mỗi tam giác bằng $0$. Điều ngược lại đúng với hàm liên tục, và đó là công cụ chứng tỏ rằng giới hạn của các hàm chỉnh hình là chỉnh hình.

## Định lý Morera

::: theorem thm:cif-morera (Định lý Morera)
Cho $U$ mở và $f \colon U \to \mathbb{C}$ liên tục. Giả sử $\oint_{\partial T} f(z) \, dz = 0$ với mỗi tam giác đóng $T \subseteq U$. Khi đó $f$ chỉnh hình trên $U$.
:::

::: proof
Tính chỉnh hình là một tính chất tại từng điểm, nên chỉ cần chứng minh nó trên mỗi đĩa $D \subseteq U$. Một đĩa có hình sao đối với tâm của nó, nên theo @cor:cint-primitive-star hàm $f$ có một nguyên hàm $F$ trên $D$, với $F' = f$. Khi đó $F$ chỉnh hình trên $D$, và theo @cor:cif-smooth đạo hàm $f$ của nó cũng chỉnh hình.
:::

::: lean thm:cif-morera
:::

Đây là **định lý Morera**. Cùng với định lý Goursat, nó nói rằng một hàm liên tục là chỉnh hình khi và chỉ khi các tích phân của nó trên các tam giác nhỏ bằng không. Khác với tính khả vi phức, điều kiện này nói về tích phân, và tích phân ứng xử tốt khi qua giới hạn.

::: example ex:cif-morera-line (Một đường thẳng không ảnh hưởng)
Cho $f$ liên tục trên một đĩa $D$ tâm tại một điểm thực và chỉnh hình trên $D \setminus \mathbb{R}$. Khi đó $f$ chỉnh hình trên $D$. Cho $T \subseteq D$ là một tam giác đóng cắt trục thực, và cho $T_\varepsilon^{\pm}$ là các phần của $T$ với $\pm \operatorname{Im} z \ge \varepsilon$. Mỗi phần là một đa giác lồi nằm trong tập mở lồi $D \cap \{ \pm \operatorname{Im} z > 0 \}$, nơi $f$ chỉnh hình, nên tích phân trên biên của nó bằng $0$ theo @thm:cint-cauchy-disc. Khi $\varepsilon \to 0$, các tích phân này dần tới các tích phân trên các phần của $T$ phía trên và phía dưới trục, nhờ tính liên tục đều của $f$ trên $T$. Tổng của chúng là $\oint_{\partial T} f$, vì hai lượt đi dọc theo trục triệt tiêu nhau. Vậy định lý Morera áp dụng được. Chương 8 dùng sự kiện này cho nguyên lý phản xạ.
:::

## Hội tụ đều địa phương

Chuỗi hình học $\sum_n z^n$ hội tụ tới $1/(1 - z)$ trên $\mathbb{D}$, nhưng không đều: với mỗi $n$, sai số $|z|^n / |1 - z|$ không bị chặn trên $\mathbb{D}$. Trên mỗi đĩa nhỏ hơn $\bar D(0, \rho)$ với $\rho < 1$, sai số không quá $\rho^n/(1 - \rho)$, dần tới $0$. @fig:cif-weierstrass minh họa điều này trên đoạn thực. Kiểu hội tụ này là kiểu tự nhiên cho hàm chỉnh hình.

::: figure fig:cif-weierstrass {fig=n5-cif-weierstrass width=0.62}
Sai số $x^n/(1 - x)$ của tổng riêng $1 + x + \dots + x^{n-1}$ của chuỗi hình học tại $x \in [0, 1)$, với $n = 4$, $8$ và $16$. Trên phần được tô $[0, 0.8]$, sai số lớn nhất là $0.8^n/0.2$, dần tới $0$. Gần $1$, sai số không bị chặn với mọi $n$.
:::

::: definition def:cif-locally-uniform (Hội tụ đều địa phương)
Cho $U \subseteq \mathbb{C}$ mở, và cho $f_n$ và $f$ là các hàm trên $U$. Dãy $(f_n)$ **hội tụ đều địa phương** tới $f$ trên $U$ nếu nó hội tụ đều tới $f$ trên mỗi tập compact $K \subseteq U$ (@def:nsp-uniform-convergence). Một chuỗi hội tụ đều địa phương khi dãy tổng riêng của nó hội tụ đều địa phương.
:::

::: lean def:cif-locally-uniform
:::

Chỉ cần kiểm tra hội tụ đều trên một đĩa đóng quanh mỗi điểm. Một tập compact $K \subseteq U$ được phủ bởi các đĩa mở quanh các điểm của nó, có bao đóng nằm trong $U$ và trên đó dãy hội tụ đều. Hữu hạn đĩa trong số đó phủ $K$, và hội tụ đều trên hữu hạn tập là hội tụ đều trên hợp của chúng.

::: theorem thm:cif-weierstrass (Định lý Weierstrass về giới hạn)
Cho $U$ mở, cho $f_n$ chỉnh hình trên $U$, và cho $f_n \to f$ đều địa phương trên $U$. Khi đó $f$ chỉnh hình trên $U$, và với mỗi $k \ge 1$ các đạo hàm $f_n^{(k)}$ hội tụ tới $f^{(k)}$ đều địa phương trên $U$.
:::

::: proof
Giới hạn $f$ liên tục trên mỗi đĩa đóng trong $U$, vì là giới hạn đều của các hàm liên tục (@thm:nsp-uniform-limit), nên nó liên tục trên $U$. Cho $T \subseteq U$ là một tam giác đóng. Biên của nó compact, nên $f_n \to f$ đều trên biên, và theo @prop:cint-uniform-limit và @thm:cint-goursat,
$$ \oint_{\partial T} f(z) \, dz = \lim_{n \to \infty} \oint_{\partial T} f_n(z) \, dz = 0 . $$
Theo @thm:cif-morera, $f$ chỉnh hình.

Với các đạo hàm, cho $\bar D(a, 2\rho) \subseteq U$, và cho $\varepsilon_n$ là giá trị lớn nhất của $|f_n - f|$ trên đĩa đóng đó. Với $|z - a| \le \rho$, đĩa đóng $\bar D(z, \rho)$ nằm trong $\bar D(a, 2\rho)$. Ước lượng Cauchy @eq:cif-estimates cho $f_n - f$ trên $C(z, \rho)$ cho
$$ |f_n'(z) - f'(z)| \le \frac{\varepsilon_n}{\rho} \to 0 . $$
Vậy $f_n' \to f'$ đều trên $\bar D(a, \rho)$, và do đó đều địa phương trên $U$. Áp dụng điều này cho $f_n'$ thay cho $f_n$ và dùng quy nạp theo $k$.
:::

::: lean thm:cif-weierstrass
:::

Định lý không có tương tự trên đường thẳng thực. Theo định lý Weierstrass trong N3 (@thm:sw-weierstrass), hàm $|x|$ trên $[-1, 1]$ là giới hạn đều của các đa thức, và nó không có đạo hàm tại $0$. Giới hạn đều của các hàm thực khả vi có thể không khả vi tại đâu cả. Với hàm chỉnh hình, giới hạn giữ nguyên mọi cấu trúc.

::: corollary cor:cif-series (Chuỗi các hàm chỉnh hình)
Cho $f_n$ chỉnh hình trên $U$, và giả sử mỗi điểm của $U$ có một đĩa đóng $\bar D \subseteq U$ với $\sum_n \max_{\bar D} |f_n| < \infty$. Khi đó $f = \sum_n f_n$ chỉnh hình trên $U$, và $f^{(k)} = \sum_n f_n^{(k)}$ với mỗi $k$.
:::

::: proof
Theo tiêu chuẩn M, chuỗi hội tụ đều trên mỗi đĩa như vậy, nên hội tụ đều địa phương. Áp dụng @thm:cif-weierstrass cho các tổng riêng.
:::

::: lean cor:cif-series
:::

::: example ex:cif-zeta (Hàm zeta)
Với số nguyên $n \ge 1$, đặt $n^{-z} = e^{-z \ln n}$, một hàm nguyên với $|n^{-z}| = n^{-\operatorname{Re} z}$. Trên nửa mặt phẳng $\operatorname{Re} z \ge \sigma$ với $\sigma > 1$, các số hạng bị chặn bởi $n^{-\sigma}$, và $\sum_n n^{-\sigma} < \infty$. Mỗi điểm của nửa mặt phẳng $\operatorname{Re} z > 1$ có một đĩa đóng nằm trong một nửa mặt phẳng như vậy. Vậy theo @cor:cif-series,
$$ \zeta(z) = \sum_{n = 1}^{\infty} \frac{1}{n^z} $$
chỉnh hình với $\operatorname{Re} z > 1$, với $\zeta'(z) = -\sum_n (\ln n) \, n^{-z}$. Chương 12 mở rộng $\zeta$ lên $\mathbb{C} \setminus \{1\}$.
:::

## Hàm định nghĩa bởi tích phân

Nhiều hàm là tích phân phụ thuộc một tham số: các phép biến đổi Laplace và Fourier, và hàm gamma của Chương 12. Định lý Morera chứng tỏ rằng chúng chỉnh hình theo tham số.

::: proposition prop:cif-integral-holomorphic (Tích phân với tham số chỉnh hình)
Cho $U$ mở, cho $[\alpha, \beta]$ là một khoảng compact, và cho $\varphi \colon [\alpha, \beta] \times U \to \mathbb{C}$ liên tục, với $z \mapsto \varphi(t, z)$ chỉnh hình trên $U$ với mỗi $t$. Khi đó
$$ F(z) = \int_\alpha^\beta \varphi(t, z) \, dt $$
chỉnh hình trên $U$.
:::

::: proof
Trên một đĩa đóng $\bar D \subseteq U$, hàm $\varphi$ liên tục đều trên tập compact $[\alpha, \beta] \times \bar D$ (@thm:mcont-heine-cantor), nên $F$ liên tục trên $\bar D$, và do đó trên $U$. Cho $T \subseteq U$ là một tam giác đóng. Mỗi cạnh của $\partial T$ là một đoạn thẳng $z(s)$, $0 \le s \le 1$, và trên hình vuông $[\alpha, \beta] \times [0, 1]$ hàm $\varphi(t, z(s)) z'(s)$ liên tục. Theo định lý Fubini (@thm:fubini-box), áp dụng cho phần thực và phần ảo của nó, có thể đổi thứ tự các tích phân:
$$ \oint_{\partial T} F(z) \, dz = \int_\alpha^\beta \oint_{\partial T} \varphi(t, z) \, dz \, dt = 0 , $$
theo @thm:cint-goursat với mỗi $t$. Vậy $F$ chỉnh hình theo @thm:cif-morera.
:::

::: lean prop:cif-integral-holomorphic
:::

Chẳng hạn, $F(z) = \int_0^1 e^{tz} \, dt$ là hàm nguyên. Với $z \neq 0$ nó bằng $(e^z - 1)/z$, nên thương này mở rộng thành một hàm nguyên có giá trị $1$ tại $0$.

::: check chk:cif-morera
1. Dãy $f_n(z) = z^n$ có hội tụ đều địa phương trên $\mathbb{D}$ không? Trên $\bar{\mathbb{D}}$ thì sao? Giới hạn trên $\mathbb{D}$ là gì?
2. Chứng tỏ rằng $\sum_{n \ge 1} z^n / n^2$ chỉnh hình trên $\mathbb{D}$, và viết đạo hàm của nó dưới dạng một chuỗi.
3. Cho $f(x) = \sum_{n \ge 1} 2^{-n} \cos(4^n x)$ trên $\mathbb{R}$. Vì sao @thm:cif-weierstrass không chứng tỏ được rằng $f$ khả vi?
:::
