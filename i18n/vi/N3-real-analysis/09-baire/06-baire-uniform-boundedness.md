---
title: Tính bị chặn đều
source: content/N3-real-analysis/09-baire/06-baire-uniform-boundedness.md
source_hash: "be4e74df"
translator: agent
reviewed_by: ""
---

Một họ các hàm liên tục có thể bị chặn tại mỗi điểm mà vẫn không bị chặn trên mỗi khoảng gần một điểm nào đó. Định lý Baire giới hạn cách điều này có thể xảy ra: trên một không gian đầy đủ, một họ bị chặn tại mỗi điểm thì bị chặn đều trên một hình cầu nào đó. Với các ánh xạ tuyến tính, một hình cầu là đủ để chặn cả họ. Đây là định lý Banach và Steinhaus, và nó cho thấy có những hàm liên tục mà chuỗi Fourier phân kỳ.

## Bị chặn tại mỗi điểm, bị chặn trên một hình cầu

::: proposition prop:baire-osgood (Định lý Osgood)
Cho $X$ là một không gian mêtric đầy đủ khác rỗng, và cho $\mathcal{F}$ là một họ các hàm liên tục $X \to \mathbb{R}$ sao cho $\sup_{f \in \mathcal{F}} |f(x)| < \infty$ với mỗi $x \in X$. Khi đó có một hình cầu mở khác rỗng $B$ và một số $n$ với $|f(y)| \le n$ với mọi $f \in \mathcal{F}$ và mọi $y \in B$. Hợp của các hình cầu như vậy trù mật trong $X$.
:::

::: proof
Với $n \ge 1$, đặt $A_n = \{ x \in X : |f(x)| \le n \text{ với mọi } f \in \mathcal{F} \}$. Nó là giao của các tập đóng $\{ x : |f(x)| \le n \}$, nên nó là tập đóng. Theo giả thiết, mỗi $x$ nằm trong $A_n$ với một $n$ nào đó, nên $X = \bigcup_n A_n$. Theo phần 3 của @cor:baire-category, tập $\bigcup_n \operatorname{int} A_n$ trù mật. Mỗi điểm của nó có một hình cầu quanh nó nằm trong một $A_n$ nào đó, và trên hình cầu đó mọi $|f|$ đều không quá $n$.
:::

Mệnh đề này là của Osgood, người đã chứng minh nó năm 1897 cho các dãy hàm liên tục trên một khoảng [@osgood1897]. Như trong định lý Baire, cần có tính đầy đủ. Họ trong @ex:baire-c00 dưới đây sống trên một không gian không đầy đủ, và nó bị chặn tại mỗi điểm nhưng không bị chặn trên hình cầu nào.

## Định lý Banach và Steinhaus

Với các ánh xạ tuyến tính, cận trên một hình cầu lan ra toàn không gian nhờ tính tuyến tính. Ta dùng các ánh xạ tuyến tính bị chặn và chuẩn toán tử của Chương 7 (@def:nsp-bounded-operator, @def:nsp-operator-norm).

::: theorem thm:baire-uniform-boundedness (Nguyên lý bị chặn đều)
Cho $V$ là một không gian Banach, $W$ là một không gian định chuẩn, và $(T_i)_{i \in I}$ là một họ các ánh xạ tuyến tính bị chặn $V \to W$.

1. Nếu $\sup_{i} \lVert T_i x \rVert < \infty$ với mỗi $x \in V$ thì $\sup_{i} \lVert T_i \rVert < \infty$.
2. Nếu $\sup_{i} \lVert T_i \rVert = \infty$ thì tập các điểm $x \in V$ với $\sup_{i} \lVert T_i x \rVert = \infty$ là tập phần dư trong $V$, và đặc biệt là trù mật.
:::

::: proof
Với $n \ge 1$, đặt $A_n = \{ x \in V : \lVert T_i x \rVert \le n \text{ với mọi } i \in I \}$. Mỗi hàm $x \mapsto \lVert T_i x \rVert$ liên tục, vì $\big| \lVert T_i x \rVert - \lVert T_i y \rVert \big| \le \lVert T_i \rVert \, \lVert x - y \rVert$. Vậy $A_n$ là tập đóng. Ta chỉ ra: nếu một $A_n$ nào đó chứa một hình cầu $B(x_0, r)$ với $r > 0$ thì $\lVert T_i \rVert \le 2n/r$ với mỗi $i$.

Cho $\lVert u \rVert \le 1$ và $0 < s < r$. Khi đó $x_0$ và $x_0 + su$ nằm trong $B(x_0, r)$, nên theo tính tuyến tính của $T_i$,
$$ s \lVert T_i u \rVert = \lVert T_i(x_0 + su) - T_i x_0 \rVert \le n + n = 2n . $$
Vậy $\lVert T_i u \rVert \le 2n/s$, và cho $s \to r$ ta được $\lVert T_i u \rVert \le 2n/r$. Điều này chặn $\lVert T_i \rVert$.

1. Dưới giả thiết này, $V = \bigcup_n A_n$, và theo @cor:baire-category có một $A_n$ có phần trong khác rỗng. Vậy có một $A_n$ chứa một hình cầu, và $\sup_i \lVert T_i \rVert \le 2n/r$.
2. Nếu các chuẩn không bị chặn thì không $A_n$ nào chứa một hình cầu. Vậy mỗi tập đóng $A_n$ có phần trong rỗng, và nó không đâu trù mật. Các điểm với $\sup_i \lVert T_i x \rVert < \infty$ tạo thành tập gầy $\bigcup_n A_n$. Phần bù của nó là tập phần dư, và trù mật theo @cor:baire-category.
:::

::: lean thm:baire-uniform-boundedness
:::

Banach và Steinhaus gọi phần 2 là nguyên lý ngưng tụ các điểm kỳ dị [@banachsteinhaus1927]. Nếu các chuẩn không bị chặn thì các điểm xấu không hiếm, mà là điển hình.

::: corollary cor:baire-pointwise-limit (Giới hạn từng điểm của các ánh xạ tuyến tính bị chặn)
Cho $V$ là một không gian Banach, $W$ là một không gian định chuẩn, và $T_k \colon V \to W$ là các ánh xạ tuyến tính bị chặn sao cho $T x = \lim_k T_k x$ tồn tại với mỗi $x \in V$. Khi đó $T$ là một ánh xạ tuyến tính bị chặn, và $\lVert T \rVert \le \sup_k \lVert T_k \rVert < \infty$.
:::

::: proof
Ánh xạ $T$ tuyến tính, vì giới hạn bảo toàn tổng và bội. Một dãy hội tụ thì bị chặn, nên $\sup_k \lVert T_k x \rVert < \infty$ với mỗi $x$, và $C = \sup_k \lVert T_k \rVert$ hữu hạn theo @thm:baire-uniform-boundedness. Khi đó $\lVert T x \rVert = \lim_k \lVert T_k x \rVert \le C \lVert x \rVert$.
:::

::: lean cor:baire-pointwise-limit
:::

Tính đầy đủ của $V$ là cần thiết.

::: example ex:baire-c00 (Một họ bị chặn tại mỗi điểm trên một không gian không đầy đủ)
Cho $c_{00}$ là không gian các dãy số thực chỉ có hữu hạn số hạng khác không, với chuẩn sup. Nó không đầy đủ. Đặt $T_n x = n x_n$, một ánh xạ tuyến tính $c_{00} \to \mathbb{R}$ với $|T_n x| \le n \lVert x \rVert_\infty$. Với dãy $e_n$ có số hạng thứ $n$ bằng $1$ và các số hạng khác bằng $0$, ta có $|T_n e_n| = n$, nên $\lVert T_n \rVert = n$. Với một $x \in c_{00}$ cố định, $x_n = 0$ với mọi $n$ đủ lớn, nên $\sup_n |T_n x| < \infty$. Họ này bị chặn tại mỗi điểm, nhưng các chuẩn của nó không bị chặn. Nó cũng không bị chặn trên mỗi hình cầu $B(x_0, r)$: với $n$ lớn, $x_0 + \tfrac{r}{2} e_n$ nằm trong hình cầu, và $T_n$ nhận giá trị $\tfrac{nr}{2}$ tại đó.
:::

## Một hàm liên tục có chuỗi Fourier phân kỳ

Một hàm liên tục $f$ trên $[-\pi, \pi]$ có các hệ số Fourier
$$ a_k = \frac{1}{\pi} \int_{-\pi}^{\pi} f(t) \cos kt \, dt , \qquad b_k = \frac{1}{\pi} \int_{-\pi}^{\pi} f(t) \sin kt \, dt , $$
và chuỗi Fourier của nó là $\tfrac{a_0}{2} + \sum_{k \ge 1} (a_k \cos kx + b_k \sin kx)$. Tổng riêng của nó tại $x = 0$ là
$$ S_n f(0) = \frac{a_0}{2} + \sum_{k=1}^n a_k = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(t) D_n(t) \, dt , \qquad D_n(t) = 1 + 2 \sum_{k=1}^n \cos kt . $$ {#eq:baire-dirichlet-kernel}
Hàm $D_n$ là nhân Dirichlet. Đẳng thức $2 \cos kt \sin \tfrac{t}{2} = \sin (k + \tfrac12) t - \sin (k - \tfrac12) t$ làm cho tổng rút gọn kiểu ống lồng, và cho $D_n(t) = \sin((n + \tfrac12) t)/\sin \tfrac{t}{2}$ khi $0 < |t| \le \pi$.

Cho $V$ là không gian các hàm liên tục $f$ trên $[-\pi, \pi]$ với $f(-\pi) = f(\pi)$, với chuẩn max. Nó là một không gian con đóng của $C[-\pi, \pi]$, nên nó là một không gian Banach. Với mỗi $n$, ánh xạ $\varphi_n(f) = S_n f(0)$ tuyến tính trên $V$.

::: proposition prop:baire-lebesgue-constants (Các tổng riêng tại một điểm)
Ánh xạ tuyến tính $\varphi_n \colon V \to \mathbb{R}$ bị chặn, và
$$ \lVert \varphi_n \rVert = \frac{1}{2\pi} \int_{-\pi}^{\pi} |D_n(t)| \, dt \ge \frac{4}{\pi^2} \log(n + 1) . $$ {#eq:baire-lebesgue-constants}
:::

::: proof
Đặt $L_n = \tfrac{1}{2\pi} \int_{-\pi}^{\pi} |D_n|$. Theo @eq:baire-dirichlet-kernel, $|\varphi_n(f)| \le L_n \lVert f \rVert_\infty$, nên $\lVert \varphi_n \rVert \le L_n$. Với bất đẳng thức ngược lại, $D_n$ đổi dấu tại hữu hạn điểm, là $2n$ nghiệm của nó trong $[-\pi, \pi]$. Cho $g$ là dấu của $D_n$, được sửa thành một hàm liên tục trên các khoảng độ dài $2\eta$ quanh các nghiệm này, nơi nó đi tuyến tính từ $-1$ tới $1$ hoặc ngược lại. Khi đó $g \in V$, vì $D_n$ là hàm chẵn, và $\lVert g \rVert_\infty \le 1$. Vì $|D_n| \le 2n + 1$, ta có $|\varphi_n(g) - L_n| \le \tfrac{1}{2\pi} \cdot 2n \cdot 2\eta \cdot 2(2n + 1)$, đại lượng này dần tới $0$ khi $\eta \to 0$. Vậy $\lVert \varphi_n \rVert \ge L_n$.

Với cận dưới, dùng $\sin \tfrac{t}{2} \le \tfrac{t}{2}$ khi $t \in [0, \pi]$, tính chẵn của $D_n$, và phép đổi biến $u = (n + \tfrac12) t$:
$$ \int_{-\pi}^{\pi} |D_n| = 2 \int_0^\pi \frac{|\sin (n + \frac12) t|}{\sin \frac{t}{2}} \, dt \ge 4 \int_0^\pi \frac{|\sin (n + \frac12) t|}{t} \, dt = 4 \int_0^{(n + \frac12)\pi} \frac{|\sin u|}{u} \, du . $$
Trên $[(k - 1)\pi, k\pi]$, hàm dưới dấu tích phân không nhỏ hơn $|\sin u|/(k\pi)$, và tích phân của hàm này là $2/(k\pi)$. Lấy tổng theo $k = 1, \dots, n$:
$$ \int_{-\pi}^{\pi} |D_n| \ge \frac{8}{\pi} \sum_{k=1}^n \frac1k \ge \frac{8}{\pi} \log(n + 1) , $$
bằng cách so sánh tổng với $\int_1^{n+1} dx/x$. Chia cho $2\pi$.
:::

Các số $L_n$ là các hằng số Lebesgue. Chúng tăng như $\log n$, nên $\sup_n \lVert \varphi_n \rVert = \infty$, và phần 2 của @thm:baire-uniform-boundedness áp dụng được.

::: corollary cor:baire-fourier-divergence (Một chuỗi Fourier phân kỳ)
Các hàm liên tục $f$ với $f(-\pi) = f(\pi)$ mà chuỗi Fourier có các tổng riêng không bị chặn tại $0$ tạo thành một tập phần dư của $V$. Đặc biệt có một hàm liên tục mà chuỗi Fourier phân kỳ tại $0$.
:::

Chứng minh không cho công thức nào cho một hàm như vậy, nhưng nó cho thấy những hàm như vậy là điển hình. Một tập sau về giải tích Fourier sẽ nghiên cứu khi nào chuỗi Fourier hội tụ, và dựng những hàm như vậy bằng tay.

::: check chk:baire-uniform-boundedness
1. Cho $T_n \colon \mathbb{R} \to \mathbb{R}$ là $T_n x = n x$. Họ này có bị chặn tại mỗi điểm không?
2. Trong chứng minh của @thm:baire-uniform-boundedness, vì sao $x_0 + su$ nằm trong hình cầu $B(x_0, r)$?
3. Tính $D_1(t)$ và $L_1 = \tfrac{1}{2\pi} \int_{-\pi}^{\pi} |1 + 2 \cos t| \, dt$.
:::
