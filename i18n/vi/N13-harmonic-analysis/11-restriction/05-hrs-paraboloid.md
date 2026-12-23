---
title: "Mặt paraboloid"
source: content/N13-harmonic-analysis/11-restriction/05-hrs-paraboloid.md
source_hash: "5851b58c"
translator: agent
reviewed_by: ""
---

## Một phương trình dưới dạng thác triển

Cho $u$ là nghiệm của $\partial_t u = i \Delta u$ trên $\mathbb{R}^n \times \mathbb{R}$ với $u(\cdot, 0) = f \in \mathcal{S}(\mathbb{R}^n)$ (@thm:fpde-schrodinger). Biến đổi của nó theo $x$ là $e^{-4\pi^2 i t |\xi|^2} \hat f(\xi)$, nên
$$ u(x, t) = \int_{\mathbb{R}^n} e^{2\pi i (x \cdot \xi - 2\pi t |\xi|^2)} \, \hat f(\xi) \, d\xi . $$ {#eq:hrs-schrodinger}
Đây là một toán tử thác triển. Mặt là mặt paraboloid $\tau = -2\pi|\xi|^2$ trong $\mathbb{R}^{n+1}$ với độ đo $d\xi$, và hàm trên mặt đó là $\hat f$. Mặt paraboloid có độ cong Gauss khác không. Nó không compact, nhưng nó có một tính đối xứng thay cho tính compact: nếu $u$ là một nghiệm, thì $u(\lambda x, \lambda^2 t)$ cũng là một nghiệm.

Trong số chiều $n + 1$ số mũ liên hợp của định lý Stein-Tomas là $\frac{2(n+2)}{n}$. Ta chờ đợi một cận cho $u$ trong $L^q(\mathbb{R}^{n+1})$ với $q$ này và với chuẩn $\lVert \hat f \rVert_2 = \lVert f \rVert_2$ ở vế phải.

::: theorem thm:hrs-strichartz (Bất đẳng thức Strichartz) {lean="none: Mathlib has no Schrödinger equation and no space-time bounds for it"}
Cho $n \ge 1$ và $q = \frac{2(n+2)}{n}$. Có một hằng số $C$ sao cho với mọi $f \in L^2(\mathbb{R}^n)$ nghiệm $u$ của $\partial_t u = i\Delta u$ với $u(\cdot, 0) = f$ thỏa mãn
$$ \Big( \int_{\mathbb{R}} \int_{\mathbb{R}^n} |u(x, t)|^q \, dx \, dt \Big)^{1/q} \le C \, \lVert f \rVert_2 . $$ {#eq:hrs-strichartz}
:::

Với mỗi $t$ cố định ta có $\lVert u(\cdot, t) \rVert_2 = \lVert f \rVert_2$, nên $u$ không nhỏ đi trong $L^2$. Định lý nói rằng trong $L^q$ nó nhỏ tại phần lớn các thời điểm. Nghiệm trải rộng ra (@fig:hrs-schrodinger).

::: figure fig:hrs-schrodinger {fig=n13-hrs-schrodinger width=0.95}
Môđun $|u(x, t)|$ với $n = 1$, chỗ nào lớn hơn thì đậm hơn. Trái: $f(x) = e^{-x^2/2}$. Phải: hai bó sóng $e^{-(x \pm 6)^2/2} \, e^{\pm 3ix/2}$ chuyển động về phía nhau với tốc độ $3$. Chúng gặp nhau tại $t = 2$ và giao thoa thành các vạch. Ở chính giữa $|u(0, 2)| = 2 \cdot 17^{-1/4} = 0.985$.
:::

Chứng minh dùng phương pháp $TT^*$. Thời gian là biến mà ta cắt dọc theo, và @prop:fpde-dispersion thay cho sự giảm của $\check\mu$.

::: proof thm:hrs-strichartz
Ta viết $U(t)f = u(\cdot, t)$. Theo @eq:hrs-schrodinger $U(t)$ là một toán tử unita trên $L^2(\mathbb{R}^n)$ với $U(t)U(s) = U(t+s)$ và $U(t)^* = U(-t)$.

*Một thời điểm.* Cho $g \in \mathcal{S}(\mathbb{R}^n)$ và $t \ne 0$. Ta có $\lVert U(t)g \rVert_2 = \lVert g \rVert_2$ và $\lVert U(t)g \rVert_\infty \le (4\pi|t|)^{-n/2} \lVert g \rVert_1$. Cho $a = \frac{2}{n+2}$. Khi đó $\frac1q = \frac{1-a}{2}$ và $\frac{na}{2} = 1 - a$. Theo định lý Riesz-Thorin
$$ \lVert U(t)g \rVert_q \le (4\pi|t|)^{-(1-a)} \, \lVert g \rVert_{q'} . $$ {#eq:hrs-one-time}

*Dạng đối ngẫu.* Cho $F \in C_c^\infty(\mathbb{R}^n \times \mathbb{R})$, $F_t = F(\cdot, t)$, và $W(x) = \int_{\mathbb{R}} (U(-t)F_t)(x) \, dt$. Hàm $U(-t)F_t(x)$ bằng $0$ với $t$ ở ngoài một khoảng bị chặn, và nó giảm nhanh hơn mỗi lũy thừa của $|x|$, đều theo $t$. Vậy ta có thể đổi thứ tự trong mọi tích phân dưới đây. Với $f \in \mathcal{S}(\mathbb{R}^n)$
$$ \int_{\mathbb{R}} \int_{\mathbb{R}^n} u \, \overline{F} \, dx \, dt = \int_{\mathbb{R}} \langle U(t)f, F_t \rangle \, dt = \langle f, W \rangle , $$ {#eq:hrs-dual-form}
$$ \lVert W \rVert_2^2 = \int_{\mathbb{R}} \int_{\mathbb{R}} \langle U(-t)F_t, U(-s)F_s \rangle \, ds \, dt = \int_{\mathbb{R}} \int_{\mathbb{R}} \langle F_t, U(t - s)F_s \rangle \, ds \, dt . $$ {#eq:hrs-square}

*Tổng trên các thời điểm.* Cho $\varphi(t) = \lVert F_t \rVert_{q'}$. Theo bất đẳng thức Hölder và @eq:hrs-one-time tích phân cuối cùng không quá
$$ C \int_{\mathbb{R}} \int_{\mathbb{R}} \varphi(t) \, |t - s|^{-(1-a)} \, \varphi(s) \, ds \, dt \le C \, \lVert \varphi \rVert_{q'} \, \lVert T_a \varphi \rVert_q \le C \, \lVert \varphi \rVert_{q'}^2 = C \, \lVert F \rVert_{q'}^2 . $$
Ở đây $T_a$ là tích phân phân thứ trong số chiều $1$. Các số mũ khớp với @thm:hip-hls: ta có $\frac{1}{q'} - \frac1q = 1 - \frac2q = a$, và $q' < \frac1a$ vì $\frac{2(n+2)}{n+4} < \frac{n+2}{2}$ với $n \ge 1$.

*Kết luận.* Theo @eq:hrs-dual-form ta có $\big| \int \int u \, \overline F \, dx \, dt \big| \le C \, \lVert f \rVert_2 \lVert F \rVert_{q'}$ với mọi $F \in C_c^\infty$. Cho $H$ là một hàm đơn giản trên $\mathbb{R}^{n+1}$ bằng $0$ ở ngoài một tập có độ đo hữu hạn. Có các hàm $F_k \in C_c^\infty$ với $F_k \to H$ trong $L^1$ và trong $L^{q'}$. Hàm $u$ bị chặn bởi $\lVert \hat f \rVert_1$, nên bất đẳng thức cũng đúng với $H$. Khi đó @lem:hip-converse cho @eq:hrs-strichartz với $f \in \mathcal{S}(\mathbb{R}^n)$. Với $f \in L^2$ ta lấy $f_k \in \mathcal{S}(\mathbb{R}^n)$ với $f_k \to f$ trong $L^2$. Các nghiệm $u_k$ dần tới $u$ trong $L^2(\mathbb{R}^n \times [-T, T])$ với mỗi $T$. Vậy một dãy con dần tới $u$ hầu khắp nơi, và bổ đề Fatou cho cận của $u$.
:::

Số mũ này là duy nhất, vì cận phải tương thích với phép đổi tỉ lệ (@exr:hrs-scaling). Trong các sách về phương trình vi phân còn có các cận với những số mũ khác nhau theo $x$ và theo $t$. Ta chỉ cần cận này.

## Các hàm Gauss

::: example ex:hrs-gaussian (Tỉ số của một hàm Gauss)
Cho $f(x) = e^{-|x|^2/2}$, nên $\lVert f \rVert_2^2 = \pi^{n/2}$. Nghiệm của $\partial_t u = i\Delta u$ và môđun của nó là
$$ u(x, t) = (1 + 2it)^{-n/2} \, e^{-\frac{|x|^2}{2(1 + 2it)}} , \qquad |u(x, t)| = (1 + 4t^2)^{-n/4} \, e^{-\frac{|x|^2}{2(1 + 4t^2)}} . $$ {#eq:hrs-gaussian}
Với $n = 2$ số mũ là $4$, và
$$ \int_{\mathbb{R}} \int_{\mathbb{R}^2} |u|^4 \, dx \, dt = \int_{\mathbb{R}} \frac{1}{(1 + 4t^2)^2} \cdot \frac{\pi (1 + 4t^2)}{2} \, dt = \frac{\pi}{2} \int_{\mathbb{R}} \frac{dt}{1 + 4t^2} = \frac{\pi^2}{4} . $$
Vậy lũy thừa bậc bốn của tỉ số giữa hai vế trong @eq:hrs-strichartz là $\frac14$, và tỉ số là $2^{-1/2} = 0.7071$. Với $n = 1$ số mũ là $6$, và @exr:hrs-gaussian cho tỉ số $12^{-1/12} = 0.8130$.
:::

Vậy $C \ge 2^{-1/2}$ với $n = 2$ và $C \ge 12^{-1/12}$ với $n = 1$. Các số này ứng với phương trình $\partial_t u = i\Delta u$ của @thm:fpde-schrodinger. Nếu có thừa số $\frac12$ trước $\Delta$ thì chúng thay đổi. Trong cả hai số chiều chúng là các hằng số tốt nhất, và ta chứng minh điều này trong @exr:hrs-foschi. Các hàm đạt cực đại là đúng các hàm $e^{-a|x|^2 + b \cdot x + c}$ với $\operatorname{Re} a > 0$, $b \in \mathbb{C}^n$ và $c \in \mathbb{C}$ [@foschi2007].

::: check chk:hrs-paraboloid
1. Với $n = 2$ thì $a$, $q$ và $q'$ bằng bao nhiêu?
2. Vì sao chứng minh không dùng được cho phương trình truyền nhiệt $\partial_t u = \Delta u$ trên toàn bộ $\mathbb{R}$, và một cận @eq:hrs-strichartz với $t > 0$ có còn đúng không?
3. Với những $f \in L^2(\mathbb{R}^n)$ nào thì $\lVert u(\cdot, t) \rVert_q$ như nhau với mọi $t$?
:::
