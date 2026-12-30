---
title: Định lý portmanteau
source: content/P3-probability-theory/05-weak-convergence/02-wconv-portmanteau.md
source_hash: "f074b3cb"
translator: agent
reviewed_by: ""
---

Hội tụ yếu được định nghĩa thông qua các hàm. Mục này dịch nó thành các phát biểu về tập. Bản dịch này có năm dạng tương đương, được gom vào một định lý có tên là **định lý portmanteau**. Portmanteau là một chiếc vali du lịch, và định lý này chứa nhiều phát biểu trong một. Trước định lý, hai ví dụ cho thấy điều gì có thể sai khi làm việc với tập.

## Hai ví dụ

::: example ex:wconv-shrinking-normal (Một phân phối chuẩn co lại về một điểm)
Cho $\mu_s$ là phân phối chuẩn $N(0, s^2)$. Khi $s \to 0$, $\mu_s \Rightarrow \delta_0$, khối lượng điểm tại $0$: với $f \in C_b(\mathbb{R})$ và $Z$ chuẩn tắc, $\int f \, d\mu_s = \mathbb{E}[f(sZ)] \to f(0)$ theo định lý hội tụ bị trội.

Lấy tập đóng $F = [0, 1]$ và tập mở $G = (0, 1)$. Cả hai đều nhận khối lượng $\mu_s(F) = \mu_s(G) = \Phi(1/s) - \frac12$. Giá trị này là $0.4772$ với $s = 0.5$, và được làm tròn thành $0.5000$ với $s = 0.2$ và $s = 0.08$. Giới hạn gán cho $F$ khối lượng $1$ và cho $G$ khối lượng $0$. Vậy
$$ \lim_{s \to 0} \mu_s(F) = \tfrac12 < 1 = \delta_0(F) , \qquad \lim_{s \to 0} \mu_s(G) = \tfrac12 > 0 = \delta_0(G) . $$
:::

@fig:wconv-portmanteau vẽ các hàm mật độ của $\mu_s$ cùng với hai tập $F$ và $G$.

::: figure fig:wconv-portmanteau {fig=p3-wconv-portmanteau width=1.0 panels=2}
Các mật độ của $N(0, s^2)$ với $s = 0.5$, $0.2$ và $0.08$, bị cắt ở độ cao $2$. Giới hạn $\delta_0$ nằm tại $0$. (a) Tập đóng $F = [0, 1]$, với các đầu mút tô đặc, chứa $0$: khối lượng của nó nhảy lên trong giới hạn. (b) Tập mở $G = (0, 1)$, với các đầu mút rỗng, không chứa $0$: khối lượng của nó tụt xuống trong giới hạn.
:::

::: example ex:wconv-point-masses (Các khối lượng điểm di chuyển)
Cho $x_n \to x$ trong một không gian mêtric. Khi đó $\delta_{x_n} \Rightarrow \delta_x$, vì $\int f \, d\delta_{x_n} = f(x_n) \to f(x)$ với mỗi hàm liên tục bị chặn $f$. Lấy $x_n = 1/n$ và $x = 0$ trên đường thẳng, và tập $A = (0, 1]$. Khi đó $\delta_{1/n}(A) = 1$ với mỗi $n$, nhưng $\delta_0(A) = 0$. Biên của $A$ là $\{0, 1\}$, và giới hạn đặt toàn bộ khối lượng của nó lên biên này.
:::

@fig:wconv-boundary vẽ các khối lượng điểm, tập $A$ và các giá trị $\delta_{1/n}(A)$.

::: figure fig:wconv-boundary {fig=p3-wconv-boundary width=1.0 panels=2}
(a) Các nguyên tử $1/n$ của các phân phối $\delta_{1/n}$, tập $A = (0, 1]$, mở tại $0$, và nguyên tử của giới hạn $\delta_0$ tại điểm biên $0$. (b) Các giá trị $\delta_{1/n}(A) = 1$ (tô đặc), không hội tụ đến $\delta_0(A) = 0$ (nét đứt), và các giá trị $f(1/n)$ của hàm liên tục $f(x) = \max(0, 1 - 2x)$ (rỗng), hội tụ đến $f(0) = 1$.
:::

Trong cả hai ví dụ, rắc rối nằm trên biên của tập. Trên một tập đóng, khối lượng của giới hạn không nhỏ hơn giới hạn của các khối lượng, còn trên một tập mở thì nó không lớn hơn. Những tập mà giới hạn không đặt khối lượng nào lên biên thì hành xử tốt.

::: definition def:wconv-continuity-set (Tập liên tục)
Cho $\mu$ là một phân phối trên một không gian mêtric $S$. Một tập Borel $A \subseteq S$ là một **tập liên tục** của $\mu$ nếu biên $\partial A = \overline{A} \setminus A^\circ$ của nó thỏa mãn $\mu(\partial A) = 0$.
:::

::: lean def:wconv-continuity-set
:::

Với một phân phối trên $\mathbb{R}$ có hàm phân phối $F$, khoảng $(a, b]$ là một tập liên tục đúng khi $F$ liên tục tại $a$ và tại $b$. Với một phân phối có mật độ, mỗi khoảng là một tập liên tục, và mỗi hình cầu trong $\mathbb{R}^d$ cũng vậy đối với một phân phối có mật độ trên $\mathbb{R}^d$.

## Định lý

Một hàm $f : S \to \mathbb{R}$ là *Lipschitz* nếu $|f(x) - f(y)| \le L \, d(x, y)$ với một hằng số $L$ và mọi $x, y$. Với một tập đóng $F$ và $k \ge 1$, hàm
$$ f_k(x) = \max\big(0, \; 1 - k \, d(x, F)\big) $$ {#eq:wconv-fk}
là Lipschitz với $L = k$, nhận giá trị trong $[0, 1]$, bằng $1$ trên $F$ và bằng $0$ tại các điểm cách $F$ một khoảng từ $1/k$ trở lên. Vì $F$ đóng, $d(x, F) > 0$ với $x \notin F$, nên $f_k$ giảm về $\mathbf{1}_F$ khi $k \to \infty$.

::: theorem thm:wconv-portmanteau (Định lý portmanteau)
Cho $\mu_n$ và $\mu$ là các phân phối trên một không gian mêtric $S$. Các khẳng định sau là tương đương.

1. $\mu_n \Rightarrow \mu$.
2. $\int f \, d\mu_n \to \int f \, d\mu$ với mỗi hàm Lipschitz bị chặn $f$.
3. $\limsup_n \mu_n(F) \le \mu(F)$ với mỗi tập đóng $F$.
4. $\liminf_n \mu_n(G) \ge \mu(G)$ với mỗi tập mở $G$.
5. $\mu_n(A) \to \mu(A)$ với mỗi tập liên tục $A$ của $\mu$.
:::

::: proof
(1) ⇒ (2). Một hàm Lipschitz bị chặn thì bị chặn và liên tục.

(2) ⇒ (3). Cho $F$ đóng và $f_k$ như trong @eq:wconv-fk. Vì $\mathbf{1}_F \le f_k$,
$$ \limsup_n \mu_n(F) \le \lim_n \int f_k \, d\mu_n = \int f_k \, d\mu . $$
Khi $k \to \infty$, $\int f_k \, d\mu \to \mu(F)$ theo định lý hội tụ bị trội.

(3) ⇔ (4). Phần bù của một tập mở là tập đóng, và $\mu_n(G) = 1 - \mu_n(G^c)$.

(3) và (4) ⇒ (5). Cho $A$ là một tập liên tục. Khi đó $\mu(\overline{A}) = \mu(A^\circ) = \mu(A)$, vì ba tập này sai khác nhau bởi các tập con của $\partial A$. Vậy
$$ \limsup_n \mu_n(A) \le \limsup_n \mu_n(\overline{A}) \le \mu(\overline{A}) = \mu(A) = \mu(A^\circ) \le \liminf_n \mu_n(A^\circ) \le \liminf_n \mu_n(A) . $$

(5) ⇒ (1). Cho $f \in C_b(S)$. Sau phép đổi $f \mapsto af + b$ với các hằng số $a > 0$ và $b$, ta có thể giả sử $0 < f < 1$. Với $t \in (0, 1)$, tập $\{f > t\}$ là mở và bao đóng của nó nằm trong tập đóng $\{f \ge t\}$, nên $\partial \{f > t\} \subseteq \{f = t\}$. Các tập $\{f = t\}$ với các $t$ khác nhau thì rời nhau, nên có không quá đếm được tập trong số đó có khối lượng dương dưới $\mu$. Với mọi $t$ còn lại, $\{f > t\}$ là một tập liên tục và $\mu_n(f > t) \to \mu(f > t)$. Theo công thức đuôi (@prop:fub-tail-formula),
$$ \int f \, d\mu_n = \int_0^1 \mu_n(f > t) \, dt \to \int_0^1 \mu(f > t) \, dt = \int f \, d\mu , $$
theo định lý hội tụ bị trội trên $[0, 1]$: các hàm dưới dấu tích phân bị chặn bởi $1$ và hội tụ bên ngoài một tập đếm được các giá trị $t$, tập này có độ dài $0$.
:::

::: lean thm:wconv-portmanteau
:::

Trong @ex:wconv-shrinking-normal, các bất đẳng thức (3) và (4) là ngặt với $F = [0, 1]$ và $G = (0, 1)$. Trong @ex:wconv-point-masses, $A = (0, 1]$ không phải là một tập liên tục của $\delta_0$, và (5) không đúng với tập này. Dạng (2) hữu ích trong các chứng minh, vì các hàm Lipschitz dễ ước lượng. Dạng (5) trên đường thẳng, với $A = (-\infty, x]$, là nửa của @prop:wconv-cdf mà ta đã chứng minh trước.

## Nhiều tập liên tục

Trong các chứng minh của chương này, ta cần đủ nhiều tập liên tục. Các hình cầu cung cấp chúng. Cho $x \in S$. Biên của hình cầu mở $B(x, r) = \{y : d(x, y) < r\}$ nằm trong mặt cầu $\{y : d(x, y) = r\}$. Các mặt cầu với các $r$ khác nhau thì rời nhau, nên có không quá đếm được mặt cầu trong số đó có khối lượng dương dưới $\mu$. Vậy với mỗi $x$, hình cầu $B(x, r)$ là một tập liên tục của $\mu$ với mọi $r > 0$ trừ không quá đếm được giá trị. Tương tự, nếu $f$ liên tục thì $\{f > t\}$ là một tập liên tục với mọi $t$ trừ không quá đếm được giá trị, như trong bước cuối của chứng minh.

Các tập liên tục của $\mu$ tạo thành một đại số tập hợp: $\partial(A^c) = \partial A$ và $\partial(A \cup B) \subseteq \partial A \cup \partial B$.

::: example ex:wconv-binomial-interval (Một khoảng dưới các phân phối nhị thức)
Cho $X_n$ là số đếm nhị thức đã chuẩn hóa của @sec:wconv-histograms với $p = 0.3$, và $Z$ chuẩn tắc. Khoảng $[-1, 1]$ là một tập liên tục của phân phối chuẩn, nên $\mathbb{P}(|X_n| \le 1) \to \mathbb{P}(|Z| \le 1) = 0.6827$. Chương trình Go cho $0.7004$, $0.6740$ và $0.6830$ với $n = 10$, $100$ và $1000$. Tập $A$ của @prop:wconv-lattice có biên là $\mathbb{R}$, vì cả $A$ và phần bù của nó đều trù mật, nên nó không phải là một tập liên tục.
:::

::: check chk:wconv-portmanteau
1. Với các phân phối $\mu_s = N(0, s^2)$ của @ex:wconv-shrinking-normal, hãy tìm một tập đóng $F$ với $\lim_s \mu_s(F) = 0$ và $\delta_0(F) = 1$.
2. Những khoảng $(a, b]$ nào là tập liên tục của phân phối Poisson có kỳ vọng $2$?
3. Trong bước (2) ⇒ (3) của chứng minh, vì sao $F$ phải đóng?
:::
