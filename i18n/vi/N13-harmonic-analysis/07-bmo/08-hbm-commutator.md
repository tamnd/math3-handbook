---
title: "Giao hoán tử"
source: content/N13-harmonic-analysis/07-bmo/08-hbm-commutator.md
source_hash: "417eca93"
translator: agent
reviewed_by: ""
---

Thứ tự quan trọng đến mức nào, khi ta nhân với $b$ và áp dụng $T$? Với $T = H$ hiệu có nhân $\frac1\pi \cdot \frac{b(x) - b(y)}{x - y}$. Điều kiện chính xác để hiệu này bị chặn là $b \in \mathrm{BMO}$.

Cho $T$ là một toán tử Calderón-Zygmund và $b \in \mathrm{BMO}(\mathbb{R}^n)$. Gọi $L^\infty_c$ là không gian các hàm bị chặn $f$ bằng $0$ ở ngoài một tập bị chặn. **Giao hoán tử với hàm** $b$ là
$$ [b, T] f = b \, Tf - T(b f) \qquad (f \in L^\infty_c) . $$ {#eq:hbm-commutator}
Theo @cor:hbm-lp-norms $b f \in L^m$ và $b \in L^m$ của mỗi hình lập phương với mọi $m < \infty$. Vậy $T(bf)$ và $Tf$ thuộc $L^2$, và $[b, T] f$ khả tích địa phương. Với một hằng số $c$ ta có $[b + c, T] = [b, T]$.

::: example ex:hbm-commutator-x (Phép nhân với $x$)
Cho $n = 1$, $b(x) = x$ và $T = H$. Các tích phân @eq:hht-pointwise của $x Hf(x)$ và của $H(y f)(x)$ có hiệu
$$ [b, H] f(x) = \lim_{\varepsilon \to 0} \frac1\pi \int_{|x - y| > \varepsilon} \frac{x - y}{x - y} \, f(y) \, dy = \frac1\pi \int f \, dy . $$ {#eq:hbm-commutator-x}
Nhân là hằng số $\frac1\pi$, và kết quả là một hàm hằng. Vậy giao hoán tử với $x$ không bị chặn trên $L^p$ nào với $p < \infty$. Hàm $x$ không thuộc BMO.
:::

::: lemma lem:hbm-commutator-sharp (Cận từng điểm) {lean="none: new; Mathlib has no singular integrals and no sharp function"}
Cho $T$ là một toán tử Calderón-Zygmund với các hằng số $A$ và $\delta$, cho $b \in \mathrm{BMO}(\mathbb{R}^n)$ và $1 < s < \infty$. Đặt $M_s g = (M |g|^s)^{1/s}$. Có $C$ chỉ phụ thuộc vào $n$, $\delta$ và $s$ sao cho với mọi $f \in L^\infty_c$ và mọi $x$
$$ ([b, T] f)^\#(x) \le C \, \lVert b \rVert_{\mathrm{BMO}} \, \big( M_s(Tf)(x) + A \, M_s f(x) \big) . $$ {#eq:hbm-commutator-sharp}
:::

::: proof
Cho $Q$ là một hình lập phương có $x \in Q$ và có tâm $z$. Cho $Q^* = 2 \sqrt n \, Q$ như trong Mục 7.4, và đặt $\beta = b_{Q^*}$. Vì $[b, T] = [b - \beta, T]$, ta có $[b, T] f = g_1 - g_2 - g_3$ với $g_1 = (b - \beta) \, Tf$, $g_2 = T((b - \beta) f 1_{Q^*})$ và $g_3 = T((b - \beta) f 1_{\mathbb{R}^n \setminus Q^*})$. Ta chặn các trung bình của $|g_1|$, $|g_2|$ và $|g_3 - c|$ trên $Q$, với một hằng số $c$. Khi đó @eq:hbm-any-constant cho khẳng định. Các trung bình của $|b - \beta|^m$ trên $Q$ và $Q^*$ không quá $C_m \lVert b \rVert_{\mathrm{BMO}}^m$ theo @cor:hbm-lp-norms. Các hình lập phương $Q$ và $2^k Q^*$ nằm trong những hình cầu quanh $x$ có cỡ so sánh được với chúng. Vậy trung bình của $|g|^s$ trên mỗi hình đó không quá $C \, M_s g(x)^s$.

*Số hạng $g_1$.* Theo bất đẳng thức Hölder với $s'$ và $s$ trung bình của $|g_1|$ trên $Q$ không quá $C \lVert b \rVert_{\mathrm{BMO}} \, M_s(Tf)(x)$.

*Số hạng $g_2$.* Cho $q = \frac{1 + s}{2}$, nên $1 < q < s$, và cho $\frac1q = \frac1m + \frac1s$. Toán tử $T$ bị chặn trên $L^q$ với một hằng số $CA$ theo @eq:hcz-weak-lp. Vậy trung bình của $|g_2|$ trên $Q$ không quá
$$ |Q|^{-1/q} \lVert g_2 \rVert_q \le C A \, |Q|^{-1/q} \Big( \int_{Q^*} |b - \beta|^q |f|^q \, dy \Big)^{1/q} \le C' A \, \lVert b \rVert_{\mathrm{BMO}} \, M_s f(x) , $$
theo bất đẳng thức Hölder với các số mũ $\frac mq$ và $\frac sq$.

*Số hạng $g_3$.* Đặt $c = \int_{\mathbb{R}^n \setminus Q^*} K(z, y) (b(y) - \beta) f(y) \, dy$. Tích phân này hội tụ vì $f \in L^\infty_c$. Theo @prop:hcz-kernel-formula và điều kiện 3 của @def:hcz-kernel hầu hết mọi $w \in Q$ thỏa mãn
$$ |g_3(w) - c| \le A \Big( \frac{\sqrt n \, \ell(Q)}{2} \Big)^\delta \int_{\mathbb{R}^n \setminus Q^*} \frac{|b(y) - \beta| \, |f(y)|}{|y - z|^{n+\delta}} \, dy . $$
Trên $2^{k+1} Q^* \setminus 2^k Q^*$ ta có $|y - z| \ge 2^k \sqrt n \, \ell(Q)$. Vậy vế phải không quá
$$ C A \sum_{k=0}^\infty 2^{-k \delta} \, \frac{1}{|2^{k+1} Q^*|} \int_{2^{k+1} Q^*} |b - \beta| \, |f| \, dy . $$
Theo @eq:hbm-drift $b_{2^{k+1} Q^*}$ và $\beta$ khác nhau không quá $2^n (k + 1) \lVert b \rVert_{\mathrm{BMO}}$. Cùng với bất đẳng thức Hölder, trung bình thứ $k$ không quá $C (k + 2) \, \lVert b \rVert_{\mathrm{BMO}} \, M_s f(x)$. Tổng theo $k$ hội tụ.
:::

::: theorem thm:hbm-commutator (Giao hoán tử với các hàm của BMO) {lean="none: new; Mathlib has no singular integrals and no BMO"}
Cho $T$ là một toán tử Calderón-Zygmund với các hằng số $A$ và $\delta$, cho $b \in \mathrm{BMO}(\mathbb{R}^n)$ và $1 < p < \infty$. Có $C$ chỉ phụ thuộc vào $n$, $\delta$ và $p$ sao cho
$$ \lVert [b, T] f \rVert_p \le C A \, \lVert b \rVert_{\mathrm{BMO}} \lVert f \rVert_p \qquad (f \in L^\infty_c) . $$ {#eq:hbm-commutator-bound}
Vậy $[b, T]$ có đúng một thác triển bị chặn lên $L^p(\mathbb{R}^n)$, với cùng cận đó.
:::

Để dùng @thm:hbm-fefferman-stein trước hết ta phải biết rằng $[b, T] f$ thuộc một $L^{p_0}$ nào đó với $p_0 \le p$. Vậy ta bắt đầu với $b$ bị chặn.

::: proof
*Trường hợp $b$ bị chặn.* Cho $f \in L^\infty_c$ và $s = \frac{1 + p}{2}$, nên $1 < s < p$. Vì $f$ và $bf$ thuộc $L^p$, @eq:hcz-weak-lp cho thấy rằng $[b, T] f \in L^p$. Vậy @thm:hbm-fefferman-stein với $p_0 = p$ và @lem:hbm-commutator-sharp cho
$$ \lVert [b, T] f \rVert_p \le C \lVert ([b, T] f)^\# \rVert_p \le C' \lVert b \rVert_{\mathrm{BMO}} \big( \lVert M_s(Tf) \rVert_p + A \lVert M_s f \rVert_p \big) . $$
Vì $\frac ps > 1$, định lý cực đại cho $\lVert M_s g \rVert_p = \lVert M |g|^s \rVert_{p/s}^{1/s} \le C'' \lVert g \rVert_p$. Cùng với $\lVert Tf \rVert_p \le CA \lVert f \rVert_p$ ta được @eq:hbm-commutator-bound. Hằng số chỉ phụ thuộc vào $b$ qua $\lVert b \rVert_{\mathrm{BMO}}$.

*Trường hợp $b$ thực.* Đặt $b_N = \max(-N, \min(b, N))$. Theo @eq:hbm-lipschitz $\lVert b_N \rVert_{\mathrm{BMO}} \le 2 \lVert b \rVert_{\mathrm{BMO}}$. Vì $bf \in L^2$, hội tụ bị trội cho $b_N f \to b f$ trong $L^2$. Vậy $T(b_N f) \to T(b f)$ trong $L^2$, và hầu khắp nơi với một dãy con. Ta cũng có $b_N \, Tf \to b \, Tf$ tại mỗi điểm. Vậy $[b_N, T] f \to [b, T] f$ hầu khắp nơi với dãy con đó, và bổ đề Fatou cho @eq:hbm-commutator-bound với hằng số gấp đôi.

*Trường hợp $b$ phức.* Các nửa chuẩn của $\operatorname{Re} b$ và $\operatorname{Im} b$ không quá $\lVert b \rVert_{\mathrm{BMO}}$. Cộng hai cận. Không gian $L^\infty_c$ trù mật trong $L^p$, nên @thm:cmpl-extension cho thác triển.
:::

Điều kiện $b \in \mathrm{BMO}$ cũng là cần. Với $H$ điều này suy ra từ @eq:hbm-commutator-x.

::: proposition prop:hbm-commutator-converse (Chiều đảo cho biến đổi Hilbert) {lean="none: new; Mathlib has no Hilbert transform"}
Cho $b \in L^1_{\mathrm{loc}}(\mathbb{R})$ và $B_0 \ge 0$ sao cho $\lVert b \, Hf - H(bf) \rVert_2 \le B_0 \lVert f \rVert_2$ với mọi $f \in L^\infty_c$. Khi đó $b \in \mathrm{BMO}(\mathbb{R})$ và $\lVert b \rVert_{\mathrm{BMO}} \le \frac{\pi}{\sqrt 3} B_0$.
:::

Ở đây $bf \in L^1$, và $H(bf)$ là hàm xác định hầu khắp nơi của Chương 3. Chứng minh là @exr:hbm-commutator-converse. Trong $\mathbb{R}^n$ điều tương tự đúng nếu các giao hoán tử của $b$ với mọi phép biến đổi Riesz đều bị chặn trên $L^2$ [@coifmanrochbergweiss1976].

## VMO và các giao hoán tử compact

Với $b \in C_c^\infty$ giao hoán tử là compact, và điều này cũng đúng với bao đóng của các hàm này.

::: definition def:hbm-vmo (Dao độ trung bình triệt tiêu) {lean="none: Mathlib has no functions of bounded mean oscillation"}
Không gian **VMO**, hay $\mathrm{VMO}(\mathbb{R}^n)$, là bao đóng của $C_c^\infty(\mathbb{R}^n)$ trong $\mathrm{BMO}(\mathbb{R}^n)$. Các phần tử của nó có **dao độ trung bình triệt tiêu**.
:::

Cho $g$ liên tục với giá compact, và cho $\varphi_\varepsilon$ là một hàm làm trơn. Khi đó $g * \varphi_\varepsilon \in C_c^\infty$, và nó dần tới $g$ một cách đều, vì $g$ liên tục đều. Vậy $g \in \mathrm{VMO}$. Với $b \in \mathrm{VMO}$ dao độ trung bình trên $Q$ dần tới $0$ trong ba trường hợp: khi $\ell(Q) \to 0$, khi $\ell(Q) \to \infty$, và với các hình lập phương có cỡ cố định chạy ra vô cực. Mỗi giới hạn này là đều đối với các dữ kiện khác của $Q$. Với $b \in C_c^\infty$ dao độ trung bình không quá $\sqrt n \, \ell(Q) \sup |\nabla b|$ và không quá $2 \lVert b \rVert_1 / |Q|$, và nó bằng $0$ với các hình lập phương ở ngoài giá. Một phép xấp xỉ trong BMO cho khẳng định với mọi $b \in \mathrm{VMO}$. Ngược lại, một hàm của BMO có ba giới hạn này thuộc VMO [@uchiyama1978].

::: pitfall
Trong bài báo của Sarason, và trong những cuốn sách khác, tên VMO dùng cho không gian lớn hơn, trong đó chỉ đòi hỏi giới hạn thứ nhất [@sarason1975]. Trên $\mathbb{R}^n$ hai không gian này khác nhau. Hàm $\sin x$ bị chặn và liên tục đều, nên dao độ trung bình của nó trên các khoảng nhỏ là nhỏ. Nhưng cho $g \in C_c^\infty(\mathbb{R})$, và lấy một khoảng có độ dài $2\pi$ mà trên đó $g = 0$. Ở đó dao độ trung bình của $\sin x - g$ là $\frac{1}{2\pi} \int_0^{2\pi} |\sin x| \, dx = \frac2\pi$. Vậy khoảng cách từ $\sin x$ tới $C_c^\infty$ trong BMO ít nhất là $\frac2\pi$.
:::

::: example ex:hbm-vmo (Mỗi khoảng trống một hàm)
*Bị chặn và không thuộc VMO.* Cho $f(x) = \sin(\log |x|)$. Với $r = e^{-2\pi k}$ ta có $f(rx) = f(x)$. Vậy dao độ trung bình trên $(0, r)$ là cùng một số với mọi $k$, và số này khác $0$. Vì $r \to 0$, $f$ không thuộc VMO.

*Thuộc VMO và không bị chặn.* Cho $L(x) = \log \frac{1}{|x|}$, và cho $f = \log L$ với $|x| < \frac1e$ và $f = 0$ ở nơi khác. Với $N > 0$ đặt $f_N = \min(f, N)$. Hàm này liên tục với giá compact, nên $f_N \in \mathrm{VMO}$. Với $\Lambda = e^N$ ta có $f - f_N = \kappa(L)$, ở đó $\kappa(s) = \max(\log \frac s\Lambda, 0)$ với $s > 0$ và $\kappa(s) = 0$ với $s \le 0$. Hàm $\kappa$ có hệ số góc $\frac1s \le \frac1\Lambda$ với $s > \Lambda$ và bằng $0$ với $s < \Lambda$. Vậy @eq:hbm-lipschitz cho $\lVert f - f_N \rVert_{\mathrm{BMO}} \le \frac2\Lambda \lVert \log |x| \rVert_{\mathrm{BMO}} \to 0$, và $f \in \mathrm{VMO}$.
:::

@fig:hbm-spaces cho thấy hai hàm này và hai hàm nữa.

::: figure fig:hbm-spaces {fig=n13-hbm-spaces width=0.95}
Các không gian gồm các hàm thu hẹp lên hình lập phương $(-1, 1)^n$, với một hàm trong mỗi khoảng trống. Các không gian $L^\infty$ và VMO nằm trong BMO, nhưng trong hai không gian đó không có không gian nào chứa không gian kia. BMO nằm trong $L^p$ của hình lập phương với mỗi $p < \infty$. Hàm $\log \log \frac{1}{|x|}$ được thay bởi $0$ với $|x| \ge \frac1e$, như trong @ex:hbm-vmo.
:::

::: corollary cor:hbm-compact (Các giao hoán tử compact) {lean="none: new; Mathlib has no singular integrals and no VMO"}
Cho $T$ là một toán tử Calderón-Zygmund, cho $b \in \mathrm{VMO}(\mathbb{R}^n)$ và $1 < p < \infty$. Khi đó $[b, T]$ là một toán tử compact trên $L^p(\mathbb{R}^n)$.
:::

::: proof
*Đưa về trường hợp trơn.* Cho $b_i \in C_c^\infty$ với $b_i \to b$ trong BMO. Theo @thm:hbm-commutator $[b_i, T] \to [b, T]$ theo chuẩn toán tử trên $L^p$. Theo @prop:fred-ideal một giới hạn của các toán tử compact là compact. Vậy cho $b \in C_c^\infty$, và đặt $G = \sup |\nabla b|$.

*Nhân.* Ta chứng minh rằng với $f \in L^\infty_c$ và hầu hết mọi $x$
$$ [b, T] f(x) = \int k(x, y) f(y) \, dy , \qquad k(x, y) = (b(x) - b(y)) \, K(x, y) . $$ {#eq:hbm-commutator-kernel}
Tích phân hội tụ tuyệt đối, vì $|k(x, y)| \le G A \, |x - y|^{1 - n}$. Gọi $Df$ là hiệu của hai vế. Chia $\mathbb{R}^n$ thành các hình lập phương $P$ cạnh $h$. Ta áp dụng @prop:hcz-kernel-formula cho $f 1_{\mathbb{R}^n \setminus 3P}$ và cho $b f 1_{\mathbb{R}^n \setminus 3P}$. Điều này cho $D(f 1_{\mathbb{R}^n \setminus 3P}) = 0$ hầu khắp nơi trên $P$. Vậy $Df = D(f 1_{3P})$ ở đó. Không vế nào của @eq:hbm-commutator-kernel thay đổi nếu ta trừ khỏi $b$ giá trị của nó tại tâm của $P$. Sau đó $|b| \le C G h$ trên $3P$. Vậy cận của $T$ trên $L^2$, và @prop:hip-schur cho $k$ trên $P \times 3P$, cho $\lVert Df \rVert_{L^2(P)} \le C G A h \, \lVert f 1_{3P} \rVert_2$. Cộng các bình phương trên mọi $P$. Mỗi điểm nằm trong nhiều nhất $3^n$ hình $3P$, sai khác các tập có độ đo không, nên $\lVert Df \rVert_2 \le C' G A h \, \lVert f \rVert_2$. Điều này đúng với mọi $h > 0$, nên $Df = 0$.

*Ba phần của nhân.* Cho $0 < \varepsilon < 1 < R$, và viết $k = k_1 + k_2 + k_3$ ứng với các phần có $|x - y| \le \varepsilon$, có $|x - y| > R$, và có $\varepsilon < |x - y| \le R$. Tích phân của $|k_1|$ theo $x$ hoặc theo $y$ không quá $C G A \varepsilon$. Theo @prop:hip-schur toán tử với nhân $k_1$ có chuẩn trên $L^p$ không quá số này.

Với $k_2$ ta dùng $|k_2| \le A |x - y|^{-n} (|b(x)| + |b(y)|)$. Chuẩn của $|w|^{-n}$ trong $L^m(|w| > R)$ là $C_m R^{-n/m'}$. Vậy theo các bất đẳng thức Hölder và Minkowski chuẩn của toán tử với nhân $k_2$ không quá $C A \, (R^{-n/p} \lVert b \rVert_p + R^{-n/p'} \lVert b \rVert_{p'})$.

Hàm $k_3$ bị chặn và bằng $0$ ở ngoài $E \times E$ với một hình lập phương $E$ nào đó. Đặt $m = \max(p, p')$. Nếu một nhân $a$ bằng $0$ ở ngoài $E \times E$, thì bất đẳng thức Hölder chặn chuẩn của toán tử của nó trên $L^p$ bởi $C_E \lVert a \rVert_{L^m(E \times E)}$. Theo @thm:lsp-dense có các hàm bậc thang $a_i \to k_3$ trong $L^m(E \times E)$. Một hàm bậc thang là một tổng hữu hạn các tích $u(x) v(y)$, nên toán tử của nó có [[finite-rank-operator|hạng hữu hạn]] và là compact. Do đó toán tử với nhân $k_3$ là compact.

Vậy @eq:hbm-commutator-kernel xác định một toán tử bị chặn trên $L^p$, và nó là thác triển của $[b, T]$. Khi $\varepsilon \to 0$ và $R \to \infty$ các toán tử của $k_3$ hội tụ theo chuẩn tới nó. Vậy nó là compact.
:::

Với không gian lớn hơn hệ quả này sai. Cho $b(x) = \sin x$ trên đường thẳng. Vì $b$ có chu kỳ $2\pi$ và $H$ giao hoán với các phép tịnh tiến, $[b, H]$ giao hoán với phép tịnh tiến theo $2 \pi$. Nó khác $0$ theo @prop:hbm-commutator-converse, vì $\lVert b \rVert_{\mathrm{BMO}} > 0$. Cho $f \in L^\infty_c$ với $g = [b, H] f \ne 0$, và đặt $f_k(x) = f(x - 2 \pi k)$. Dãy $(f_k)$ bị chặn trong $L^p$, và $[b, H] f_k = g(\cdot - 2\pi k)$. Khi $|k - l| \to \infty$ chuẩn của $g(\cdot - 2 \pi k) - g(\cdot - 2 \pi l)$ trong $L^p$ dần tới $2^{1/p} \lVert g \rVert_p$. Vậy không dãy con nào hội tụ, và $[b, H]$ không compact.

Với định nghĩa của VMO mà ta dùng, chiều đảo của @cor:hbm-compact đúng: nếu $[b, H]$ compact trên $L^2(\mathbb{R})$, thì $b \in \mathrm{VMO}(\mathbb{R})$ [@uchiyama1978]. @exr:hbm-compact-converse chứng minh ba giới hạn.

::: check chk:hbm-commutator
1. Tìm $[b, T]$ với $T = I$. Điều này có phù hợp với @lem:hbm-commutator-sharp không?
2. Vì sao chứng minh của @thm:hbm-commutator bắt đầu với $b$ bị chặn?
3. Chứng minh rằng $\log |x|$ không thuộc $\mathrm{VMO}(\mathbb{R})$.
:::
