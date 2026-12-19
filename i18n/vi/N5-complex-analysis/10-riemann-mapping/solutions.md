---
title: Lời giải
source: content/N5-complex-analysis/10-riemann-mapping/solutions.md
source_hash: "9467406e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rmt-space
Ở đây $\lVert z \rVert_{K_n} = \frac{n}{n + 1} < 1$, nên $\rho(z, 0) = \sum_{n \ge 1} 2^{-n} \frac{n}{n + 1} = 1 - \sum_{n \ge 1} \frac{2^{-n}}{n + 1}$. Với $\sum_{n \ge 1} \frac{x^{n}}{n + 1} = \frac{-\log(1 - x) - x}{x}$ tại $x = \frac12$, giá trị này là $1 - (2 \log 2 - 1) = 2 - 2 \log 2 \approx 0.6137$. Với $m$ tổng quát, các số hạng là $2^{-n} (\frac{n}{n + 1})^m$, và chúng dần tới $0$ khi $m \to \infty$ với mỗi $n$. Phần đuôi sau $N$ số hạng nhỏ hơn $2^{-N}$, nên $\rho(z^m, 0) \to 0$, đúng như phải thế vì $z^m \to 0$ đều địa phương trên $\mathbb{D}$.
:::

::: answer chk:rmt-montel
(a) Chuẩn tắc: $|z^n + 1/n| \le 2$ trên $\mathbb{D}$. (b) Không chuẩn tắc: tại $z = 1/2$ các giá trị $e^{n/2}$ không có dãy con hội tụ. (c) Chuẩn tắc: trên $\bar D(0, r)$ cận là $\frac{1}{1 - r}$, nên họ bị chặn địa phương và định lý Montel áp dụng được.
:::

::: answer chk:rmt-roots
Lấy căn chính $h(z) = \sqrt z$. Khi đó $h(U)$ là nửa mặt phẳng phải $\{ \operatorname{Re} w > 0 \}$ và $-h(U)$ là nửa mặt phẳng trái. Đĩa lớn nhất tâm $-1$ không giao $h(U)$ là $D(-1, 1)$, vì khoảng cách từ $-1$ tới trục ảo là $1$.
:::

::: answer chk:rmt-theorem
Ánh xạ $f(z) = \frac{z - i}{z + i}$ đưa $\mathbb{H}$ lên $\mathbb{D}$ với $f(i) = 0$ và $f'(z) = \frac{2i}{(z + i)^2}$, nên $f'(i) = \frac{2i}{(2i)^2} = -\frac{i}{2}$. Nhân với $i$: ánh xạ Riemann là $i \frac{z - i}{z + i}$, với đạo hàm $\frac12$ tại $i$. Bán kính bảo giác là $2$.
:::

::: answer chk:rmt-proof
Thừa số là $\frac{1}{|Q'(0)|} = \frac{1 + |c|}{2 \sqrt{|c|}} = \frac{1.36}{1.2} \approx 1.133$.
:::

::: answer chk:rmt-simply-connected
(a) Không: đường tròn $|z| = 2$ quấn một vòng quanh $0 \notin U$. (b) Có, theo @ex:rmt-complement với tia $E = [0, \infty)$. (c) Có: phần bù là hợp của $[0, 1)$ và $\{ |z| \ge 1 \}$, một tập đóng, liên thông và không bị chặn. (d) Không: đường tròn $|z| = \frac12$ quấn một vòng quanh $0$.
:::

::: answer chk:rmt-boundary
Ánh xạ $f/2$ được chuẩn hóa, nên ảnh của nó chứa $D(0, \frac14)$. Vậy $f(\mathbb{D})$ chứa $D(0, \frac12)$.
:::

::: answer chk:rmt-computing
Theo @eq:rmt-koebe-step, thừa số là $\frac{1 + 0.64}{2 \cdot 0.8} = \frac{1.64}{1.6} = 1.025$.
:::

## Bài tập

::: solution exr:rmt-locally-bounded
(a) Có: $|z^n| \le 1$ trên $\mathbb{D}$. (b) Có. Một tập compact $K \subseteq \mathbb{D}$ nằm trong một đĩa $|z| \le r$ với $r < 1$, và $n r^n \to 0$, nên $\sup_n n r^n$ hữu hạn. (c) Không: tập compact $\{ \frac12 \}$ có $\sup_n \frac{n}{2} = \infty$. (d) Có: trên $|z| \le r$ mỗi ánh xạ bị chặn bởi $\frac{1}{1 - r}$.
:::

::: solution exr:rmt-normal-which
Trên $\mathbb{D}$ họ bị chặn bởi $1$, nên nó chuẩn tắc theo định lý Montel; thực ra $z^n \to 0$ đều địa phương. Trên $\{ |z| > 1 \}$ ta có $|2^n| \to \infty$, nên không dãy con nào hội tụ, ngay cả tại điểm $2$. Trên $D(1, \frac12)$ họ không chuẩn tắc. Giả sử một dãy con hội tụ đều địa phương tới $g$ ở đó. Trên $D(1, \frac12) \cap \mathbb{D}$ giới hạn là $0$, nên $g = 0$ theo định lý đồng nhất (@thm:cif-identity). Nhưng tại $z = 1.2$ dãy con dần tới $\infty$.
:::

::: solution exr:rmt-half-planes
Ánh xạ $f(z) = \frac{z - 1}{z + 1}$ đưa nửa mặt phẳng phải lên $\mathbb{D}$, vì $|z - 1| < |z + 1|$ đúng khi $\operatorname{Re} z > 0$. Nó là một ánh xạ Möbius, nên nó đơn ánh, và $f(1) = 0$. Đạo hàm $\frac{2}{(z + 1)^2}$ của nó bằng $\frac12$ tại $1$. Vậy $f$ là ánh xạ Riemann, và bán kính bảo giác là $2$. Khoảng cách từ $1$ tới biên là $d = 1$, và quả thật $1 \le 2 \le 4$.
:::

::: solution exr:rmt-bounded-compact
Gọi tập đó là $B$. Nó bị chặn địa phương, nên nó chuẩn tắc theo định lý Montel, và bao đóng của nó trong $H(U)$ là compact. Tập $B$ đóng: nếu $\rho(f_k, f) \to 0$ với $f_k \in B$, thì $f_k(z) \to f(z)$ với mỗi $z$, nên $|f(z)| \le 1$. Vậy $B$ bằng bao đóng của nó và là compact.
:::

::: solution exr:rmt-slit-plane
Căn bậc hai chính ánh xạ $\mathbb{C} \setminus (-\infty, 0]$ song ánh lên nửa mặt phẳng phải và đưa $1$ tới $1$, với đạo hàm $\frac12$ tại đó. Ánh xạ $\frac{w - 1}{w + 1}$ của @exr:rmt-half-planes đưa nửa mặt phẳng phải lên $\mathbb{D}$, với đạo hàm $\frac12$ tại $1$. Vậy $f$ bảo giác lên $\mathbb{D}$, $f(1) = 0$, và $f'(1) = \frac12 \cdot \frac12 = \frac14$. Bán kính bảo giác là $4$ và khoảng cách tới biên là $1$, nên cận trên của @eq:rmt-conformal-radius đạt được.
:::

::: solution exr:rmt-plane-not-disc
1. Một ánh xạ bảo giác $f \colon \mathbb{C} \to \mathbb{D}$ là một hàm nguyên bị chặn, nên nó là hằng theo @thm:cif-liouville. Một ánh xạ hằng không đơn ánh.
2. Cho $g \colon \mathbb{D} \setminus \{ 0 \} \to \mathbb{D}$ bảo giác. Nó bị chặn gần $0$, nên nó thác triển chỉnh hình tới $\mathbb{D}$ theo @thm:laur-riemann-removable, với $|g| \le 1$. Thác triển này không là hằng, nên $g(\mathbb{D})$ mở (@thm:argp-open-mapping), và $w = g(0)$ nằm trong $\mathbb{D}$. Vì $g$ ánh xạ $\mathbb{D} \setminus \{ 0 \}$ lên $\mathbb{D}$, có $z_1 \ne 0$ với $g(z_1) = w$. Lấy các đĩa rời nhau $D_0$ tâm $0$ và $D_1$ tâm $z_1$ trong $\mathbb{D}$. Tập $g(D_0) \cap g(D_1)$ là một lân cận mở của $w$, nên nó chứa một điểm $w' \ne w$. Khi đó $w' = g(p) = g(q)$ với $p \in D_0$, $q \in D_1$, và $p \ne 0$ vì $g(0) = w$. Vậy $g$ nhận giá trị $w'$ tại hai điểm của $\mathbb{D} \setminus \{ 0 \}$, mâu thuẫn.
:::

::: solution exr:rmt-positive-real
Cho $f \in \mathcal{P}$ và $g = \frac{f - 1}{f + 1}$. Vì $|f - 1| < |f + 1|$ khi $\operatorname{Re} f > 0$, ánh xạ $g$ đưa $\mathbb{D}$ vào $\mathbb{D}$, và $g(0) = 0$. Theo bổ đề Schwarz, $|g(z)| \le |z|$. Bây giờ $f = \frac{1 + g}{1 - g}$, nên
$$ |f(z)| \le \frac{1 + |g(z)|}{1 - |g(z)|} \le \frac{1 + |z|}{1 - |z|}, $$
vì $t \mapsto \frac{1 + t}{1 - t}$ tăng trên $[0, 1)$. Trên $|z| \le r$ mọi phần tử của $\mathcal{P}$ bị chặn bởi $\frac{1 + r}{1 - r}$. Vậy $\mathcal{P}$ bị chặn địa phương, và chuẩn tắc theo định lý Montel.
:::

::: solution exr:rmt-annulus
Giả sử $g^2 = z$ trên $A$. Khi đó $g$ không có không điểm, và $2 g g' = 1$, nên $\frac{g'}{g} = \frac{1}{2z}$. Cho $\gamma$ là đường tròn $|z| = \frac32$. Khi đó $\oint_\gamma \frac{g'}{g} \, dz = \oint_{g \circ \gamma} \frac{dw}{w} = 2\pi i \, n(g \circ \gamma, 0)$, một bội nguyên của $2\pi i$ theo @thm:cint-index-integer. Nhưng $\oint_\gamma \frac{dz}{2z} = \pi i$. Đây là một mâu thuẫn.
:::

::: solution exr:rmt-conformal-radius
(a) Ánh xạ $e^z$ đưa dải song ánh lên $\mathbb{H}$ và đưa $\frac{i\pi}{2}$ tới $i$. Ánh xạ $h(w) = i \frac{w - i}{w + i}$ là ánh xạ Riemann của $\mathbb{H}$ với điểm gốc $i$, với $h'(i) = \frac12$. Đạo hàm của $h(e^z)$ tại $\frac{i\pi}{2}$ là $\frac12 \cdot i$. Vậy ánh xạ Riemann là $f(z) = -i \, h(e^z)$, với $f'(\frac{i\pi}{2}) = \frac12$, và bán kính bảo giác là $2$. Khoảng cách tới biên là $d = \frac{\pi}{2}$, và $\frac{\pi}{2} \le 2 \le 2\pi$.

(b) Ánh xạ $z^2$ đưa góc phần tư song ánh lên $\mathbb{H}$ và đưa $1 + i$ tới $2i$. Ánh xạ $\frac{w - 2i}{w + 2i}$ đưa $\mathbb{H}$ lên $\mathbb{D}$ với đạo hàm $\frac{4i}{(4i)^2} = -\frac{i}{4}$ tại $2i$. Ánh xạ hợp có đạo hàm $-\frac{i}{4} \cdot 2(1 + i) = \frac{1 - i}{2} = \frac{\sqrt{2}}{2} e^{-i\pi/4}$ tại $1 + i$. Vậy ánh xạ Riemann là $f(z) = e^{i\pi/4} \frac{z^2 - 2i}{z^2 + 2i}$ với $f'(1 + i) = \frac{\sqrt{2}}{2}$, và bán kính bảo giác là $\sqrt{2}$. Ở đây $d = 1$, và $1 \le \sqrt{2} \le 4$.
:::

::: solution exr:rmt-real-symmetric
Đặt $g(z) = \overline{f(\bar z)}$. Nó chỉnh hình trên $U$, vì chuỗi lũy thừa của nó tại mỗi điểm là chuỗi liên hợp của chuỗi của $f$. Nó là một song ánh từ $U$ lên $\mathbb{D}$, với $g(a) = \overline{f(a)} = 0$ và $g'(a) = \overline{f'(a)} = f'(a) > 0$. Theo @thm:rmt-uniqueness, $g = f$. Với $x \in U$ thực, điều này cho $f(x) = \overline{f(x)}$, nên $f(x)$ là số thực.
:::

::: solution exr:rmt-montel-converse
Giả sử một họ chuẩn tắc $\mathcal{F}$ không bị chặn địa phương. Khi đó có một tập compact $K \subseteq U$ và các $f_n \in \mathcal{F}$ với $\sup_K |f_n| \ge n$. Một dãy con hội tụ đều trên $K$ tới một hàm liên tục $f$, hàm này bị chặn trên $K$, chẳng hạn bởi $C$. Khi đó $\sup_K |f_n| \le C + 1$ với $n$ lớn trong dãy con, mâu thuẫn.
:::

::: solution exr:rmt-vitali
Theo định lý Montel, mọi dãy con của $(f_n)$ có một dãy con nữa hội tụ đều địa phương. Cho $g$ và $h$ là hai giới hạn như vậy. Cả hai đều bằng $\lim f_n(z)$ với $z \in E$, nên $g = h$ trên $E$, và $g = h$ trên $U$ theo định lý đồng nhất (@thm:cif-identity). Gọi giới hạn chung này là $f$. Giả sử $f_n \not\to f$ đều địa phương. Khi đó có một tập compact $K$, một $\varepsilon > 0$ và một dãy con với $\sup_K |f_n - f| \ge \varepsilon$. Một dãy con nữa hội tụ đều địa phương, và giới hạn của nó là $f$, mâu thuẫn.
:::

::: solution exr:rmt-automorphisms
1. Nếu $T$ là một tự đẳng cấu của $\mathbb{D}$, thì $f^{-1} \circ T \circ f$ là một song ánh chỉnh hình từ $U$ lên chính nó. Ngược lại, với một tự đẳng cấu $S$ của $U$, ánh xạ $T = f \circ S \circ f^{-1}$ là một tự đẳng cấu của $\mathbb{D}$, và $S = f^{-1} \circ T \circ f$.
2. Nếu $S(a) = a$, thì $T(0) = 0$, nên $T(w) = e^{i\theta} w$ theo @thm:conf-disc-automorphisms. Theo quy tắc dây chuyền, $S'(a) = (f^{-1})'(0) \, e^{i\theta} f'(a) = e^{i\theta}$. Nếu $S'(a) > 0$, thì $e^{i\theta} = 1$ và $S$ là ánh xạ đồng nhất.
3. Với $b \in U$, ánh xạ $S = f^{-1} \circ \varphi_{-f(b)} \circ f$ là một tự đẳng cấu của $U$ với $S(a) = b$, vì $\varphi_{-f(b)}(0) = f(b)$. Gọi ánh xạ này là $S_b$. Khi đó $S_c \circ S_b^{-1}$ là một tự đẳng cấu của $U$ đưa $b$ tới $c$.
:::

::: solution exr:rmt-quarter
1. Viết $g(z) = \sum_{k \le 1} c_k z^k$ với $c_1 = 1$, $c_0 = b_0$ và $c_{-n} = b_n$. Trên $z = r e^{i\theta}$ ta có $\bar g = \sum_k \bar c_k r^k e^{-ik\theta}$ và $dg = \sum_k k c_k r^k e^{ik\theta} \, i \, d\theta$. Tích của các số hạng với $k$ khác nhau có tích phân bằng $0$ trên $[0, 2\pi]$, nên
$$ \frac{1}{2i} \oint \bar g \, dg = \pi \sum_k k |c_k|^2 r^{2k} = \pi \Big( r^2 - \sum_{n \ge 1} n |b_n|^2 r^{-2n} \Big). $$
Vì $g$ đơn ánh, ảnh của đường tròn là một đường cong Jordan, và tích phân là diện tích của miền bị chặn bên trong nó, vốn không âm. Vậy $\sum_{n \le N} n |b_n|^2 r^{-2n} \le r^2$ với mỗi $N$. Cho $r \to 1$ rồi $N \to \infty$.
2. Hàm $f(z)/z$ không có không điểm trên $\mathbb{D}$, vì $0$ là không điểm duy nhất của $f$ và nó là không điểm đơn. Vậy $f(z^2)/z^2$ có một căn bậc hai chỉnh hình với giá trị $1$ tại $0$ (@cor:cint-log-simply-connected), và $h$ chỉnh hình. Nó là hàm lẻ, vì $h(-z) = -z \sqrt{f(z^2)/z^2} = -h(z)$. Nếu $h(z_1) = h(z_2)$, thì $f(z_1^2) = f(z_2^2)$, nên $z_1^2 = z_2^2$ và $z_1 = \pm z_2$. Nếu $z_1 = -z_2$, thì $h(z_1) = -h(z_2) = -h(z_1)$, nên $h(z_1) = 0$ và $z_1 = z_2 = 0$. Vậy $h$ đơn ánh. Chuỗi của nó là $h(z) = z + \frac{a_2}{2} z^3 + \dots$, nên $g(z) = 1/h(1/z) = z - \frac{a_2}{2} z^{-1} + \dots$ trên $|z| > 1$. Ánh xạ $g$ đơn ánh, nên phần 1 cho $|b_1| = \frac{|a_2|}{2} \le 1$.
3. Ánh xạ $F = \frac{w f}{w - f}$ là $f$ hợp với một ánh xạ Möbius, nên nó đơn diệp, và $F(0) = 0$. Chuỗi của nó là $F(z) = f(z) \big( 1 + \frac{f(z)}{w} + \dots \big) = z + \big( a_2 + \frac1w \big) z^2 + \dots$. Theo phần 2, $|a_2 + \frac1w| \le 2$, nên $\frac{1}{|w|} \le 2 + |a_2| \le 4$.
:::

::: solution exr:rmt-caratheodory
1. Viết $z = z_0 + \rho e^{i\theta}$. Cung $C_\rho$ ứng với một khoảng của $\theta$ có độ dài nhỏ hơn $\pi$. Theo bất đẳng thức Cauchy-Schwarz,
$$ L(\rho)^2 = \Big( \int |g'(z)| \, \rho \, d\theta \Big)^2 \le \pi \rho^2 \int |g'(z)|^2 \, d\theta. $$
Chia cho $\rho$ và lấy tích phân theo $\rho \in (\delta, \sqrt\delta)$. Vế phải trở thành $\pi$ nhân với tích phân của $|g'|^2$ trên một phần của $\mathbb{D}$, chính là diện tích ảnh của phần đó, không vượt quá $\operatorname{area}(U)$. Vì $\int_\delta^{\sqrt\delta} \frac{d\rho}{\rho} = \frac12 \log \frac1\delta$, giá trị nhỏ nhất của $L(\rho)^2$ trên khoảng này không vượt quá $\frac{2\pi \operatorname{area}(U)}{\log(1/\delta)}$.
2. Giả sử $g$ không liên tục đều. Khi đó có $\varepsilon > 0$ và các $z_n, z_n'$ với $|z_n - z_n'| \to 0$ và $|g(z_n) - g(z_n')| \ge \varepsilon$. Chuyển sang một dãy con, cả hai dần tới một điểm $z_0$, và $|z_0| = 1$, vì $g$ liên tục đều trên các tập con compact của $\mathbb{D}$. Ta có thể lấy $\varepsilon < \operatorname{dist}(g(0), J)$. Chọn $\eta < \frac{\varepsilon}{3}$ như trong gợi ý ứng với $\frac{\varepsilon}{3}$, rồi chọn $\delta$ đủ nhỏ để cận của phần 1 nhỏ hơn $\eta^2$ và $0 \notin D(z_0, \sqrt\delta)$. Lấy $\rho$ từ phần 1. Đường cong $g(C_\rho)$ có độ dài nhỏ hơn $\eta$, nên nó có các điểm đầu mút $p, q$; chúng nằm trên $J$, vì $g(z)$ rời khỏi mọi tập con compact của $U$ khi $|z| \to 1$. Vậy $|p - q| < \eta$, và một cung $\beta$ của $J$ từ $p$ tới $q$ có đường kính nhỏ hơn $\frac{\varepsilon}{3}$. Đường cong $g(C_\rho)$ cắt $U$ thành hai phần, được bao bởi $g(C_\rho) \cup \beta$ và bởi $g(C_\rho)$ cùng cung còn lại. Một phần là $g(D(z_0, \rho) \cap \mathbb{D})$, và phần kia chứa $g(0)$. Phần bên trong $g(C_\rho) \cup \beta$ có đường kính nhỏ hơn $\frac{2\varepsilon}{3}$ và biên của nó gặp $J$, nên nó không chứa $g(0)$, vì $\varepsilon < \operatorname{dist}(g(0), J)$. Vậy $g(D(z_0, \rho) \cap \mathbb{D})$ là phần này. Với $n$ lớn, cả $z_n$ và $z_n'$ đều nằm trong $D(z_0, \rho)$, nên $|g(z_n) - g(z_n')| < \varepsilon$, mâu thuẫn. Một hàm liên tục đều trên $\mathbb{D}$ thác triển liên tục tới $\bar{\mathbb{D}}$, vì nó đưa dãy Cauchy thành dãy Cauchy và $\mathbb{C}$ đầy đủ (@def:cmpl-complete).
:::

::: solution exr:rmt-square-compute
1. Công thức Simpson, với phép đổi biến $t = 1 - s^2$ cho tích phân thứ nhất để khử điểm kỳ dị tại $1$, cho $K = 1.311029$ và $\int_0^1 (1 + t^4)^{-1/2} \, dt = 0.927037 = K/\sqrt{2}$. Ánh xạ $G$ của @eq:rmt-square nhận giá trị thực trên $(-1, 1)$, và nó đưa $1$ tới trung điểm $\frac12$ của cạnh phải của $Q$. Vậy $A \int_0^1 (1 + t^4)^{-1/2} \, dt = \frac12$, và tích phân bằng $\frac{1}{2A} = \frac{K}{\sqrt{2}}$.
2. Kiểm thử `TestSquare` trong `riemannmap_test.go` làm việc này: nó gọi `New` với một đường cong chạy một vòng quanh biên của $Q$ và $400$ điểm mẫu, rồi gọi `Step` nhiều lần, rồi `Bounds`. Sau $200$ bước khoảng kẹp là $[1.8094, 1.8666]$, và sau $400$ bước nó là $[1.8312, 1.8602]$. Cả hai đều chứa $\sqrt{2} K = 1.854075$.
3. Từ bảng, $n (1 - r_n)$ bằng $5.4$, $5.8$, $6.1$ và $6.2$ với $n = 50, 100, 200, 400$, nên $C \approx 6.2$. Độ rộng của khoảng kẹp là $|F_n'(a)| (\frac{1}{r_n} - 1) \approx 1.85 \cdot \frac{6.2}{n}$. Nó nhỏ hơn $10^{-3}$ khi $n \approx 11\,500$ bước. Khi đó các điểm mẫu cũng phải dày hơn, vì sai số lấy mẫu phải nhỏ hơn $10^{-3}$.
:::

::: solution exr:rmt-lean
Phát biểu thứ nhất là `BoundedContinuousFunction.arzela_ascoli` với tập compact $\bar D(0, R)$ làm tập giá trị. Phát biểu thứ hai là `TendstoLocallyUniformlyOn.differentiableOn`, định lý Weierstrass trong Mathlib.

```lean
example {α : Type*} [TopologicalSpace α] [CompactSpace α]
    (A : Set (BoundedContinuousFunction α ℂ)) (R : ℝ)
    (hA : ∀ f ∈ A, ∀ x, ‖f x‖ ≤ R)
    (hE : Equicontinuous fun f : A => (f : α → ℂ)) :
    IsCompact (closure A) :=
  BoundedContinuousFunction.arzela_ascoli (Metric.closedBall 0 R)
    (isCompact_closedBall 0 R) A (fun f x hf => by simpa using hA f hf x) hE

example {U : Set ℂ} (hU : IsOpen U) {F : ℕ → ℂ → ℂ} {f : ℂ → ℂ}
    (hF : ∀ n, DifferentiableOn ℂ (F n) U)
    (hlim : TendstoLocallyUniformlyOn F f Filter.atTop U) :
    DifferentiableOn ℂ f U :=
  hlim.differentiableOn (Filter.Eventually.of_forall hF) hU
```
:::
