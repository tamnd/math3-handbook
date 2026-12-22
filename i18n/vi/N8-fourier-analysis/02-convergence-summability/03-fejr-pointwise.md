---
title: "Sự hội tụ tại một điểm"
source: content/N8-fourier-analysis/02-convergence-summability/03-fejr-pointwise.md
source_hash: "591a7330"
translator: agent
reviewed_by: ""
---

Các kết quả của mục này dựa trên bổ đề Riemann-Lebesgue của Chương 1: $\hat g(n) \to 0$ khi $|n| \to \infty$ với $g$ khả tích. Áp dụng cho $\hat g(\pm n)$, nó cho $\int_{-\pi}^{\pi} g(t) \sin Nt \, dt \to 0$ và $\int_{-\pi}^{\pi} g(t) \cos Nt \, dt \to 0$ khi $N \to \infty$.

## Địa phương hóa

Công thức cộng của hàm sin tách dạng đóng của $D_N$:
$$ D_N(t) = \frac{\sin Nt \cos \frac{t}{2} + \cos Nt \sin \frac{t}{2}}{\sin \frac{t}{2}} = \sin Nt \cot \frac{t}{2} + \cos Nt , \qquad 0 < |t| \le \pi . $$ {#eq:fejr-dirichlet-split}

::: proposition prop:fejr-localization (Địa phương hóa) {lean="none: Mathlib has no Dirichlet kernel and no localization principle"}
1. Cho $g$ khả tích trên $[-\pi, \pi]$ và $0 < \delta \le \pi$. Khi đó $\int_{\delta \le |t| \le \pi} g(t) D_N(t) \, dt \to 0$ khi $N \to \infty$.
2. Cho $f$ và $g$ khả tích trên đường tròn và bằng nhau trên một khoảng mở chứa $\theta$. Khi đó $S_N f(\theta) - S_N g(\theta) \to 0$ khi $N \to \infty$.
:::

::: proof
Phần 1. Đặt $G(t) = g(t) \cot \frac{t}{2}$ với $\delta \le |t| \le \pi$ và $G(t) = 0$ với $|t| < \delta$, và gọi $g_\delta$ là tích của $g$ với hàm chỉ tiêu của tập $\delta \le |t| \le \pi$. Trên tập đó, $|\cot \frac{t}{2}| \le 1/\sin \frac{\delta}{2}$, nên $G$ khả tích. Theo @eq:fejr-dirichlet-split,
$$ \int_{\delta \le |t| \le \pi} g(t) D_N(t) \, dt = \int_{-\pi}^{\pi} G(t) \sin Nt \, dt + \int_{-\pi}^{\pi} g_\delta(t) \cos Nt \, dt , $$
và cả hai tích phân dần tới $0$ theo bổ đề Riemann-Lebesgue.

Phần 2. Chọn $\delta \in (0, \pi]$ sao cho $f = g$ trên $(\theta - \delta, \theta + \delta)$, và đặt $h = f - g$. Theo @prop:fejr-dirichlet-formula,
$$ S_N f(\theta) - S_N g(\theta) = \frac{1}{2\pi} \int_{-\pi}^{\pi} h(\theta - t) D_N(t) \, dt = \frac{1}{2\pi} \int_{\delta \le |t| \le \pi} h(\theta - t) D_N(t) \, dt , $$
vì $h(\theta - t) = 0$ với $|t| < \delta$. Phần 1, áp dụng cho $t \mapsto h(\theta - t)$, cho thấy đại lượng này dần tới $0$.
:::

Phần 2 là **nguyên lý địa phương hóa Riemann** [@riemann1867]. @fig:fejr-localization minh họa nó cho sóng vuông $w$ và hàm $g$ bằng $1$ trên $(\frac{\pi}{4}, \frac{3\pi}{4})$ và bằng $0$ ở chỗ khác.

::: figure fig:fejr-localization {fig=n8-fejr-localization width=0.95}
(a) Sóng vuông $w$ và hàm $g$ bằng $1$ trên $(\frac{\pi}{4}, \frac{3\pi}{4})$, cùng với $S_{20} w$ và $S_{20} g$. Gần $\frac{\pi}{2}$, hai hàm trùng nhau. (b) Hiệu $S_N w - S_N g$ với $N = 20$ và $N = 80$. Gần $\frac{\pi}{2}$, hiệu dần tới $0$; xa các bước nhảy, nó dần tới $w - g$.
:::

## Tiêu chuẩn Dini

Vì $D_N$ là hàm chẵn, phép đổi biến $t \mapsto -t$ trên $[-\pi, 0]$ gập tích phân của @prop:fejr-dirichlet-formula lên $[0, \pi]$. Cùng với $\frac{1}{2\pi} \int_0^\pi D_N = \frac12$, điều này cho, với mọi số $c$,
$$ S_N f(\theta) - c = \frac{1}{2\pi} \int_0^\pi \varphi(t) D_N(t) \, dt , \qquad \varphi(t) = f(\theta + t) + f(\theta - t) - 2c . $$ {#eq:fejr-symmetric}

::: theorem thm:fejr-dini (Tiêu chuẩn Dini) {lean="none: Mathlib has no Dini test for pointwise convergence of Fourier series"}
Cho $f$ khả tích trên đường tròn, $\theta$ là một điểm và $c$ là một số, và $\varphi$ như trong @eq:fejr-symmetric. Nếu
$$ \int_0^\pi \frac{|\varphi(t)|}{t} \, dt < \infty , $$
thì $S_N f(\theta) \to c$ khi $N \to \infty$.
:::

::: proof
Trên $(0, \pi]$, $\sin \frac{t}{2} \ge \frac{t}{\pi}$, nên $|\cot \frac{t}{2}| \le \frac{\pi}{t}$. Đặt $G(t) = \varphi(t) \cot \frac{t}{2}$ với $0 < t \le \pi$ và $G = 0$ trên $[-\pi, 0]$. Theo giả thiết, $\int |G| \le \pi \int_0^\pi |\varphi(t)|/t \, dt < \infty$, nên $G$ khả tích. Gọi $\varphi_+$ là hàm bằng $\varphi$ trên $(0, \pi]$ và bằng $0$ trên $[-\pi, 0]$; nó khả tích vì $f$ khả tích. Theo @eq:fejr-symmetric và @eq:fejr-dirichlet-split,
$$ S_N f(\theta) - c = \frac{1}{2\pi} \int_{-\pi}^{\pi} G(t) \sin Nt \, dt + \frac{1}{2\pi} \int_{-\pi}^{\pi} \varphi_+(t) \cos Nt \, dt , $$
và cả hai tích phân dần tới $0$ theo bổ đề Riemann-Lebesgue.
:::

Đây là **tiêu chuẩn Dini** [@dini1880]. Với $c = f(\theta)$, nó áp dụng được khi $f$ Lipschitz tại $\theta$, tức là $|f(\theta + t) - f(\theta)| \le K |t|$ với $|t| \le \eta$, với một $K$ nào đó và $\eta > 0$. Khi đó $|\varphi(t)|/t \le 2K$ trên $(0, \eta]$, và trên $[\eta, \pi]$ thương không vượt quá $|\varphi(t)|/\eta$, một hàm khả tích. Vậy chuỗi hội tụ về $f(\theta)$ tại những điểm mà $f$ khả vi.

::: example ex:fejr-pointwise-waves (Sóng vuông và sóng răng cưa)
Tại một điểm $\theta \in (0, \pi)$, sóng vuông $w$ là hằng gần $\theta$, nên $\varphi = 0$ gần $t = 0$ với $c = 1$, và tiêu chuẩn Dini cho $S_N w(\theta) \to 1$. Với $\theta \in (-\pi, 0)$, giới hạn là $-1$. Tại $\theta = 0$, $w(t) + w(-t) = 0$ với $0 < t < \pi$, nên $\varphi = 0$ với $c = 0$. Tại $\theta = \pi$, $w(\pi + t) = -1$ và $w(\pi - t) = 1$ với $0 < t < \pi$, nên một lần nữa $c = 0$ thỏa mãn.

Sóng răng cưa $v(\theta) = \theta$ trên $(-\pi, \pi)$ là Lipschitz với $K = 1$ tại mỗi $\theta \in (-\pi, \pi)$, nên $S_N v(\theta) \to \theta$. Tại $\theta = \pi$, $v(\pi + t) + v(\pi - t) = (t - \pi) + (\pi - t) = 0$ với $0 < t < \pi$. Vậy cả hai chuỗi hội tụ khắp nơi về trung bình của hai giới hạn một phía. Tại $\theta = \frac{\pi}{2}$, @eq:fejr-sawtooth-sum cho chuỗi Leibniz $2 (1 - \frac13 + \frac15 - \dots) = \frac{\pi}{2}$.
:::

## Tiêu chuẩn của Dirichlet và Jordan

Tiêu chuẩn thứ hai thay vào đó đòi hỏi biến phân bị chặn gần $\theta$. Chứng minh của nó cần một chặn cho các tích phân của $D_N$ trên các khoảng.

::: lemma lem:fejr-dirichlet-integrals (Các tích phân của nhân Dirichlet bị chặn) {lean="none: Mathlib has no Dirichlet kernel"}
Số $M = \sup \big\{ \big| \int_a^b D_N(t) \, dt \big| : N \ge 0, \ 0 \le a \le b \le \pi \big\}$ là hữu hạn.
:::

::: proof
Trước hết, $\big| \int_\alpha^\beta \frac{\sin u}{u} \, du \big| \le 3$ với $0 \le \alpha \le \beta$. Phần của $[\alpha, \beta]$ nằm trong $[0, 1]$ đóng góp không quá $1$, vì $|\sin u| \le u$. Trên phần $[A, B]$ với $A \ge 1$, lấy tích phân từng phần cho
$$ \int_A^B \frac{\sin u}{u} \, du = \frac{\cos A}{A} - \frac{\cos B}{B} - \int_A^B \frac{\cos u}{u^2} \, du , $$
có giá trị tuyệt đối không vượt quá $\frac1A + \frac1B + (\frac1A - \frac1B) = \frac2A \le 2$.

Tiếp theo, đặt $h(t) = \frac{1}{\sin(t/2)} - \frac{2}{t}$ trên $(0, \pi]$. Hàm này liên tục, và $h(t) = \frac{t/2 - \sin(t/2)}{(t/2) \sin(t/2)} \to 0$ khi $t \to 0$, vì tử số không vượt quá $(t/2)^3/6$. Vậy $|h| \le H$ trên $(0, \pi]$ với một số $H$ nào đó. Bây giờ $D_N(t) = \frac{2 \sin((N + \frac12) t)}{t} + h(t) \sin \big( (N + \frac12) t \big)$, và phép đổi biến $u = (N + \frac12) t$ cho
$$ \Big| \int_a^b D_N(t) \, dt \Big| \le 2 \Big| \int_{(N + \frac12) a}^{(N + \frac12) b} \frac{\sin u}{u} \, du \Big| + \pi H \le 6 + \pi H . $$
:::

::: theorem thm:fejr-jordan (Tiêu chuẩn của Dirichlet và Jordan) {lean="none: Mathlib has no Dirichlet-Jordan test for functions of bounded variation"}
Cho $f$ là hàm giá trị thực, khả tích trên đường tròn, và giả sử $f$ có biến phân bị chặn trên $[\theta - \eta, \theta + \eta]$ với một $\eta \in (0, \pi]$ nào đó. Khi đó các giới hạn một phía $f(\theta+)$ và $f(\theta-)$ tồn tại, và
$$ S_N f(\theta) \to \tfrac12 \big( f(\theta+) + f(\theta-) \big) \qquad (N \to \infty) . $$
:::

::: proof
Theo @thm:bv-jordan, $f$ là một hằng số cộng với hiệu của hai hàm tăng trên $[\theta - \eta, \theta + \eta]$. Các hàm đơn điệu có giới hạn một phía, nên $f(\theta\pm)$ tồn tại. Đặt $c = \frac12 (f(\theta+) + f(\theta-))$ và cho $\varphi$ như trong @eq:fejr-symmetric.

Bước 1: tách $\varphi$. Trên $(0, \eta]$, $\varphi$ là tổng của $t \mapsto f(\theta + t)$ và $t \mapsto f(\theta - t)$, trừ đi một hằng số, nên nó có biến phân bị chặn ở đó, và $\varphi(t) \to 0$ khi $t \to 0+$. Đặt $\varphi(0) = 0$; thay đổi tại một điểm giữ biến phân hữu hạn và không làm thay đổi tích phân @eq:fejr-symmetric. Theo @thm:bv-jordan trên $[0, \eta]$, $\varphi = p - n$ với $p$ và $n$ tăng và $p(0) = n(0) = 0$. Các giới hạn $p(0+)$ và $n(0+)$ tồn tại và bằng nhau, vì $\varphi(0+) = 0$; gọi chúng là $d$. Đặt $\psi_1 = p - d$ và $\psi_2 = n - d$ trên $(0, \eta]$, và $\psi_1(0) = \psi_2(0) = 0$. Khi đó $\psi_1$ và $\psi_2$ tăng và không âm trên $[0, \eta]$, chúng dần tới $0$ khi $t \to 0+$, và $\varphi = \psi_1 - \psi_2$.

Bước 2: tích phân gần $0$. Cho $\psi$ tăng trên $[0, \delta]$ với $0 \le \psi \le \varepsilon$. Với $0 \le s < \varepsilon$, tập $E_s = \{ t \in [0, \delta] : \psi(t) > s \}$ hoặc rỗng hoặc là một khoảng có đầu mút phải $\delta$, vì $\psi$ tăng. Viết $\psi(t) = \int_0^\varepsilon \mathbf{1}_{E_s}(t) \, ds$. Hàm dưới dấu tích phân $\mathbf{1}_{E_s}(t) D_N(t)$ đo được trên $[0, \delta] \times [0, \varepsilon]$ và bị chặn bởi $2N + 1$, nên định lý Fubini cho
$$ \Big| \int_0^\delta \psi(t) D_N(t) \, dt \Big| = \Big| \int_0^\varepsilon \Big( \int_{E_s} D_N(t) \, dt \Big) ds \Big| \le \varepsilon M , $$
với $M$ lấy từ @lem:fejr-dirichlet-integrals.

Bước 3: giới hạn. Cho $\varepsilon > 0$. Theo Bước 1, có $\delta \in (0, \eta]$ với $\psi_1(\delta) \le \varepsilon$ và $\psi_2(\delta) \le \varepsilon$. Bước 2, áp dụng cho $\psi_1$ và cho $\psi_2$ trên $[0, \delta]$, cho $\big| \frac{1}{2\pi} \int_0^\delta \varphi D_N \big| \le \frac{\varepsilon M}{\pi}$. Thác triển $\varphi$ lên $[-\pi, 0)$ bằng $0$. Phần 1 của @prop:fejr-localization cho $\int_\delta^\pi \varphi D_N \to 0$. Vậy theo @eq:fejr-symmetric, $\limsup_N |S_N f(\theta) - c| \le \frac{\varepsilon M}{\pi}$ với mọi $\varepsilon > 0$.
:::

Đây là **tiêu chuẩn Dirichlet-Jordan**. Dirichlet chứng minh nó năm 1829 cho các hàm có hữu hạn cực đại, cực tiểu và bước nhảy [@dirichlet1829], và Jordan mở rộng nó cho biến phân bị chặn năm 1881, khi ông đưa ra khái niệm này [@jordan1881]. Với $f$ giá trị phức, hãy áp dụng nó cho phần thực và phần ảo.

::: check chk:fejr-pointwise
1. Cho $f = 0$ trên $(-1, 1)$, thác triển lên đường tròn theo một cách khả tích bất kỳ. $\lim_N S_N f(0)$ bằng bao nhiêu?
2. Trong chứng minh của @thm:fejr-dini, giả thiết được dùng ở đâu, và chỗ nào chỉ dùng tính khả tích của $f$?
3. Hàm $f = 1$ trên $[0, \pi)$ và $f = 0$ trên $[-\pi, 0)$ có biến phân bị chặn. Chuỗi Fourier của nó hội tụ về đâu tại $0$, tại $\frac{\pi}{2}$ và tại $\pi$?
:::
