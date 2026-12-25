---
title: "Bài tập"
source: content/N13-harmonic-analysis/10-oscillatory-integrals/exercises.md
source_hash: "e2dea7f4"
translator: agent
reviewed_by: ""
---

::: exercise exr:hos-quartic {level=1}
Chứng minh rằng $\int_{-\infty}^\infty e^{i\lambda x^4} \, dx = 2\Gamma(\frac54) \, e^{i\pi/8} \, \lambda^{-1/4}$ theo nghĩa tích phân suy rộng với $\lambda > 0$. Ở đây $2\Gamma(\frac54) = 1.8128$.
:::

::: exercise exr:hos-critical-points {level=1}
Cho $\varphi(x) = \frac{x^3}{3} - x$. Tìm các điểm tới hạn và các số $\varphi''$ tại đó. Tích phân của $e^{i\lambda\varphi} a$ có cấp nào với $a \in C_c^\infty(J)$, khi $J = (-1, 1)$ và khi $J = (0, 2)$? Viết số hạng chính với $J = (0, 2)$.
:::

::: exercise exr:hos-two-bounds {level=1}
Với $\int_0^1 e^{i\lambda(x^2 + x)} \, dx$, @thm:hos-van-der-corput cho những cận nào khi $k = 1$ và khi $k = 2$? Với những $\lambda$ nào thì cận thứ nhất tốt hơn?
:::

::: exercise exr:hos-saddle {level=1}
Cho $a \in C_c^\infty(\mathbb{R}^2)$. Tìm ký số của điểm tới hạn của $\varphi(x, y) = x^2 - y^2$ và số hạng chính của tích phân của $e^{i\lambda\varphi} a$.
:::

::: exercise exr:hos-monotone {level=2}
Với $\lambda = 1, 2, 3, \dots$ hãy tìm một hàm trơn $\varphi_\lambda$ trên $[0, \frac{4\pi}{3}]$ có $\varphi_\lambda' \ge 1$ và $\int_0^{4\pi/3} e^{i\lambda\varphi_\lambda(x)} \, dx = \frac\pi3$. Vậy với $k = 1$, @thm:hos-van-der-corput cần $\varphi'$ đơn điệu. Lấy $\frac{dx}{ds} = \frac{1}{3\lambda} (2 + \cos s)$ với $s = \lambda\varphi_\lambda(x)$.
:::

::: exercise exr:hos-amplitude {level=2}
Chứng minh @prop:hos-amplitude.
:::

::: exercise exr:hos-bessel {level=2}
Chứng minh @eq:hos-bessel.
:::

::: exercise exr:hos-dirichlet {level=2}
Chứng minh rằng $\big| \int_a^b \frac{\sin x}{x} \, dx \big| \le 8$ với mọi số thực $a < b$.
:::

::: exercise exr:hos-segment {level=2}
Cho $\mu$ là độ đo $\psi(t) \, dt$ trên đoạn thẳng $\{(t, 0) : 0 < t < 1\}$ trong mặt phẳng, với $\psi \in C_c^\infty((0, 1))$ và $\int \psi \, dt \ne 0$. Theo những hướng nào thì $\hat\mu$ không giảm? Chứng minh rằng nó giảm nhanh hơn mọi lũy thừa của $\frac{1}{|\xi|}$ trong tập $|\xi_1| \ge c |\xi_2|$ với mỗi $c > 0$.
:::

::: exercise exr:hos-morse {level=3}
Chứng minh @lem:hos-morse.
:::

::: exercise exr:hos-cubic {level=3}
Cho $\mu$ là độ đo $\psi(t) \, dt$ trên đường cong $(t, t^3)$, với $\psi \in C_c^\infty((-1, 1))$. Chứng minh rằng $|\hat\mu(\xi)| \le C |\xi|^{-1/3}$ với $\xi \ne 0$. Chứng minh rằng không thể có số mũ lớn hơn nếu $\psi(0) \ne 0$.
:::

::: exercise exr:hos-ball {level=3}
Chứng minh rằng số các điểm của $\mathbb{Z}^3$ trong hình cầu bán kính $R \ge 1$ là $\frac{4\pi}{3} R^3 + O(R^{3/2})$.
:::

::: exercise exr:hos-schrodinger {level=3}
Cho $u$ là nghiệm của phương trình Schrödinger tự do (@thm:fpde-schrodinger) ứng với một hàm Schwartz $f$ có biến đổi bằng $0$ khi $|\xi| \ge 1$. Từ @thm:hos-stationary-phase hãy suy ra $|u(x, t)| \le C (1 + |t|)^{-n/2} \, \lVert f \rVert_1$ với $C = C(n)$. Không dùng @prop:fpde-dispersion.
:::

::: exercise exr:hos-spherical-needed {level=3}
Cho $n \ge 2$ và $p = \frac{n}{n-1}$. Chứng minh rằng $M_S f \notin L^p(\mathbb{R}^n)$ với hàm chỉ thị $f$ của hình cầu đơn vị. Có một cận yếu $|\{M_S f > \alpha\}| \le C\alpha^{-p} \, \lVert f \rVert_p^p$ cho mọi hàm Borel $f \in L^p(\mathbb{R}^n)$ không?
:::

::: exercise exr:hos-huxley {level=4 source=huxley2003}
Chứng minh rằng $N(R) = \pi R^2 + O(R^\theta)$ với một $\theta < \frac23$ nào đó.
:::

::: exercise exr:hos-stein-wainger {level=4 source=steinwainger1978}
1. Chứng minh rằng với mỗi $d$ có một hằng số $C_d$ sao cho $\big| \int_{a < |x| < b} e^{iP(x)} \, \frac{dx}{x} \big| \le C_d$ với mọi $0 < a < b$ và mọi đa thức thực $P$ có bậc không quá $d$.
2. Với $f \in C_c^\infty(\mathbb{R}^2)$ đặt $H_{a, b} f(x) = \int_{a < |t| < b} f(x_1 - t, x_2 - t^2) \, \frac{dt}{t}$. Chứng minh rằng $\lVert H_{a, b} f \rVert_2 \le C \lVert f \rVert_2$ với một hằng số không phụ thuộc vào $a$ và $b$.
:::

::: exercise exr:hos-best-constant {level=2 compute=true}
Gọi $C$ là số nhỏ nhất thỏa mãn $\big| \int_a^b e^{i\lambda\varphi(x)} \, dx \big| \le C\lambda^{-1/2}$ với mọi $\lambda > 0$, mọi $a < b$ và mọi đa thức bậc hai $\varphi$ có $|\varphi''| \ge 1$. Chứng minh rằng $C = \sqrt2 \sup_{u < v} |F(v) - F(u)|$ với hàm $F$ của Mục 10.1. Tính $C$ đến ba chữ số thập phân và so sánh nó với $c_2 = 8$.
:::

::: exercise exr:hos-lean {level=1 lean=true}
Chứng minh trong Lean rằng hình tròn bán kính $10$ chứa đúng $317$ điểm nguyên.
:::

::: lean exr:hos-lean
:::

## Cùng trao đổi

- Dùng đường xoắn ốc ở phần mở đầu để giải thích cho một người bạn vì sao điểm mà tại đó pha đứng yên cho phần lớn tích phân.
- Thảo luận: trong những chứng minh nào của chương này độ cong quyết định kết quả?
- Dự án: vẽ các đường tròn bán kính $R$ trên giấy kẻ ô vuông và đếm các điểm ở bên trong với $R = 1, \dots, 12$. So sánh các sai số với $R^{2/3}$.
