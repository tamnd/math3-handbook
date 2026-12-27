---
title: "Các trị riêng nằm ở đâu"
source: content/N24-integral-equations/10-toeplitz-szego/06-tplz-eigenvalues.md
source_hash: "c7423682"
translator: agent
reviewed_by: ""
---

Cho $a \in L^\infty(\mathbb{T})$ là một hàm thực. Khi đó $a_{-k} = \overline{a_k}$, nên ma trận $T_n(a)$ tự liên hợp và có $n$ trị riêng thực, lặp lại theo bội. Ta viết chúng theo thứ tự tăng dần,
$$ \lambda_1^{(n)} \le \lambda_2^{(n)} \le \dots \le \lambda_n^{(n)} . $$
Toán tử vô hạn $T(a)$ có phổ là cả một đoạn (@cor:tplz-real-symbol). Với các ma trận, ta nói được nhiều hơn. Khi $n$ lớn, các trị riêng của chúng phân bố như các giá trị của $a$ trên đường tròn (@fig:tplz-histogram).

::: figure fig:tplz-histogram {fig=n24-tplz-histogram width=0.85}
60 trị riêng của $T_{60}(a)$ với $a(e^{i\theta}) = 2\cos\theta + \cos 2\theta$, vẽ theo $\frac{j - 1/2}{60}$. Đường cong là đồ thị của $a$ xếp theo thứ tự tăng dần: giá trị của nó tại $t$ là số $c$ sao cho $a \le c$ trên một tập có độ đo $t$.
:::

## Các góc của một tích

Theo @pit:tplz-sections, các góc không tuân theo quy tắc $T_n(ab) = T_n(a) T_n(b)$. Bổ đề sau chỉ ra rằng sai số nhỏ so với cỡ của ma trận. Ta đo một ma trận bằng chuẩn Hilbert-Schmidt của nó, tức là căn bậc hai của tổng các bình phương môđun của các phần tử. Ma trận đơn vị cỡ $n$ có chuẩn $\sqrt n$.

::: lemma lem:tplz-corner-error (Sai số đối với các góc) {lean="none: thư viện không có ma trận Toeplitz của một ký hiệu"}
Cho $a, b \in L^\infty(\mathbb{T})$. Khi đó
$$ \lVert T_n(ab) - T_n(a) T_n(b) \rVert_{\mathrm{HS}}^2 \le \lVert a \rVert_\infty^2 \sum_{l \in \mathbb{Z}} \min(|l|, n) \, |b_l|^2 , $$ {#eq:tplz-corner-error}
và vế phải chia cho $n$ tiến tới 0 khi $n \to \infty$.
:::

::: proof
Gọi $\Pi_n$ là phép chiếu trực giao của $L^2(\mathbb{T})$ lên bao tuyến tính của $1, z, \dots, z^{n-1}$. Khi đó $T_n(a)$ là ma trận của $f \mapsto \Pi_n (af)$ trên bao tuyến tính này. Như trong chứng minh của @prop:tplz-product, ta tách $bf = \Pi_n(bf) + (I - \Pi_n)(bf)$ và được
$$ T_n(ab) f - T_n(a) T_n(b) f = \Pi_n \, a \, (I - \Pi_n) (bf) . $$
Phép nhân với $a$ có chuẩn $\lVert a \rVert_\infty$, và $\lVert \Pi_n \rVert = 1$. Vậy bình phương của chuẩn Hilbert-Schmidt không vượt quá $\lVert a \rVert_\infty^2$ nhân với
$$ \sum_{k=0}^{n-1} \lVert (I - \Pi_n)(b z^k) \rVert_2^2 = \sum_{k=0}^{n-1} \ \sum_{j < 0 \text{ hoặc } j \ge n} |b_{j-k}|^2 . $$
Với $l = j - k$, ta đếm các số $k \in \{0, \dots, n-1\}$ sao cho $k + l$ nằm ngoài $\{0, \dots, n-1\}$. Có $\min(|l|, n)$ số như vậy. Từ đó ta được @eq:tplz-corner-error.

Sau khi chia cho $n$, tổng có các số hạng $\min(\frac{|l|}{n}, 1) |b_l|^2$. Mỗi số hạng tiến tới 0 và không vượt quá $|b_l|^2$, và $\sum_l |b_l|^2 < \infty$. Vậy tổng tiến tới 0 theo định lý hội tụ bị trội.
:::

::: lemma lem:tplz-traces (Vết của các lũy thừa) {lean="none: thư viện không có ma trận Toeplitz của một ký hiệu"}
Cho $a \in L^\infty(\mathbb{T})$, không nhất thiết là hàm thực, và cho $k \ge 1$. Khi đó
$$ \frac1n \operatorname{tr} T_n(a)^k \longrightarrow \int a^k \, dm \qquad (n \to \infty) . $$
:::

::: proof
Ma trận $T_n(a^k)$ có các phần tử trên đường chéo là $(a^k)_0 = \int a^k \, dm$, nên $\frac1n \operatorname{tr} T_n(a^k) = \int a^k \, dm$ với mỗi $n$. Ta so sánh $T_n(a)^k$ với $T_n(a^k)$ theo từng bước. Đặt $E_i = T_n(a^{i+1}) - T_n(a^i) T_n(a)$ với $1 \le i < k$. Tổng
$$ \sum_{i=1}^{k-1} E_i \, T_n(a)^{k-1-i} = \sum_{i=1}^{k-1} \Big( T_n(a^{i+1}) \, T_n(a)^{k-(i+1)} - T_n(a^i) \, T_n(a)^{k-i} \Big) $$
bằng $T_n(a^k) - T_n(a)^k$, vì các số hạng khác triệt tiêu nhau. Theo @lem:tplz-corner-error, $\lVert E_i \rVert_{\mathrm{HS}} / \sqrt n \to 0$. Chuẩn của $T_n(a)$ không vượt quá $\lVert a \rVert_\infty$. Vậy $X_n = T_n(a^k) - T_n(a)^k$ thỏa mãn $\lVert X_n \rVert_{\mathrm{HS}} / \sqrt n \to 0$. Theo bất đẳng thức Cauchy-Schwarz, vết của một ma trận $X$ cỡ $n$ thỏa mãn $|\operatorname{tr} X| \le \sqrt n \, \lVert X \rVert_{\mathrm{HS}}$. Vậy $\frac1n \operatorname{tr} X_n \to 0$.
:::

## Định lý

::: theorem thm:tplz-distribution (Phân bố của các trị riêng) {lean="none: thư viện không có ma trận Toeplitz của một ký hiệu"}
Cho $a \in L^\infty(\mathbb{T})$ là một hàm thực, và gọi $\alpha$ và $\beta$ là số nhỏ nhất và số lớn nhất trong miền giá trị cốt yếu của $a$. Khi đó mọi trị riêng $\lambda_j^{(n)}$ của $T_n(a)$ đều thuộc $[\alpha, \beta]$, và với mỗi hàm liên tục $F$ trên $[\alpha, \beta]$,
$$ \lim_{n \to \infty} \frac1n \sum_{j=1}^{n} F \big( \lambda_j^{(n)} \big) = \int F(a) \, dm . $$ {#eq:tplz-distribution}
:::

::: proof
Cho $p$ là một đa thức bậc nhỏ hơn $n$ với $\int |p|^2 \, dm = 1$, có các hệ số lập thành một vectơ riêng ứng với trị riêng $\lambda$. Theo @eq:tplz-quadratic-form, $\lambda = \int |p|^2 a \, dm$. Đây là một trung bình của các giá trị của $a$ với trọng số $|p|^2$, nên $\alpha \le \lambda \le \beta$.

Với $F(x) = x^k$ và $k \ge 1$, tổng $\sum_j F(\lambda_j^{(n)})$ là $\operatorname{tr} T_n(a)^k$ (@thm:trace-det-eigenvalues), và @eq:tplz-distribution chính là @lem:tplz-traces. Với $F = 1$, cả hai vế đều bằng 1. Vậy khẳng định đúng với mỗi đa thức $F$.

Cho $F$ liên tục và $\varepsilon > 0$. Theo định lý Weierstrass (@thm:sw-weierstrass), có một đa thức $Q$ với $|F - Q| \le \varepsilon$ trên $[\alpha, \beta]$. Nếu ta thay $F$ bằng $Q$, thì trung bình trên các trị riêng và tích phân đều thay đổi không quá $\varepsilon$. Vậy với $n$ lớn, hai vế của @eq:tplz-distribution khác nhau không quá $3\varepsilon$.
:::

Định lý này cho phép đếm các trị riêng.

::: corollary cor:tplz-count (Đếm các trị riêng) {lean="none: thư viện không có ma trận Toeplitz của một ký hiệu"}
Cho $a$ như trong định lý, và cho $c$ là một số thực với $m\{a = c\} = 0$. Khi đó số các trị riêng của $T_n(a)$ thuộc $(-\infty, c]$, chia cho $n$, tiến tới $m\{a \le c\}$.
:::

::: proof
Với $\delta > 0$, gọi $F$ là hàm liên tục bằng 1 trên $(-\infty, c]$, bằng 0 trên $[c + \delta, \infty)$ và tuyến tính ở giữa. Thương đang xét không vượt quá $\frac1n \sum_j F(\lambda_j^{(n)})$. Đại lượng này tiến tới $\int F(a) \, dm \le m\{a < c + \delta\}$. Với hàm bằng 1 trên $(-\infty, c - \delta]$ và bằng 0 trên $[c, \infty)$, ta được cận dưới $m\{a \le c - \delta\}$. Khi $\delta \to 0$, hai cận tiến tới $m\{a \le c\}$ và $m\{a < c\}$, và hai số này bằng nhau.
:::

Nếu $a \ge \delta > 0$ và $a$ bị chặn, ta có thể lấy $F = \log$. Tích của các trị riêng là $D_n(a)$, nên $\frac1n \log D_n(a) \to \int \log a \, dm$. Đây là giới hạn của $D_n(a)^{1/n}$ trong định lý giới hạn thứ nhất, được chứng minh theo cách thứ hai. Chứng minh mới không cho giới hạn của các thương, và nó cần một cận dưới cho $a$.

::: example ex:tplz-second-difference (Sai phân cấp hai)
Cho $a = 2 - z - \frac1z$, tức là $a(e^{i\theta}) = 2 - 2\cos\theta$. Với $1 \le j \le n$, đặt $\varphi = \frac{j\pi}{n+1}$, và gọi $x$ là vectơ có các phần tử $x_k = \sin(k\varphi)$ với $k = 1, \dots, n$. Ta đặt $x_0 = 0$ và $x_{n+1} = \sin(j\pi) = 0$. Khi đó với $1 \le k \le n$,
$$ - x_{k-1} + 2x_k - x_{k+1} = 2x_k - 2 \sin(k\varphi) \cos\varphi = (2 - 2\cos\varphi) \, x_k . $$
Vậy $x$ là một vectơ riêng của $T_n(a)$, và $n$ trị riêng là
$$ \lambda_j^{(n)} = 2 - 2\cos\frac{j\pi}{n+1} = 4 \sin^2 \frac{j\pi}{2(n+1)} , \qquad j = 1, \dots, n . $$ {#eq:tplz-second-difference}
Chúng là các giá trị của $a$ tại các điểm cách đều trên nửa trên của đường tròn. Với ký hiệu này, @eq:tplz-distribution nói rằng một tổng Riemann tiến tới $\frac1\pi \int_0^\pi F(2 - 2\cos\theta) \, d\theta$. Do tính đối xứng, đây là trung bình của $F(a)$ trên cả đường tròn.

Trị riêng lớn nhất là $4 - 4\sin^2 \frac{\pi}{2(n+1)}$. Khoảng cách từ nó đến giá trị lớn nhất 4 của ký hiệu xấp xỉ $\frac{\pi^2}{n^2}$. Với các ký hiệu khác có cực đại trơn, khoảng cách này có cùng cấp (@exr:tplz-largest-eigenvalue).
:::

::: pitfall pit:tplz-complex (Ký hiệu phức)
Định lý này sai với các ký hiệu phức. Mọi trị riêng của $T_n(z)$ đều bằng 0, vì ma trận này là tam giác và có các số 0 trên đường chéo. Với $F(w) = |w|^2$, vế trái của @eq:tplz-distribution bằng 0, nhưng trung bình của $|z|^2$ là 1. @lem:tplz-traces vẫn đúng: vết của các lũy thừa bằng 0, và trung bình của $z^k$ với $k \ge 1$ cũng vậy. Chứng minh dừng lại ở định lý Weierstrass, vì các đa thức theo $w$ không xấp xỉ được một hàm như $|w|^2$ trên một đĩa.
:::

::: check chk:tplz-eigenvalues
1. Cho $a = 1$ trên một cung có độ đo $\frac14$ và $a = 0$ ở những chỗ khác. Khoảng bao nhiêu trị riêng của $T_{1000}(a)$ lớn hơn $\frac12$?
2. Với $a(e^{i\theta}) = 2\cos\theta$, trung bình của bình phương các trị riêng của $T_n(a)$ tiến tới số nào? Hãy so sánh với giá trị chính xác của $\operatorname{tr} T_n(a)^2$.
3. Trong chứng minh của định lý phân bố, ta dùng giả thiết $a$ là hàm thực ở chỗ nào?
:::
