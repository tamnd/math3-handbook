---
title: "Tích phân của các hàm không bị chặn"
source: content/N12-spectral-theory/04-unbounded-spectral-theorem/02-spub-integrals.md
source_hash: "beaeb45e"
translator: agent
reviewed_by: ""
---

Cho $E$ là một độ đo giá trị phép chiếu trên $\mathbb{R}$, $\mathbb{C}$ hoặc $\mathbb{R}^n$ (@def:spbd-pvm), với các độ đo phổ $\mu_x(\Omega) = \langle x, E(\Omega) x \rangle = \lVert E(\Omega) x \rVert^2$. Chương 3 làm việc trên $\mathbb{R}$ và $\mathbb{C}$; trên $\mathbb{R}^n$ các định nghĩa và phép chứng minh vẫn như vậy. Theo @prop:spbd-pvm-integral, một hàm Borel bị chặn $f$ có tích phân $I(f) = \int f \, dE \in B(\mathcal{H})$ với
$$ \lVert I(f) x \rVert^2 = \int |f|^2 \, d\mu_x . $$ {#eq:spub-bounded-norm}
Với $f$ không bị chặn, vế phải có thể vô hạn, và nó cho biết $I(f)$ có thể được định nghĩa ở đâu. Hai sự kiện sau được dùng thường xuyên. Thứ nhất, với $g$ bị chặn, $E(\Omega) I(g) = I(\chi_\Omega g)$, nên theo @eq:spub-bounded-norm
$$ \mu_{I(g) x}(\Omega) = \lVert I(\chi_\Omega g) x \rVert^2 = \int_\Omega |g|^2 \, d\mu_x , \qquad \text{tức là,} \qquad d\mu_{I(g) x} = |g|^2 \, d\mu_x . $$ {#eq:spub-measure-change}
Thứ hai, $\mu_{x + y}(\Omega) = \lVert E(\Omega) x + E(\Omega) y \rVert^2 \le 2 \mu_x(\Omega) + 2 \mu_y(\Omega)$.

::: proposition prop:spub-integral (Tích phân của một hàm không bị chặn)
Cho $f$ là một hàm Borel có giá trị phức, hữu hạn khắp nơi, và cho $D_f = \{ x \in \mathcal{H} : \int |f|^2 \, d\mu_x < \infty \}$.

1. $D_f$ là một không gian con trù mật. Cho $\Omega_n = \{ |f| \le n \}$ và $f_n = f \chi_{\Omega_n}$. Với $x \in D_f$, giới hạn $I(f) x = \lim_n I(f_n) x$ tồn tại, và toán tử $I(f) = \int f \, dE$ trên $D(I(f)) = D_f$ thỏa
$$ \lVert I(f) x \rVert^2 = \int |f|^2 \, d\mu_x , \qquad \langle x, I(f) x \rangle = \int f \, d\mu_x . $$ {#eq:spub-unbounded-norm}
2. $I(f)$ đóng, $I(f)^* = I(\overline f)$, và $\lVert I(f) x \rVert = \lVert I(f)^* x \rVert$ với $x \in D_f = D(I(f)^*)$. Vậy $I(f)$ chuẩn tắc, và nó tự liên hợp khi $f$ thực.
3. Nếu $g$ bị chặn, thì $I(f) I(g) = I(f g)$, và $I(g) I(f) \subset I(f g)$. Với một hằng số $c$, $I(f) + c = I(f + c)$.
4. Với mọi hàm Borel $g$, $I(f) + I(g) \subset I(f + g)$ và $I(f) I(g) \subset I(f g)$, với $D(I(f) I(g)) = D_g \cap D_{fg}$.
:::

::: proof
*Phần 1.* $D_f$ là một không gian con theo sự kiện thứ hai ở trên. Cho $x \in \mathcal{H}$. Theo @eq:spub-measure-change với $g = \chi_{\Omega_n}$, $\int |f|^2 \, d\mu_{E(\Omega_n) x} = \int_{\Omega_n} |f|^2 \, d\mu_x \le n^2 \lVert x \rVert^2$, nên $E(\Omega_n) x \in D_f$. Vì $f$ hữu hạn, các $\Omega_n$ tăng tới toàn không gian, và $E(\Omega_n) x \to x$ theo @eq:spbd-pvm. Vậy $D_f$ trù mật.

Cho $x \in D_f$. Theo @eq:spub-bounded-norm, $\lVert I(f_n) x - I(f_m) x \rVert^2 = \int |f_n - f_m|^2 \, d\mu_x$. Hàm dưới dấu tích phân dần tới $0$ theo từng điểm và nhiều nhất là $|f|^2 \in L^1(\mu_x)$, nên theo định lý hội tụ bị trội (@thm:mct-dominated), $I(f_n) x$ là một dãy Cauchy. Giới hạn $I(f) x$ của nó tuyến tính theo $x$, và $\lVert I(f) x \rVert^2 = \lim \int |f_n|^2 \, d\mu_x = \int |f|^2 \, d\mu_x$. Hơn nữa $\langle x, I(f_n) x \rangle = \int f_n \, d\mu_x$ theo @prop:spbd-pvm-integral, và vì $|f_n| \le |f| \le 1 + |f|^2$ và $\mu_x$ hữu hạn, định lý hội tụ bị trội cho công thức thứ hai của @eq:spub-unbounded-norm.

*Phần 3.* Cho $x \in \mathcal{H}$. Theo @eq:spub-measure-change, $\int |f|^2 \, d\mu_{I(g) x} = \int |f g|^2 \, d\mu_x$, nên $I(g) x \in D_f$ đúng khi $x \in D_{fg}$. Với $x$ như vậy, $I(f) I(g) x = \lim I(f_n) I(g) x = \lim I(f_n g) x$. Bây giờ $f_n g = (f g) \chi_{\Omega_n}$. Cả $f_n g$ lẫn các hàm cắt cụt của $f g$ đều dần tới $f g$ theo từng điểm và bị chặn bởi $|f g|$, nên theo @eq:spub-bounded-norm và định lý hội tụ bị trội, $I(f_n g) x \to I(f g) x$. Vậy $I(f) I(g) = I(f g)$. Nếu $x \in D_f$, thì $x \in D_{fg}$, vì $|f g| \le \sup |g| \, |f|$, và $I(g) I(f) x = \lim I(g) I(f_n) x = \lim I(g f_n) x = I(f g) x$. Quy tắc cho các hằng số là rõ, vì $D_{f + c} = D_f$ và $(f + c) \chi_{\Omega_n} - f_n - c \to 0$ một cách bị chặn.

*Phần 2.* Viết $T = I(f)$ và $S = I(\overline f)$, cả hai có miền xác định $D_f$. Với $x, y \in D_f$, $\langle S y, x \rangle = \lim \langle I(\overline{f_n}) y, x \rangle = \lim \langle y, I(f_n) x \rangle = \langle y, T x \rangle$ theo @prop:spbd-pvm-integral, nên $S \subset T^*$. Đảo lại, cho $y \in D(T^*)$ và $z = T^* y$. Với mọi $x$, phần 3 cho $T E(\Omega_n) x = I(f_n) x$, nên $\langle E(\Omega_n) z, x \rangle = \langle y, T E(\Omega_n) x \rangle = \langle y, I(f_n) x \rangle = \langle I(\overline{f_n}) y, x \rangle$. Do đó $I(\overline{f_n}) y = E(\Omega_n) z$, và $\int_{\Omega_n} |f|^2 \, d\mu_y = \lVert E(\Omega_n) z \rVert^2 \le \lVert z \rVert^2$. Theo định lý hội tụ đơn điệu (@thm:mct-monotone), $y \in D_f$. Vậy $T^* = S$. Cùng lập luận đó với $\overline f$ thay cho $f$ cho $S^* = T$, nên $T$ đóng, vì là một toán tử liên hợp. Cuối cùng, $\lVert T x \rVert^2 = \int |f|^2 \, d\mu_x = \lVert S x \rVert^2$ với $x \in D_f$.

Phần 4 là @exr:spub-integral-rules.
:::

Các bao hàm thức của phần 4 có thể là ngặt. Nếu $f(\lambda) = \lambda$ và $g(\lambda) = -\lambda$, thì $f + g = 0$ và $I(f + g) = 0$ được định nghĩa khắp nơi, còn $I(f) + I(g)$ chỉ được định nghĩa trên $D_f$. Việc $x$ có nằm trong $D_f$ hay không chỉ phụ thuộc vào đuôi của $\mu_x$. Hai vectơ đơn vị có thể nằm ở hai phía khác nhau của ranh giới này (@fig:spub-domain).

::: figure fig:spub-domain {fig=n12-spub-domain width=0.95}
Hai vectơ đơn vị $x$ và $y$ cho toán tử $A = \int \lambda \, dE$ của @sec:spub-opening. (a) Các mật độ của $\mu_x$, tỉ lệ với $e^{-\lambda/2\pi} \lambda^{-1/2}$, và của $\mu_y$, tỉ lệ với $(1 + \lambda)^{-5/2}$, trên thang lôgarit. Đuôi của $\mu_y$ là đuôi nặng hơn. (b) Các tích phân riêng phần $\int_0^\Lambda \lambda^2 \, d\mu$. Với $x$ chúng hội tụ, nên $x \in D(A)$. Với $y$ chúng tăng như $\Lambda^{1/2}$, nên $y \notin D(A)$.
:::

::: pitfall
Công thức $\langle y, I(f) x \rangle = \int f \, d\mu_{y, x}$ cho độ đo phức $\mu_{y, x}(\Omega) = \langle y, E(\Omega) x \rangle$ đúng với $x \in D_f$ và mọi $y$ (@exr:spub-integral-rules), nhưng nó không định nghĩa $I(f) x$ với các $x$ khác. Nếu $x \notin D_f$, tích phân vẫn có thể tồn tại với nhiều $y$. Với $E$ của @sec:spub-opening và $f(\lambda) = \lambda$, lấy $\hat x(\xi) = (1 + \xi^2)^{-1}$, không nằm trong $D_f$, và một $y$ bất kỳ với $\hat y$ có giá compact.
:::

::: check chk:spub-integrals
1. Cho $E$ là độ đo giá trị phép chiếu trên $\mathbb{R}$ của một toán tử đường chéo trên $\ell^2$, $E(\Omega) x = \sum_{n : n \in \Omega} x_n \delta_n$. Tìm $D_f$ và $I(f)$ với $f(\lambda) = \lambda^2$.
2. Chứng minh rằng $D_f = \mathcal{H}$ khi $f$ bị chặn, và khi đó $I(f)$ là toán tử của @prop:spbd-pvm-integral.
:::
