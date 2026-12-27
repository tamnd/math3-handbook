---
title: Đối ngẫu của $L^p$ với $1 < p < \infty$
source: content/N7-functional-analysis/06-lp-duals-reflexivity/02-refl-lp-dual.md
source_hash: "2628646a"
translator: agent
reviewed_by: ""
---

N3 đã phát biểu rằng $L^1[a, b]$ đầy đủ (@thm:leb-l1-complete), và N6 đã chứng minh điều này cho mọi không gian $L^p(\mu)$. Mục này tìm các đối ngẫu của chúng. N6 đã làm một trường hợp trong @exr:lsp-riesz-dual: với $1 < p \le 2$ trên $[0, 1]$, các phiếm hàm đến từ $L^2$ qua định lý Riesz-Fréchet, như trong bài báo năm 1910 của Riesz [@riesz1910]. Ở đây ta dùng định lý Radon-Nikodym, cho mọi $p$ và mọi độ đo.

::: theorem thm:refl-lp-dual (Đối ngẫu của $L^p$)
Cho $\mu$ là một độ đo, và cho $1 < p < \infty$. Với mỗi $\varphi \in L^p(\mu)^*$ có đúng một $g \in L^q(\mu)$ với $\varphi = \varphi_g$, và $\lVert g \rVert_q = \lVert \varphi \rVert$. Vậy $g \mapsto \varphi_g$ là một đẳng cấu đẳng cự từ $L^q(\mu)$ lên $L^p(\mu)^*$.
:::

::: lean thm:refl-lp-dual
:::

Ý tưởng là tính $\varphi$ trên các hàm chỉ thị. Hàm tập $\nu(A) = \varphi(\mathbf{1}_A)$ là một độ đo có dấu, và mật độ của nó đối với $\mu$ là hàm $g$. @ex:refl-volterra-density đi theo các bước này cho một phiếm hàm.

::: proof
Theo @prop:refl-holder-norm, $g \mapsto \varphi_g$ bảo toàn chuẩn, nên $g$ là duy nhất nếu nó tồn tại. Ta tìm $g$ trong ba bước.

*Bước 1: $\mu$ hữu hạn.* Khi đó $\mathbf{1}_A \in L^p$ với mỗi $A \in \mathcal{A}$, và ta đặt $\nu(A) = \varphi(\mathbf{1}_A)$. Vì $\varphi$ tuyến tính, $\nu$ cộng tính hữu hạn và $\nu(\varnothing) = 0$. Cho $A$ là hợp của các tập rời nhau $A_1, A_2, \ldots$, và đặt $B_n = A_1 \cup \dots \cup A_n$. Khi đó
$$ \lVert \mathbf{1}_A - \mathbf{1}_{B_n} \rVert_p = \mu(A \setminus B_n)^{1/p} \to 0 , $$
vì $p < \infty$. Vậy $\nu(B_n) \to \nu(A)$. Các tập $A_k$ có hợp là $A$ theo mọi thứ tự, nên chuỗi $\sum_k \nu(A_k)$ hội tụ tới $\nu(A)$ theo mọi thứ tự. Một chuỗi số thực hội tụ theo mọi thứ tự thì hội tụ tuyệt đối, theo định lý sắp xếp lại của Riemann. Vậy $\nu$ là một độ đo có dấu. Nếu $\mu(A) = 0$ thì $\mathbf{1}_A = 0$ trong $L^p$, nên $\nu(A) = 0$, và $\nu \ll \mu$. Theo @thm:radn-radon-nikodym, có một hàm khả tích $g$ với $\varphi(\mathbf{1}_A) = \int_A g \, d\mu$ với mỗi $A$. Theo tính tuyến tính, $\varphi(s) = \int s g \, d\mu$ với mỗi hàm đơn giản $s$.

Cho $f$ bị chặn và đo được. Có các hàm đơn giản $s_k$ với $|s_k| \le |f|$ hội tụ đều tới $f$. Vì $\mu$ hữu hạn, $s_k \to f$ trong $L^p$, nên $\varphi(s_k) \to \varphi(f)$. Ngoài ra $\int s_k g \to \int f g$ theo định lý hội tụ bị trội, với cận $\lVert f \rVert_\infty |g|$. Vậy $\varphi(f) = \int f g \, d\mu$ với mỗi $f$ bị chặn.

Bây giờ ta chứng minh $g \in L^q$. Đặt $E_n = \{ |g| \le n \}$ và $f_n = |g|^{q - 1} \operatorname{sgn} g \, \mathbf{1}_{E_n}$, một hàm bị chặn. Vì $(q - 1) p = q$,
$$ \int_{E_n} |g|^q \, d\mu = \varphi(f_n) \le \lVert \varphi \rVert \lVert f_n \rVert_p = \lVert \varphi \rVert \Big( \int_{E_n} |g|^q \, d\mu \Big)^{1/p} . $$
Tích phân ở vế trái hữu hạn. Chia cho lũy thừa $1/p$ của nó, ta được $\big( \int_{E_n} |g|^q \big)^{1/q} \le \lVert \varphi \rVert$. Theo định lý hội tụ đơn điệu, $\lVert g \rVert_q \le \lVert \varphi \rVert$. Các phiếm hàm $\varphi$ và $\varphi_g$ bị chặn, và chúng trùng nhau trên các hàm đơn giản. Các hàm này trù mật trong $L^p$ theo @thm:lsp-dense, nên $\varphi = \varphi_g$.

*Bước 2: $\mu$ là $\sigma$-hữu hạn.* Cho $\Omega_1 \subseteq \Omega_2 \subseteq \cdots$ là các tập có độ đo hữu hạn với hợp là $\Omega$. Các hàm của $L^p$ triệt tiêu bên ngoài $\Omega_n$ tạo thành một bản sao của $L^p(\Omega_n)$. Bước 1 cho một hàm $g_n$ trên $\Omega_n$ với $\varphi(f) = \int f g_n$ với các hàm $f$ này, và $\lVert g_n \rVert_q \le \lVert \varphi \rVert$. Theo tính duy nhất, $g_{n + 1} = g_n$ hầu khắp nơi trên $\Omega_n$. Vậy có một hàm $g$ với $g = g_n$ trên mỗi $\Omega_n$, và $\lVert g \rVert_q \le \lVert \varphi \rVert$ theo định lý hội tụ đơn điệu. Với $f \in L^p$, $f \mathbf{1}_{\Omega_n} \to f$ trong $L^p$ theo định lý hội tụ bị trội. Vậy $\varphi(f) = \lim \int_{\Omega_n} f g = \int f g$.

*Bước 3: $\mu$ tùy ý.* Ta gọi một tập $E \in \mathcal{A}$ là $\sigma$-hữu hạn nếu nó là một hợp đếm được của các tập có độ đo hữu hạn. Với một tập $E$ như vậy, Bước 2 cho một hàm $g_E$ trên $E$ với $\varphi(f) = \int f g_E$ với mỗi $f$ triệt tiêu bên ngoài $E$. Nếu $E \subseteq F$ thì $g_F = g_E$ hầu khắp nơi trên $E$. Cho $s \le \lVert \varphi \rVert^q$ là cận trên đúng của $\lVert g_E \rVert_q^q$ trên các tập $\sigma$-hữu hạn $E$. Chọn các tập $E_n$ với $\lVert g_{E_n} \rVert_q^q \to s$, và cho $E$ là hợp của chúng. Khi đó $E$ là $\sigma$-hữu hạn, và $\lVert g_E \rVert_q^q = s$, vì $E$ chứa mỗi $E_n$. Đặt $g = g_E$ trên $E$ và $g = 0$ bên ngoài $E$.

Với một tập $\sigma$-hữu hạn $F \supseteq E$, ta có $\lVert g_F \rVert_q^q = s + \int_{F \setminus E} |g_F|^q \le s$, nên $g_F = 0$ hầu khắp nơi trên $F \setminus E$. Bây giờ cho $f \in L^p$. Mỗi tập $\{ |f| > 1/k \}$ có độ đo hữu hạn, vì $\mu\{|f| > 1/k\} \le k^p \lVert f \rVert_p^p$. Vậy $F = E \cup \{ f \ne 0 \}$ là $\sigma$-hữu hạn, và $\varphi(f) = \int f g_F = \int f g$.
:::

Chứng minh dùng $p < \infty$ cho tính cộng tính đếm được của $\nu$. Với $p = \infty$, $\lVert \mathbf{1}_A - \mathbf{1}_{B_n} \rVert_\infty = 1$ mỗi khi $\mu(A \setminus B_n) > 0$, nên $\nu$ không nhất thiết cộng tính đếm được, và Mục 6.3 chỉ ra rằng định lý không còn đúng. Bước 3 lại dùng $p < \infty$, trong cận $\mu\{ |f| > 1/k \} \le k^p \lVert f \rVert_p^p$. @exr:refl-lp-dual-convex cho một chứng minh thứ hai, bằng tính lồi đều và không dùng định lý Radon-Nikodym. Với độ đo đếm trên $\mathbb{N}$, định lý chính là @thm:bop-dual-ellp.

## Một phiếm hàm và mật độ của nó

::: example ex:refl-volterra-density (Mật độ của một tích phân lặp)
Cho $1 < p < \infty$, và đặt
$$ \varphi(f) = \int_0^1 \Big( \int_0^t f(s) \, ds \Big) dt \qquad (f \in L^p[0, 1]) . $$
Vì $\big| \int_0^t f \big| \le \lVert f \rVert_1 \le \lVert f \rVert_p$, $\varphi$ bị chặn. Chứng minh của @thm:refl-lp-dual tính $\varphi$ trên các hàm chỉ thị. Với $A = [0, x]$,
$$ F(x) = \nu([0, x]) = \int_0^1 \min(t, x) \, dt = x - \tfrac12 x^2 . $$
Theo @thm:ldiff-ftc, mật độ là $g = F'$, nên $g(s) = 1 - s$. Định lý Fubini xác nhận rằng $\varphi(f) = \int_0^1 f(s) (1 - s) \, ds$, vì điểm $s$ nằm trong $[0, t]$ khi $t \in [s, 1]$. Theo @prop:refl-holder-norm,
$$ \lVert \varphi \rVert = \lVert 1 - s \rVert_q = (q + 1)^{-1/q} . $$
Với $p = 2$, giá trị này là $3^{-1/2} \approx 0.577$.
:::

@fig:refl-density minh họa hàm $F$ và các tỉ sai phân của $F$ trên các khoảng có độ dài $\frac14$ và $\frac18$. Trên $[a, a + h]$, tỉ sai phân bằng $1 - a - \frac{h}{2}$, giá trị của $g$ tại trung điểm. Các hàm bậc thang tiến tới $g$ khi $h$ giảm.

::: figure fig:refl-density {fig=n7-refl-density width=0.95}
Trái: $F(x) = \nu([0, x]) = x - \frac12 x^2$ cho phiếm hàm của @ex:refl-volterra-density, với các dây cung trên bốn khoảng có độ dài $\frac14$. Phải: mật độ $g(s) = 1 - s$, và hệ số góc của các dây cung trên các khoảng có độ dài $\frac14$ và $\frac18$, dưới dạng các hàm bậc thang.
:::

::: check chk:refl-lp-dual
1. Cho $\varphi(f) = \int_0^{1/2} f - 2 \int_{1/2}^1 f$ trên $L^3[0, 1]$. Tìm hàm $g$ của @thm:refl-lp-dual và chuẩn của $\varphi$.
2. Trong Bước 1, chứng minh dùng giả thiết $\mu$ hữu hạn ở đâu?
3. Cho $\varphi(f) = \int_0^{1/2} \big( \int_0^t f(s) \, ds \big) dt$ trên $L^3[0, 1]$. Tìm mật độ $g$ của $\varphi$, như trong @ex:refl-volterra-density, và $\lVert \varphi \rVert$.
:::
