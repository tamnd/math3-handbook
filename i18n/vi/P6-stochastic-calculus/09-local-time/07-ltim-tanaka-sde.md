---
title: "Trở lại phương trình Tanaka"
source: content/P6-stochastic-calculus/09-local-time/07-ltim-tanaka-sde.md
source_hash: "ba9abfcc"
translator: agent
reviewed_by: ""
---

Chương 6 đã nghiên cứu phương trình Tanaka @eq:wsol-tanaka,
$$ dX_t = \operatorname{sgn}(X_t) \, dB_t , \qquad X_0 = 0 . $$
Theo @prop:wsol-tanaka, phương trình này có một nghiệm yếu và có tính duy nhất theo phân phối, mọi nghiệm $X$ là một chuyển động Brown, và nếu $(X, B)$ là nghiệm thì $(-X, B)$ cũng là nghiệm. Bây giờ thời gian địa phương cho thấy chuyển động dẫn động $B$ xác định được bao nhiêu về $X$: chỉ $\lvert X \rvert$.

::: theorem thm:ltim-no-strong (Phương trình Tanaka và bộ lọc của $B$)
Cho $(X, B)$ là một nghiệm của phương trình Tanaka trên một không gian xác suất có bộ lọc $(\Omega, \mathcal{F}, (\mathcal{F}_t), \mathbb{P})$. Gọi $\mathcal{F}^B_t$ và $\mathcal{G}_t$ là các đầy đủ hóa của $\sigma(B_s : s \le t)$ và $\sigma(\lvert X_s \rvert : s \le t)$. Khi đó:

1. $B_t = \lvert X_t \rvert - L^0_t(X)$ với mọi $t$, hầu chắc chắn;
2. $\mathcal{F}^B_t \subseteq \mathcal{G}_t$ với mọi $t$;
3. với mọi $t > 0$, $X_t$ không $\mathcal{F}^B_t$-đo được.

Vậy không nghiệm nào của phương trình Tanaka, trên bất kỳ không gian nào, thích nghi với bộ lọc đầy đủ hóa của $B$.
:::

::: proof
*Phần 1.* Vì $\operatorname{sgn}(x)^2 = 1$ với mọi $x$, tính kết hợp của tích phân (@eq:itoi-associativity) cho
$$ B_t = \int_0^t \operatorname{sgn}(X_s)^2 \, dB_s = \int_0^t \operatorname{sgn}(X_s) \, dX_s . $$
Công thức Tanaka @eq:ltim-tanaka cho $X$ tại $a = 0$ là $\lvert X_t \rvert = \int_0^t \operatorname{sgn}(X_s) \, dX_s + L^0_t(X) = B_t + L^0_t(X)$.

*Phần 2.* Theo @prop:wsol-tanaka, $X$ là một martingale địa phương liên tục có $\langle X \rangle_t = t$, nên nó là một chuyển động Brown đối với $(\mathcal{F}_t)$ theo @thm:bdg-levy. Theo @thm:ltim-trotter, hầu chắc chắn
$$ L^0_t(X) = \lim_{k \to \infty} \frac{k}{2} \int_0^t \mathbf{1}\{\lvert X_s \rvert < 1/k\} \, ds . $$
Mỗi tích phân ở vế phải là một hàm đo được của quỹ đạo $(\lvert X_s \rvert)_{s \le t}$, nên $L^0_t(X)$ là $\mathcal{G}_t$-đo được, và $B_t = \lvert X_t \rvert - L^0_t(X)$ cũng vậy. Điều này cũng đúng cho mỗi $B_s$ với $s \le t$, vì $\mathcal{G}_s \subseteq \mathcal{G}_t$.

*Phần 3.* Cố định $t > 0$, và lấy $A \in \sigma(\lvert X_s \rvert : s \le t)$. Theo định nghĩa của σ-đại số này, $\mathbf{1}_A = h((\lvert X_s \rvert)_{s \le t})$, trong đó $h$ là hàm chỉ thị của một tập quỹ đạo đo được. Quá trình $-X$ cũng là một chuyển động Brown, nên $(X_t, (\lvert X_s \rvert)_{s \le t})$ và $(-X_t, (\lvert X_s \rvert)_{s \le t})$ có cùng phân phối, và
$$ \mathbb{E}[X_t \mathbf{1}_A] = \mathbb{E}[-X_t \mathbf{1}_A] , \quad \text{nên} \quad \mathbb{E}[X_t \mathbf{1}_A] = 0 . $$
Điều này mở rộng được cho $A \in \mathcal{G}_t$, vì tập này chỉ sai khác với một tập thuộc σ-đại số trên ở một tập có độ đo không. Vậy $\mathbb{E}[X_t \mid \mathcal{G}_t] = 0$. Nếu $X_t$ là $\mathcal{F}^B_t$-đo được thì nó sẽ $\mathcal{G}_t$-đo được theo phần 2, và khi đó $X_t = \mathbb{E}[X_t \mid \mathcal{G}_t] = 0$ hầu chắc chắn. Điều này sai, vì $X_t$ có phân phối $N(0, t)$.
:::

Phần 1 đúng với mọi nghiệm, nên cặp $(-X, B)$ cho cùng $B$ từ cùng $\lvert X \rvert$: chuyển động dẫn động không thể phân biệt $X$ với $-X$. @fig:ltim-tanaka-sde cho thấy điều này trên một quỹ đạo. Thật ra hai bộ lọc bằng nhau: áp dụng bổ đề Skorokhod vào phần 1, ta được $\lvert X_t \rvert = B_t + \max_{s \le t} (-B_s)$, nên $\mathcal{G}_t \subseteq \mathcal{F}^B_t$ (@exr:ltim-filtration). Dấu của $X$ trên mỗi chuyến đi rời khỏi $0$ là phần ngẫu nhiên mà $B$ không chứa. Mục 6.8 đã báo trước lập luận này.

::: figure fig:ltim-tanaka-sde {fig=p6-ltim-tanaka-sde width=0.95 panels=2}
(a) Một nghiệm $X$ của phương trình Tanaka trên $[0, 1]$ (nét liền) và nghiệm $-X$ (nét đứt), với $n = 2^{14}$ bước. (b) Các thành phần trong phần 1 của @thm:ltim-no-strong: $\lvert X \rvert$ (nét liền), $L^0(X)$ (nét đứt) và $B = \lvert X \rvert - L^0(X)$ (nét chấm). Cả hai đường của (a) đều cho $B$ này, trên lưới thì sai khác một hằng số $2X_{1/n}$ do bước đầu tiên. Tại $t = 1$, $L^0_1(X) = 0.871$.
:::

::: check chk:ltim-tanaka-sde
1. Phần 1 của @thm:ltim-no-strong dùng $\operatorname{sgn}(x)^2 = 1$. Phần 1 có thay đổi không nếu $\operatorname{sgn}(0)$ bằng $0$?
2. $B$ có phải là một chuyển động Brown đối với bộ lọc $(\mathcal{G}_t)$ không?
:::
