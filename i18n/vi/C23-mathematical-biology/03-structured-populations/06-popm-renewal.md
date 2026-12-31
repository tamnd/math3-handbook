---
title: Tuổi liên tục và phương trình đổi mới
source: content/C23-mathematical-biology/03-structured-populations/06-popm-renewal.md
source_hash: "1d1bbaa2"
translator: agent
reviewed_by: ""
---

Một ma trận Leslie đếm các con vật trong các lớp một năm. Nhiều loài sinh đẻ vào mọi thời điểm trong năm, và các lớp một năm che mất cách các lần sinh này trải ra. Sharpe và Lotka năm 1911, và McKendrick năm 1926, coi tuổi là một biến liên tục [@bacaer2008, Chapters 18 and 24]. Khi đó số sinh thỏa mãn một phương trình tích phân. Số sinh có tăng theo một tốc độ mũ không, và cấu trúc tuổi có ổn định không?

## Mô hình

::: definition def:popm-maternity (Sự sống sót, độ mắn đẻ và sự sinh sản theo tuổi) {lean="none: một mô hình của bộ sách, không có tương ứng trong Mathlib"}
Cho $\ell : [0, \infty) \to [0, 1]$ là hàm không tăng với $\ell(0) = 1$, và cho $f : [0, \infty) \to [0, \infty)$ đo được. Số $\ell(a)$ là xác suất để một con cái mới sinh sống tới tuổi $a$, và $f(a)$ là tốc độ đẻ con cái của một con cái ở tuổi $a$. Tích
$$ k(a) = \ell(a) f(a) $$ {#eq:popm-maternity}
là **hàm sinh sản theo tuổi**. Cho $n_0 \ge 0$ đo được trên $[0, \infty)$, với $n_0(b) = 0$ ở những nơi $\ell(b) = 0$. Với một hàm đo được $B \ge 0$ trên $[0, \infty)$, mật độ tuổi tại thời điểm $t \ge 0$ là
$$ n(t, a) = \begin{cases} B(t - a) \, \ell(a) , & 0 \le a < t , \\ n_0(a - t) \, \ell(a) / \ell(a - t) , & a \ge t , \end{cases} $$ {#eq:popm-age-density}
trong đó dòng thứ hai bằng $0$ nếu $\ell(a - t) = 0$. Hàm $B$ là tốc độ sinh của mô hình nếu $B(t) = \int_0^\infty f(a) \, n(t, a) \, da$ với mọi $t \ge 0$.
:::

Số $k(a) \, da$ là số trung bình các con cái mà một con cái mới sinh đẻ ra giữa tuổi $a$ và tuổi $a + da$. Vậy $R_0 = \int_0^\infty k(a) \, da$ là số trung bình các con cái trong cả một đời, như trong @eq:popm-r0-leslie. Dòng thứ nhất của @eq:popm-age-density đếm các con cái sinh ra tại thời điểm $t - a$ mà còn sống. Dòng thứ hai đếm các con cái có tuổi $b = a - t$ tại thời điểm $0$: mỗi con sống tiếp tới tuổi $a$ với xác suất $\ell(a) / \ell(b)$. Với $\ell(a) = \exp(-\int_0^a \mu)$ và một tốc độ chết liên tục $\mu$, mọi nghiệm thuộc lớp $C^1$ của phương trình McKendrick @eq:pfo-age đều có dạng này, theo phần 1 của @prop:pfo-population. Ta lấy @eq:popm-age-density làm mô hình, nên $\ell$ không cần có đạo hàm.

Thay @eq:popm-age-density vào tốc độ sinh. Với $a < t$, hàm dưới dấu tích phân là $k(a) B(t - a)$. Với $a \ge t$, đặt $b = a - t$, và dùng $f(a) \ell(a) = k(a)$. Khi đó
$$ B(t) = G(t) + \int_0^t k(a) \, B(t - a) \, da , \qquad G(t) = \int_0^\infty n_0(b) \, \frac{k(b + t)}{\ell(b)} \, db , $$ {#eq:popm-lotka-renewal}
với hàm dưới dấu tích phân bằng $0$ ở những nơi $\ell(b) = 0$. Hàm $G(t)$ là tốc độ sinh tại thời điểm $t$ từ các con cái còn sống tại thời điểm $0$. Đây là phương trình đổi mới của Lotka. Nếu tích phân chạy trên mọi $a \ge 0$ và không có $G$, thì $B(t) = e^{rt}$ là nghiệm của $B(t) = \int_0^\infty k(a) B(t - a) \, da$ khi và chỉ khi
$$ \psi(r) = \int_0^\infty e^{-ra} \, k(a) \, da = 1 . $$ {#eq:popm-lotka}
Đây là phương trình Euler-Lotka trong thời gian liên tục. Thay $k$ bằng các khối lượng điểm $\ell_i f_i$ tại các tuổi $i = 1, \ldots, m$, và đặt $\lambda = e^r$. Khi đó @eq:popm-lotka trở thành @eq:popm-euler-lotka. Với một nghiệm $r$, đặt
$$ \kappa = \int_0^\infty a \, e^{-ra} \, k(a) \, da . $$ {#eq:popm-kappa}
Đây là tuổi trung bình của các con mẹ tại các lần sinh trong một quần thể tăng với tốc độ $r$, dạng liên tục của $\bar T$ trong @eq:popm-leslie-vectors.

## Khi nào tốc độ tồn tại

Đặt $I = \{ s \in \mathbb{R} : \psi(s) < \infty \}$. Với một ma trận Leslie, @eq:popm-euler-lotka có một nghiệm dương theo @prop:popm-euler-lotka. Trong thời gian liên tục, phương trình có thể không có nghiệm.

::: lemma lem:popm-lotka-root (Nghiệm của phương trình Euler-Lotka) {lean="none: Mathlib có các tích phân, nhưng không có mệnh đề này về biến đổi Laplace của một hàm sinh sản theo tuổi"}
Cho $k \ge 0$ đo được, không bằng $0$ hầu khắp nơi, và cho $I$ khác rỗng.

1. Tập $I$ là một khoảng không bị chặn về bên phải. Trên $I$, hàm $\psi$ liên tục và giảm ngặt, và $\psi(s) \to 0$ khi $s \to \infty$.
2. Phương trình @eq:popm-lotka có nhiều nhất một nghiệm. Nó có nghiệm khi và chỉ khi $\psi(s) \ge 1$ với một $s \in I$ nào đó. Nếu $r$ là nghiệm và $I$ có một điểm $s < r$, thì $\kappa < \infty$.
3. Nếu $r$ là một nghiệm, thì $r > 0$ khi và chỉ khi $R_0 > 1$, $r = 0$ khi và chỉ khi $R_0 = 1$, và $r < 0$ khi và chỉ khi $R_0 < 1$.
4. Nếu $R_0 < \infty$ và $k = 0$ hầu khắp nơi bên ngoài một khoảng $[0, A]$, thì $I = \mathbb{R}$, nghiệm $r$ tồn tại, và $\kappa < \infty$.
:::

::: proof
*Phần 1.* Cho $s \in I$ và $s' > s$. Với $a \ge 0$, ta có $e^{-s'a} k(a) \le e^{-sa} k(a)$, nên $s' \in I$. Với $s < s'$ trong $I$, hàm $(e^{-sa} - e^{-s'a}) k(a)$ là $\ge 0$, và nó $> 0$ trên tập $\{ a > 0 : k(a) > 0 \}$. Tập này có độ đo dương, nên $\psi(s) > \psi(s')$.

Cho $s_n \to s$ với $s_n, s \in I$. Nếu $I$ có một điểm $s_1 < s$, thì $s_n > s_1$ với $n$ lớn. Nếu không, $s$ là điểm nhỏ nhất của $I$, nên $s_n \ge s$ và ta đặt $s_1 = s$. Trong cả hai trường hợp, $e^{-s_n a} k(a) \le e^{-s_1 a} k(a)$ với $n$ lớn, và cận này khả tích. Theo định lý hội tụ bị trội, $\psi(s_n) \to \psi(s)$. Khi $s \to \infty$, hàm dưới dấu tích phân dần tới $0$ tại mỗi $a > 0$, với cùng cận đó, nên $\psi(s) \to 0$.

*Phần 2.* Một hàm giảm ngặt nhận giá trị $1$ nhiều nhất một lần. Nếu $\psi(s) \ge 1$ với một $s \in I$, thì $\psi$ liên tục trên $[s, \infty)$ và dần tới $0$, nên nó nhận giá trị $1$ theo định lý giá trị trung gian. Chiều ngược lại là hiển nhiên. Cho $s < r$ với $s \in I$. Vì $x e^{-x} \le 1/e$ với $x \ge 0$,
$$ a \, e^{-ra} = a \, e^{-(r - s) a} \, e^{-sa} \le \frac{e^{-sa}}{e \, (r - s)} , $$
nên $\kappa \le \psi(s) / (e (r - s)) < \infty$.

*Phần 3.* Để ý rằng $\psi(0) = R_0$, có thể bằng $\infty$. Nếu $r > 0$, thì hoặc $0 \notin I$ và $R_0 = \infty$, hoặc $0 \in I$ và $R_0 = \psi(0) > \psi(r) = 1$. Nếu $r = 0$, thì $R_0 = 1$. Nếu $r < 0$, thì $0 \in I$ theo phần 1, và $R_0 < \psi(r) = 1$. Ba trường hợp của $r$ loại trừ nhau và phủ mọi trường hợp, và ba trường hợp của $R_0$ cũng vậy. Vậy ba phép kéo theo là các điều kiện tương đương.

*Phần 4.* Với $s \in \mathbb{R}$ và $0 \le a \le A$, ta có $e^{-sa} \le e^{\lvert s \rvert A}$, nên $\psi(s) \le e^{\lvert s \rvert A} R_0 < \infty$ và $I = \mathbb{R}$. Khi $\varepsilon \downarrow 0$, $\int_\varepsilon^A k \to R_0 > 0$, nên $c = \int_\varepsilon^A k > 0$ với một $\varepsilon > 0$ nào đó. Với $s < 0$, $\psi(s) \ge e^{-s \varepsilon} c$, và số này dần tới $\infty$ khi $s \to -\infty$. Vậy phần 2 cho nghiệm, và $r - 1 \in I$ cho $\kappa < \infty$.
:::

::: example ex:popm-no-root (Không có tốc độ)
Cho $k(a) = c \, e^{-a} / (1 + a^2)$ với $c > 0$. Khi đó $I = [-1, \infty)$, và $\psi$ lớn nhất tại $-1$, với $\psi(-1) = c \int_0^\infty (1 + a^2)^{-1} \, da = c \pi / 2$. Với $c < 2/\pi$, phương trình @eq:popm-lotka không có nghiệm. Với $c = 2 / \pi$, nghiệm là $r = -1$, đầu mút của $I$, và $\kappa = c \int_0^\infty a / (1 + a^2) \, da = \infty$. Vậy phần 2 cần một điểm của $I$ nằm dưới $r$.
:::

## Số sinh tăng với tốc độ $r$

Kế hoạch của chứng minh. Nhân @eq:popm-lotka-renewal với $e^{-rt}$. Hàm nhân mới $e^{-ra} k(a)$ là một mật độ xác suất có trung bình $\kappa$. Vậy phương trình mới là một phương trình đổi mới của P4 cho một khoảng cách có mật độ này. P4 cho một nghiệm bị chặn địa phương và, theo định lý đổi mới then chốt, giới hạn của nó. Một mật độ không có nguyên tử, nên phân phối của khoảng cách không có dạng lưới.

::: theorem thm:popm-renewal (Số sinh tăng với tốc độ $r$) {lean="none: chứng minh dùng định lý đổi mới then chốt của P4, định lý này chưa có chứng minh Lean trong bộ sách này"}
Cho $k \ge 0$ đo được, cho $r$ là một nghiệm thực của @eq:popm-lotka, và cho $\kappa < \infty$. Cho $G : [0, \infty) \to \mathbb{R}$ đo được và bị chặn địa phương, và cho $z(t) = e^{-rt} G(t)$ khả tích Riemann trực tiếp (@def:renw-dri). Khi đó:

1. Phương trình $B(t) = G(t) + \int_0^t k(a) B(t - a) \, da$ với $t \ge 0$ có đúng một nghiệm $B$ đo được và bị chặn địa phương.
2. Khi $t \to \infty$,
$$ e^{-rt} B(t) \to c^* = \frac{1}{\kappa} \int_0^\infty e^{-rt} G(t) \, dt . $$ {#eq:popm-renewal-limit}
:::

::: proof
Đặt $\tilde k(a) = e^{-ra} k(a)$. Khi đó $\tilde k \ge 0$, $\int_0^\infty \tilde k = \psi(r) = 1$ và $\int_0^\infty a \tilde k(a) \, da = \kappa$. Cho $X$ có mật độ $\tilde k$. Một điểm đơn lẻ có độ đo $0$, nên $\mathbb{P}(X > 0) = 1$, và $\mathbb{E} X = \kappa \in (0, \infty)$. Các khoảng cách i.i.d. $X_1, X_2, \ldots$ có phân phối của $X$ tạo thành một quá trình đổi mới (@def:renw-process).

Với một hàm $B$ đo được và bị chặn địa phương, đặt $Z(t) = e^{-rt} B(t)$. Vì $e^{-rt} = e^{-ra} e^{-r(t - a)}$, ta có $e^{-rt} k(a) B(t - a) = \tilde k(a) Z(t - a)$. Vậy $B$ là nghiệm của phương trình trong phần 1 khi và chỉ khi
$$ Z(t) = z(t) + \int_0^t \tilde k(a) \, Z(t - a) \, da = z(t) + \mathbb{E}\big[ Z(t - X) \, \mathbf{1}_{\{X \le t\}} \big] , $$
đó là @eq:renw-equation. Các hàm $e^{rt}$ và $e^{-rt}$ bị chặn trên mỗi $[0, T]$, nên $B \mapsto Z$ là một song ánh trên tập các hàm đo được và bị chặn địa phương. Vì $G$ đo được và bị chặn địa phương, $z(t) = e^{-rt} G(t)$ cũng vậy. Theo @prop:renw-equation, có đúng một hàm $Z$ đo được và bị chặn địa phương, và điều này chứng minh phần 1.

Với phần 2, cho $d > 0$. Tập $\{d, 2d, \ldots\}$ đếm được, nên nó có xác suất $0$ dưới một mật độ, và phân phối của $X$ không có dạng lưới (@def:renw-arithmetic). Phần 1 của @thm:renw-key cho $Z(t) \to \frac{1}{\kappa} \int_0^\infty z$.
:::

Chứng minh chỉ dùng $k$ qua mật độ $\tilde k$: nó cần $k$ đo được, $\psi(r) = 1$ và $\kappa < \infty$. Nó không cần $k$ liên tục, thậm chí không cần liên tục hầu khắp nơi, và không cần cận nào cho $f$. Điều kiện về tính chính quy được đặt lên $G$, qua tính khả tích Riemann trực tiếp. Với một tốc độ chết liên tục và một hàm $f$ bị chặn, liên tục từng khúc và bằng $0$ trên một tuổi nào đó, @prop:pfo-population của N9 tìm các nghiệm mũ và dấu của tốc độ. Định lý thêm vào giới hạn cho mọi điểm xuất phát.

Để kiểm tra tính khả tích Riemann trực tiếp, ta dùng một cận kiểu như @lem:renw-dri-monotone.

::: lemma lem:popm-dri-bound (Một cận cho tính khả tích Riemann trực tiếp) {lean="none: tính khả tích Riemann trực tiếp chưa có trong Mathlib"}
Cho $z : [0, \infty) \to \mathbb{R}$ liên tục, và cho $\lvert z \rvert \le M$, trong đó $M : [0, \infty) \to [0, \infty)$ không tăng với $\int_0^\infty M < \infty$. Khi đó $z$ khả tích Riemann trực tiếp.
:::

::: proof
Cho $\delta > 0$, và gọi $\overline z_k$ và $\underline z_k$ là cận trên đúng và cận dưới đúng của $z$ trên $[k\delta, (k+1)\delta)$. Vì $M$ không tăng, ở đó $\sup \lvert z \rvert \le M(k\delta)$, và $\delta M(k \delta) \le \int_{(k-1)\delta}^{k\delta} M$ với $k \ge 1$. Vậy
$$ \delta \sum_{k \ge 0} M(k\delta) \le \delta M(0) + \int_0^\infty M < \infty . $$
Cho $\varepsilon > 0$, và chọn $T$ với $\int_T^\infty M < \varepsilon$. Cho $\delta \le 1$. Với $k \delta \ge T + 1$, ta có $\overline z_k - \underline z_k \le 2 M(k\delta)$ và $(k - 1)\delta \ge T$, nên các $k$ này đóng góp nhiều nhất $2 \int_T^\infty M < 2 \varepsilon$ vào $\delta \sum_k (\overline z_k - \underline z_k)$. Hàm $z$ liên tục đều trên $[0, T + 2]$. Vậy có $\eta \in (0, 1]$ với $\lvert z(s) - z(u) \rvert < \varepsilon / (T + 2)$ với mọi $s, u \in [0, T + 2]$ thỏa mãn $\lvert s - u \rvert \le \eta$. Cho $\delta \le \eta$. Với $k \delta < T + 1$, khoảng $[k\delta, (k+1)\delta)$ nằm trong $[0, T + 2]$, nên $\overline z_k - \underline z_k \le \varepsilon / (T + 2)$. Có nhiều nhất $(T + 1)/\delta + 1$ giá trị $k$ như vậy, nên chúng đóng góp nhiều nhất $(T + 1 + \delta) \, \varepsilon / (T + 2) \le \varepsilon$. Do đó $\delta \sum_k (\overline z_k - \underline z_k) < 3 \varepsilon$ với mọi $\delta \le \eta$, và @eq:renw-dri đúng.
:::

## Phân bố tuổi ổn định

Định lý nói về số sinh. Mật độ tuổi suy ra từ @eq:popm-age-density. Đặt $\tilde\ell(a) = e^{-ra} \ell(a)$ và $W = \int_0^\infty \tilde\ell$. Một điểm xuất phát có dạng $n_0 = h \, \tilde\ell$, với $h$ bị chặn, không vượt quá một bội của hình dạng ổn định.

::: corollary cor:popm-stable-age (Các tuổi ổn định dần) {lean="none: chứng minh dùng định lý đổi mới then chốt của P4, định lý này chưa có chứng minh Lean trong bộ sách này"}
Cho $\ell$, $f$ và $k$ như trong @def:popm-maternity. Cho $r$ là một nghiệm thực của @eq:popm-lotka với $\kappa < \infty$, và cho $W < \infty$. Cho $n_0(b) = h(b) \, e^{-rb} \ell(b)$, trong đó $h$ đo được với $0 \le h \le C$. Đặt $\tilde k(a) = e^{-ra} k(a)$ và $\tilde K(b) = \int_b^\infty \tilde k$.

1. Phương trình @eq:popm-lotka-renewal có đúng một nghiệm $B$ đo được và bị chặn địa phương. Nghiệm này $\ge 0$, và $e^{-rt} B(t) \to c^*$ với
$$ c^* = \frac{1}{\kappa} \int_0^\infty h(b) \, \tilde K(b) \, db \in [0, C] . $$ {#eq:popm-stable-constant}
2. Với $n$ lấy từ @eq:popm-age-density, $\int_0^\infty \lvert e^{-rt} n(t, a) - c^* e^{-ra} \ell(a) \rvert \, da \to 0$ khi $t \to \infty$.
3. Đặt $N(t) = \int_0^\infty n(t, a) \, da$. Nếu $c^* > 0$, thì $N(t) > 0$ với $t$ lớn, và $n(t, \cdot) / N(t)$ dần tới phân bố tuổi ổn định $e^{-ra} \ell(a) / W$ trong $L^1$.
:::

::: proof
*Hàm $z$.* Ở những nơi $\ell(b) > 0$, hàm dưới dấu tích phân của $G$ là $h(b) e^{-rb} k(b + t)$. Ở những nơi $\ell(b) = 0$, cũng có $\ell(b + t) = 0$, nên $k(b + t) = 0$ và $n_0(b) = 0$. Do đó
$$ z(t) = e^{-rt} G(t) = \int_0^\infty h(b) \, \tilde k(b + t) \, db , \qquad 0 \le z(t) \le C \int_t^\infty \tilde k = C \, \tilde K(t) . $$
Hàm $\tilde K$ không tăng với $\tilde K(0) = 1$, và theo định lý Tonelli, $\int_0^\infty \tilde K(t) \, dt = \int_0^\infty \tilde k(a) \int_0^a dt \, da = \kappa$.

*Tính liên tục.* Thác triển $\tilde k$ bằng $0$ ra $\mathbb{R}$, để $\tilde k \in L^1(\mathbb{R})$. Với $t, t' \ge 0$, và với $x = b + t'$,
$$ \lvert z(t) - z(t') \rvert \le C \int_0^\infty \lvert \tilde k(b + t) - \tilde k(b + t') \rvert \, db \le C \int_{\mathbb{R}} \lvert \tilde k(x + t - t') - \tilde k(x) \rvert \, dx . $$
Theo @prop:lsp-translation với $p = 1$, vế phải dần tới $0$ khi $t - t' \to 0$. Vậy $z$ liên tục.

*Số sinh.* Theo @lem:popm-dri-bound với $M = C \tilde K$, hàm $z$ khả tích Riemann trực tiếp. Hàm $G = e^{rt} z$ liên tục, nên nó đo được và bị chặn địa phương. @thm:popm-renewal cho $B$ và giới hạn, và theo định lý Tonelli, $\int_0^\infty z = \int_0^\infty h(b) \tilde K(b) \, db$. Vì $\int \tilde K = \kappa$, ta được $c^* \le C$. Nghiệm là @eq:renw-solution với $Z = e^{-rt} B$, một trung bình của các tổng các giá trị của $z \ge 0$, nên $B \ge 0$.

*Các tuổi.* Đặt $Z(t) = e^{-rt} B(t)$ và $\tilde\ell(a) = e^{-ra} \ell(a)$. Với $a < t$, @eq:popm-age-density cho $e^{-rt} n(t, a) = Z(t - a) \, \tilde\ell(a)$. Với $a \ge t$ và $\ell(a - t) > 0$, nó cho $e^{-rt} h(a - t) e^{-r(a - t)} \ell(a) = h(a - t) \, \tilde\ell(a)$. Nếu $\ell(a - t) = 0$, thì $\ell(a) = 0$, và cả hai vế bằng $0$. Vậy tích phân của phần 2 là
$$ \int_0^t \lvert Z(t - a) - c^* \rvert \, \tilde\ell(a) \, da + \int_t^\infty \lvert h(a - t) - c^* \rvert \, \tilde\ell(a) \, da . $$
Với $a > t$: cả $h$ và $c^*$ đều nằm trong $[0, C]$, nên tích phân thứ hai nhiều nhất là $C \int_t^\infty \tilde\ell$, và số này dần tới $0$ vì $W < \infty$. Với $a < t$: $Z$ bị chặn địa phương và có giới hạn, nên $\lvert Z \rvert \le M_Z$ với một số $M_Z$. Cho $t_n \to \infty$. Các hàm $g_n(a) = \mathbf{1}_{\{a < t_n\}} \lvert Z(t_n - a) - c^* \rvert \, \tilde\ell(a)$ dần tới $0$ tại mỗi $a$, và $g_n \le (M_Z + C) \, \tilde\ell$. Theo định lý hội tụ bị trội, $\int g_n \to 0$. Điều này chứng minh phần 2.

*Các tỉ phần.* Đặt $u = e^{-rt} n(t, \cdot) \ge 0$ và $v = c^* \tilde\ell$, với các chuẩn $L^1$ là $\lVert u \rVert = e^{-rt} N(t)$ và $\lVert v \rVert = c^* W > 0$. Theo phần 2, $\lVert u - v \rVert \to 0$, nên $\lVert u \rVert \to \lVert v \rVert$ và $N(t) > 0$ với $t$ lớn. Khi đó
$$ \Big\lVert \frac{u}{\lVert u \rVert} - \frac{v}{\lVert v \rVert} \Big\rVert \le \frac{\lVert u - v \rVert}{\lVert v \rVert} + \lVert u \rVert \, \Big\lvert \frac{1}{\lVert u \rVert} - \frac{1}{\lVert v \rVert} \Big\rvert \le \frac{2 \lVert u - v \rVert}{\lVert v \rVert} \to 0 . $$
:::

Hệ quả không cần cận nào cho $f$ và không cần $k$ liên tục. Hàm sống sót $\ell$ có thể đạt tới $0$ tại một tuổi lớn nhất. Điều kiện $W < \infty$ đúng nếu $r > 0$, vì khi đó $W \le 1/r$. Nó cũng đúng nếu $r = 0$ và $\int_0^\infty \ell < \infty$, hoặc nếu $\ell = 0$ trên một tuổi nào đó. Theo @eq:popm-stable-constant, $c^* > 0$ khi và chỉ khi tập các tuổi $b$ với $h(b) > 0$ và $\tilde K(b) > 0$ có độ đo dương: một số con cái của điểm xuất phát vẫn còn có thể đẻ con cái.

::: example ex:popm-gamma-births (Một hàm sinh sản theo tuổi có dạng gamma)
Cho $\ell(a) = (1 + a) e^{-a}$ và $f(a) = c a / (1 + a)$ với $c > 0$. Khi đó $\ell$ không tăng, vì $\ell'(a) = -a e^{-a}$, và $k(a) = c \, a e^{-a}$. Với $s > -1$, $\psi(s) = c / (1 + s)^2$, và $I = (-1, \infty)$. Vậy $R_0 = c$, $r = \sqrt c - 1$, và $\kappa = 2 c / (1 + r)^3 = 2 / \sqrt c$. Phương trình $c / (1 + s)^2 = 1$ có nghiệm thứ hai $s = -1 - \sqrt c$, nhưng nghiệm này không nằm trong $I$.

Lấy $c = 2.25$ và $\beta = \sqrt c = 1.5$. Khi đó $r = 0.5$, $\kappa = 4/3$, $W = 1/\beta + 1/\beta^2 = 10/9$, và mật độ tuổi ổn định là $0.9 \, (1 + a) e^{-1.5 a}$. Ở đây $\tilde k(a) = \beta^2 a e^{-\beta a}$ và $\tilde K(t) = (1 + \beta t) e^{-\beta t}$. Xuất phát với hình dạng ổn định trên các tuổi dưới $1$: $h = \mathbf{1}_{[0, 1)}$ và $C = 1$. Khi đó $z(t) = \tilde K(t) - \tilde K(t + 1)$, và @eq:popm-stable-constant cho
$$ c^* = \frac{1}{\kappa} \int_0^1 \tilde K = 1 - e^{-\beta} \big( 1 + \tfrac{\beta}{2} \big) = 0.60952 . $$
Chương trình dưới đây giải @eq:popm-lotka-renewal bằng công thức hình thang với bước $0.002$:

| $t$ | $e^{-rt} B(t)$ | $e^{-rt} G(t)$ |
| --- | --- | --- |
| 0 | 0.4422 | 0.4422 |
| 0.5 | 0.5722 | 0.4841 |
| 1 | 0.6012 | 0.3587 |
| 2 | 0.6091 | 0.1381 |
| 3 | 0.6095 | 0.0438 |
| 4 | 0.6095 | 0.0127 |

Sai số $c^* - e^{-rt} B(t)$ là $0.0083$ tại $t = 1$ và $0.0004$ tại $t = 2$, chênh nhau khoảng $20$ lần. Ở đây ta biết nghiệm chính xác,
$$ e^{-rt} B(t) = c^* - \tfrac{\beta}{2} e^{-\beta} e^{-2 \beta t} = 0.60952 - 0.16735 \, e^{-3t} , $$
như ta kiểm tra bằng cách thay nó vào phương trình, và $e^3 \approx 20.1$. Tốc độ $2\beta$ đến từ nghiệm thứ hai: công thức $\beta^2 / (\beta + p)^2$ của biến đổi Laplace của $\tilde k$ bằng $1$ tại $p = 0$, và khi ta dùng chính công thức này cho cả $p < -\beta$, nó lại bằng $1$ tại $p = -2\beta$. Cỡ tổng thỏa mãn $e^{-rt} N(t) \to c^* W = 0.6772$. @fig:popm-births vẽ cả hai cột của bảng thành các đường cong.
:::

```go file=examples/C23/structured/renewal.go region=renewal
// Renewal solves Z(t) = z(t) + int_0^t k(a) Z(t - a) da on the grid t = 0, h, ..., n h by
// the trapezoid rule. The kernel k must have k(0) h / 2 < 1.
func Renewal(z, k func(float64) float64, h float64, n int) []float64 {
    zs := make([]float64, n+1)
    ks := make([]float64, n+1)
    for i := range n + 1 {
        ks[i] = k(float64(i) * h)
    }
    for i := range n + 1 {
        s := z(float64(i) * h)
        for j := 1; j < i; j++ {
            s += h * ks[j] * zs[i-j]
        }
        if i > 0 {
            s += h / 2 * ks[i] * zs[0]
        }
        zs[i] = s / (1 - h/2*ks[0])
    }
    return zs
}
```

Chương trình cần $k(0) h / 2 < 1$, vì ở mỗi bước nó giải ra giá trị mới. Phép thử `TestRenewal` so sánh giá trị cuối cùng của nó với $c^*$.

::: figure fig:popm-births {fig=c23-popm-births width=0.7}
Số sinh của @ex:popm-gamma-births với $k(a) = 2.25 \, a e^{-a}$, cả hai đều được chia cho $e^{rt}$ với $r = 0.5$. Số sinh của mô hình, $e^{-rt} B(t)$, tăng lên tới giới hạn $c^* = 0.6095$, là đường đứt nét. Số sinh từ các con cái của điểm xuất phát, $e^{-rt} G(t)$, giảm về $0$.
:::

::: pitfall pit:popm-immortal (Những con cái không bao giờ chết)
Cho $\ell \equiv 1$ và $f = 0.5$ trên $[0, 1]$, với $f = 0$ ở những nơi khác. Khi đó $R_0 = 0.5$, và $\psi(r) = (1 - e^{-r}) / (2r)$ với $r \ne 0$. Nghiệm là $r = -1.2564$, vì $x = 1.2564$ là nghiệm của $e^x = 1 + 2x$. Phần 4 của @lem:popm-lotka-root cho $\kappa < \infty$, và @thm:popm-renewal cho $e^{-rt} B(t) \to c^*$: số sinh giảm như $e^{-1.2564 \, t}$. Nhưng quần thể thì không giảm. Các con cái không bao giờ chết, nên $N(t) \ge N(0)$ với mọi $t$. Với mỗi tuổi $A$ và $t > A$, số con cái trẻ hơn $A$ là $\int_{t - A}^t B$, và số này dần tới $0$. Vậy toàn bộ khối lượng dời sang các tuổi già, và không có phân bố tuổi ổn định. @cor:popm-stable-age không áp dụng được, vì $W = \int_0^\infty e^{1.2564 \, a} \, da = \infty$. Tốc độ của số sinh chỉ là tốc độ của quần thể khi $W < \infty$.
:::

::: check chk:popm-renewal
1. Với $k(a) = c \, a e^{-a}$, tại sao $s = -1 - \sqrt c$ không phải là một tốc độ của quần thể?
2. Cho $\ell(a) = e^{-a}$, và cho $f = 3$ trên $[1, 2]$ và bằng $0$ ở những nơi khác. Có phải $r > 0$ không?
3. Chứng minh của @cor:popm-stable-age dùng $h \le C$ ở đâu, và dùng $W < \infty$ ở đâu?
4. Chứng minh của @thm:popm-renewal dùng tính chất phân phối của $X$ có mật độ ở đâu?
:::
