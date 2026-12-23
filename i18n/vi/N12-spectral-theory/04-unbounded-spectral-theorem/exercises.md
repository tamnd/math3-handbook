---
title: "Bài tập"
source: content/N12-spectral-theory/04-unbounded-spectral-theorem/exercises.md
source_hash: "aeca7217"
translator: agent
reviewed_by: ""
---

::: exercise exr:spub-abs-momentum-domain {level=1}
Cho $P = \mathcal{F}^{-1} M_{2\pi\xi} \mathcal{F}$ là động lượng trên $H^1(\mathbb{R})$, như trong @ex:spub-momentum. Chứng minh rằng $D(|P|) = H^1(\mathbb{R})$ và $\lVert |P| u \rVert = \lVert P u \rVert$ với $u \in H^1(\mathbb{R})$, rằng $|P|^2 = P^2 = -\frac{d^2}{dx^2}$ trên $H^2(\mathbb{R})$, và rằng $|P| \ne P$. $|P|$ có địa phương không, theo nghĩa $|P| u = 0$ trên mọi khoảng mở mà ở đó $u = 0$? Hãy thử với một hàm trơn $u \ne 0$ có giá compact trong $(0, 1)$, và dùng sự kiện là biến đổi của một hàm trong $L^2$ có giá compact mở rộng thành một hàm nguyên.
:::

::: exercise exr:spub-zero-projection {level=1}
Cho $f = \chi_{\{0\}}$. Chứng minh rằng $f(-\Delta) = 0$ với $-\Delta$ trên $\mathbb{R}^n$. Với toán tử tuần hoàn $-\Delta_{\mathrm{per}}$ của @ex:spub-periodic, chứng minh rằng $f(-\Delta_{\mathrm{per}})$ là phép chiếu lên các hằng số, $u \mapsto \int_0^1 u$. Giải thích sự khác nhau bằng @prop:spub-spectrum-support.
:::

::: exercise exr:spub-hermite-measure {level=1}
Cho $\bar H$ là dao động tử của @prop:spub-oscillator với các hàm Hermite chuẩn hóa $e_n$. Tìm độ đo phổ của $e_n$ đối với $\bar H$, và của $u = e_0 + 2 e_1$. Tính $\lVert e^{-t\bar H} u \rVert$ và $\langle u, \bar H u \rangle$, và tìm độ đo phổ của $e_n$ đối với $\bar H^2 - 1$.
:::

::: exercise exr:spub-resolvent {level=1}
Cho $A$ tự liên hợp với độ đo giá trị phép chiếu $E$, và cho $z \notin \sigma(A)$. Chứng minh rằng $(A - z)^{-1} = \int (\lambda - z)^{-1} \, dE(\lambda)$ và $\lVert (A - z)^{-1} \rVert = 1/\operatorname{dist}(z, \sigma(A))$. Suy ra rằng $\lVert (A - z)^{-1} \rVert \le 1/|\operatorname{Im} z|$ với $z$ không thực.
:::

::: exercise exr:spub-integral-rules {level=2}
Chứng minh phần 4 của @prop:spub-integral. Trước hết chứng minh rằng $\mu_{I(g) x}$ có mật độ $|g|^2$ đối với $\mu_x$ khi $x \in D_g$, như trong @eq:spub-measure-change, và suy ra rằng $x \in D(I(f) I(g))$ khi và chỉ khi $x \in D_g \cap D_{fg}$. Chứng minh rằng $\langle y, I(f) x \rangle = \int f \, d\mu_{y, x}$ với $x \in D_f$ và mọi $y$. Cho một ví dụ trên $L^2(\mathbb{R})$ với $f g = 1$ mà $I(f) I(g) \ne I(f g)$, và một ví dụ với $f + g = 0$ mà $I(f) + I(g) \ne I(f + g)$.
:::

::: exercise exr:spub-spectrum-support {level=2}
Chứng minh phần 1 của @prop:spub-spectrum-support mà không dùng dạng nhân. Nếu $\lambda$ nằm ngoài giá của $E$, chứng minh rằng $\int (\lambda - t)^{-1} \, dE(t)$ bị chặn và là nghịch đảo của $\lambda - A$. Nếu $\lambda$ nằm trong giá, lấy các vectơ đơn vị $x_n$ trong ảnh của $E((\lambda - \frac1n, \lambda + \frac1n))$ và chứng minh rằng $\lVert (A - \lambda) x_n \rVert \le \frac1n$.
:::

::: exercise exr:spub-bounded-support {level=2}
Chứng minh rằng một toán tử tự liên hợp $A$ bị chặn khi và chỉ khi độ đo giá trị phép chiếu $E$ của nó có giá bị chặn, và rằng khi đó $\lVert A \rVert = \sup \{ |\lambda| : \lambda \in \operatorname{supp} E \}$. Suy ra rằng $1 \in \sigma(V)$ với phép biến đổi Cayley $V$ của một toán tử tự liên hợp không bị chặn $A$, mặc dù $1$ không bao giờ là một trị riêng của $V$.
:::

::: exercise exr:spub-eigenvalue-sequence {level=2}
Cho $(\lambda_n)$ là các số thực với $|\lambda_n| \to \infty$. Dựng một toán tử tự liên hợp $A$ trên $\ell^2$ có giải thức compact mà các trị riêng của nó, tính cả bội, là các $\lambda_n$. Mô tả $D(A)$, và chứng minh rằng $A$ không bị chặn và $D(A) \ne \ell^2$. Với $\lambda_n = n$, tìm một vectơ nằm trong $D(A^{1/2})$, được định nghĩa với $A \ge 0$ bằng phép tính hàm, mà không nằm trong $D(A)$.
:::

::: exercise exr:spub-gaussian-rn {level=2}
Tìm độ đo phổ của $u(x) = e^{-\pi |x|^2}$ đối với $-\Delta$ trên $\mathbb{R}^n$. Chứng minh rằng nó có mật độ $\frac{|S^{n-1}|}{4\pi} (\frac{\sqrt\lambda}{2\pi})^{n-1} \lambda^{-1/2} e^{-\lambda/2\pi}$ trên $(0, \infty)$, với $|S^{n-1}|$ là diện tích của mặt cầu đơn vị, và rằng khối lượng của nó là $2^{-n/2}$. Kiểm tra rằng $n = 1$ cho @eq:spub-gaussian-density, và tìm $\int \lambda \, d\mu_u = \lVert \nabla u \rVert^2$.
:::

::: exercise exr:spub-positive {level=3}
Gọi một toán tử tự liên hợp $A$ là dương, $A \ge 0$, nếu $\langle x, A x \rangle \ge 0$ với mọi $x \in D(A)$. Chứng minh rằng $A \ge 0$ khi và chỉ khi $\sigma(A) \subset [0, \infty)$. Chứng minh rằng với $A$ dương có đúng một toán tử tự liên hợp dương $B$ với $B^2 = A$, đó là $B = \int \sqrt\lambda \, dE(\lambda)$. Tìm $B$ với $A = -\frac{d^2}{dx^2}$ trên $H^2(\mathbb{R})$. Với $A = T^* T$, $T$ đóng và xác định trù mật, và công nhận rằng $A$ tự liên hợp và $D(A)$ là một lõi của $T$, chứng minh rằng $D(B) = D(T)$ và $\lVert B x \rVert = \lVert T x \rVert$.
:::

::: exercise exr:spub-joint-two {level=3}
Chứng minh @thm:spub-joint cho hai toán tử bằng một con đường khác. Với $A_1$ và $A_2$ giao hoán mạnh, cho $B_k = h(A_k)$ với $h(t) = t/\sqrt{1 + t^2}$, và chứng minh rằng $N = B_1 + i B_2$ là một toán tử chuẩn tắc bị chặn. Áp dụng @thm:spbd-normal cho $N$, chuyển độ đo giá trị phép chiếu của nó từ hình vuông mở $(-1, 1)^2$ sang $\mathbb{R}^2$ bằng nghịch đảo của $(h, h)$, và chứng minh rằng các độ đo biên là $E_{A_1}$ và $E_{A_2}$.
:::

::: exercise exr:spub-heat-limit {level=3}
Cho $A \ge 0$ tự liên hợp. Chứng minh rằng $e^{-tA} x \to E(\{0\}) x$ khi $t \to \infty$ với mọi $x$, trong đó $E(\{0\})$ là phép chiếu lên $\ker A$. Chứng minh rằng sự hội tụ là theo chuẩn khi và chỉ khi $0$ không phải là một điểm giới hạn của $\sigma(A)$. Với $-\Delta$ trên $\mathbb{R}^n$, chứng minh rằng $e^{t\Delta} u \to 0$ với mọi $u$ trong khi $\lVert e^{t\Delta} \rVert = 1$ với mọi $t$, và tìm tốc độ với $u = e^{-\pi |x|^2}$.
:::

::: exercise exr:spub-neumann {level=3}
Cho $(J_+ u)(x) = 2^{-1/2} u(|x|)$, một ánh xạ unita từ $L^2(0, \infty)$ lên các hàm chẵn trong $L^2(\mathbb{R})$, và cho $A_N = J_+^{-1} (-\frac{d^2}{dx^2}) J_+$ trên $J_+^{-1}(H^2(\mathbb{R}) \cap \{ \text{chẵn} \})$. Chứng minh rằng $A_N$ là $-u''$ với $u'(0) = 0$, rằng phép biến đổi cosin $(C u)(k) = \sqrt{2/\pi} \int_0^\infty u(x) \cos(kx) \, dx$ là unita trên $L^2(0, \infty)$, và rằng $A_N = C^{-1} M_{k^2} C$. Tìm nhân nhiệt của $A_N$ và so sánh nó với nhân Dirichlet của @chk:spub-examples.
:::

::: exercise exr:spub-compact-resolvent-proof {level=3}
Cho một phép chứng minh thứ hai của @thm:spub-compact-resolvent. Chứng minh rằng một toán tử tự liên hợp $A$ có giải thức compact khi và chỉ khi $E((-r, r))$ có hạng hữu hạn với mọi $r > 0$. Với một chiều, dùng $E((-r, r)) = R(i) \, g(A)$ với hàm bị chặn $g(\lambda) = (i - \lambda) \chi_{(-r, r)}(\lambda)$. Với chiều kia, xấp xỉ $R(i)$ theo chuẩn bằng $R(i) E((-r, r))$. Suy ra cả hai chiều của định lý từ đó.
:::

::: exercise exr:spub-nelson {level=4 source=nelson1959}
Cho $X$ là mặt Riemann của $\sqrt z$ bỏ đi điểm rẽ nhánh của nó: hai bản sao của mặt phẳng được cắt dọc theo $(-\infty, 0]$ và dán chéo với nhau, với độ đo diện tích. Mọi đường thẳng nằm ngang và mọi đường thẳng đứng của mặt phẳng không đi qua $0$ được nâng lên thành hai đường trong $X$, mỗi đường là một bản sao của $\mathbb{R}$. Cho $A$ và $B$ là $-i \frac{d}{ds}$ dọc theo các đường nằm ngang và các đường thẳng đứng này, được định nghĩa bằng phép biến đổi trên mỗi đường như trong @ex:spub-momentum. Khi đó $A$ và $B$ tự liên hợp, và $e^{isA}$ và $e^{itB}$ dời một hàm đi $s$ dọc theo các đường nằm ngang và đi $t$ dọc theo các đường thẳng đứng. Cho $D$ là các hàm trơn có giá compact trong $X$. Chứng minh rằng $A = -i \partial_x$ và $B = -i \partial_y$ trên $D$, rằng cả hai đưa $D$ vào chính nó, và rằng $A B u = B A u$ với $u \in D$. Cho $u \in D$ có giá gần điểm $(1, \frac12)$ của một tờ. Chứng minh rằng $e^{2iA} e^{iB} u$ và $e^{iB} e^{2iA} u$ khác nhau gần điểm $(-1, -\frac12)$ của cùng tờ đó, vì hai đường đi từ đó vượt qua điểm rẽ nhánh ở hai phía khác nhau. Kết luận rằng $A$ và $B$ không giao hoán mạnh.
:::

::: exercise exr:spub-stieltjes {level=4 source=stone1932}
Bài tập này cho một phép chứng minh thứ hai của @thm:spub-spectral. Cho $A$ tự liên hợp và $F_x(z) = \langle x, (A - z)^{-1} x \rangle$ với $\operatorname{Im} z > 0$.

1. Chứng minh rằng $F_x$ chỉnh hình, $\operatorname{Im} F_x(z) = \operatorname{Im} z \, \lVert (A - z)^{-1} x \rVert^2 > 0$, $|F_x(z)| \le \lVert x \rVert^2 / \operatorname{Im} z$, và $-i y F_x(i y) \to \lVert x \rVert^2$ khi $y \to \infty$.
2. Dùng biểu diễn Herglotz của các hàm như vậy, mà bạn có thể công nhận, để có một độ đo dương $\mu_x$ với khối lượng $\lVert x \rVert^2$ và $F_x(z) = \int (t - z)^{-1} \, d\mu_x(t)$, và chứng minh công thức nghịch đảo Stieltjes: $\frac12 \mu_x([a, b]) + \frac12 \mu_x((a, b)) = \lim_{\varepsilon \to 0} \frac1\pi \int_a^b \operatorname{Im} F_x(\lambda + i \varepsilon) \, d\lambda$.
3. Dùng đồng nhất thức phân cực để định nghĩa $E(\Omega)$ với $\langle y, E(\Omega) x \rangle = \mu_{y, x}(\Omega)$, và dùng đồng nhất thức giải thức để chứng minh rằng $E$ là một độ đo giá trị phép chiếu và $A = \int \lambda \, dE(\lambda)$.

Cuối cùng, với độ đo giá trị phép chiếu của một toán tử tự liên hợp $A$ bất kỳ, chứng minh rằng $\frac12 (E([a, b]) + E((a, b))) x = \lim_{\varepsilon \to 0} \frac{1}{2\pi i} \int_a^b (R(\lambda - i\varepsilon) - R(\lambda + i\varepsilon)) x \, d\lambda$, công thức của Stone.
:::

::: exercise exr:spub-compute-density {level=2 compute=true}
Với hàm `SpectralMeasure` của `examples/N12/functionalcalculus`, tính các nguyên tử và trọng số của $u = e^{-\pi x^2}$ cho hộp có độ dài $L = 40$ với $N = 512$. Các nguyên tử là $\lambda_k = 4\pi^2 k^2 / L^2$, và $\pm k$ cho cùng một nguyên tử. Ước lượng mật độ tại $\lambda_k$ bằng $2 w_k / (\lambda_{k + 1/2} - \lambda_{k - 1/2})$, với $\lambda_{k \pm 1/2} = 4\pi^2 (k \pm \frac12)^2 / L^2$, và so sánh nó với @eq:spub-gaussian-density với $k = 1, \dots, 100$. Sau đó so sánh $\mu_u([0, \lambda_{K + 1/2}])$ tính từ các trọng số với giá trị đúng $\frac{1}{\sqrt 2} \operatorname{erf} \sqrt{\lambda_{K + 1/2} / 2\pi}$ với $K = 1, \dots, 100$. Giải thích vì sao một biểu đồ tần suất với các ngăn $[\frac{j}{10}, \frac{j+1}{10})$ sẽ thất bại.
:::

::: exercise exr:spub-lean-cayley {level=2 lean=true}
Với $t$ thực, chứng minh trong Lean với Mathlib rằng biến đổi Cayley $(t - i)/(t + i)$ có chuẩn $1$: phát biểu `‖((t : ℂ) - Complex.I) / ((t : ℂ) + Complex.I)‖ = 1` với `t : ℝ`. Đưa nó về `Complex.normSq` của tử số và của mẫu số, cả hai đều bằng $t^2 + 1$, và kết thúc bằng `field_simp`.
:::

## Cùng trao đổi

- Giải thích cho một bạn cùng lớp vì sao $f(\lambda) = \lambda$ cho toàn bộ $A$, và vì sao cần đến các miền xác định ngay khi $f$ không bị chặn.
- @thm:spub-spectral chuyển độ đo từ đường tròn sang đường thẳng. Thảo luận xem điểm $1$ của đường tròn có ý nghĩa gì đối với $A$, và vì sao nó không mang khối lượng.
- Thảo luận xem toán tử hộp của @sec:spub-computing có phải là một mô hình tốt của $-\frac{d^2}{dx^2}$ trên đường thẳng không: phổ của nó rời rạc, nhưng $f(A_L) u$ gần với $f(A) u$ với hàm Gauss.
- Dự án: tính dòng nhiệt của hằng số $1$ trên $(0, \pi)$ bằng @alg:spub-sine-calculus với $m = 64, 128, 256$, và so sánh chuỗi của @ex:spub-heat-interval với $t$ nhỏ.
