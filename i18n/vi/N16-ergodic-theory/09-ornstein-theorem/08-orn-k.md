---
title: "Các tự đẳng cấu Kolmogorov"
source: content/N16-ergodic-theory/09-ornstein-theorem/08-orn-k.md
source_hash: "3e331d73"
translator: agent
reviewed_by: ""
---

Trong một phép dịch Bernoulli, các ký hiệu từ thời điểm $n$ trở đi hầu như không biết gì về một biến cố cố định, nếu $n$ lớn. Tính chất này xác định một lớp nằm giữa các phép dịch Bernoulli và các hệ trộn.

::: definition def:orn-k (Tự đẳng cấu Kolmogorov)
Một hệ khả nghịch $(X, \mathcal{B}, \mu, T)$ là một **tự đẳng cấu Kolmogorov**, hay K-tự đẳng cấu, nếu có một σ-đại số $\mathcal{K} \subseteq \mathcal{B}$ với ba tính chất.

1. Ta có $T^{-1}\mathcal{K} \subseteq \mathcal{K}$.
2. Các σ-đại số $T^n\mathcal{K}$ với $n \ge 0$ cùng nhau sinh ra $\mathcal{B}$, sai khác các tập có độ đo không.
3. Mỗi tập trong $\bigcap_{n \ge 0} T^{-n}\mathcal{K}$ có độ đo $0$ hoặc $1$.
:::

Với một phép dịch hai phía, mô hình là $\mathcal{K} = \sigma(x_0, x_1, x_2, \dots)$. Vì $(\sigma x)_i = x_{i+1}$, ta có $\sigma^{-n}\mathcal{K} = \sigma(x_n, x_{n+1}, \dots)$ và $\sigma^n\mathcal{K} = \sigma(x_{-n}, x_{-n+1}, \dots)$. Vậy các tính chất 1 và 2 đúng. Trong Chương 8, $\sigma^{-1}\mathcal{K}$ là quá khứ $\xi_1^\infty$ của phân hoạch theo $x_0$. Tính chất thứ ba nói rằng đầu xa của dãy không quyết định điều gì (@fig:orn-k).

::: figure fig:orn-k {fig=n16-orn-k width=0.95}
Các σ-đại số $\sigma^n\mathcal{K}$ của một phép dịch hai phía. Một thanh phủ các vị trí có ký hiệu mà σ-đại số biết. Khi $n$ giảm, thanh dời sang phải.
:::

::: theorem thm:orn-k-mixing (Bernoulli, Kolmogorov, trộn)
1. Mỗi phép dịch Bernoulli hai phía là một K-tự đẳng cấu.
2. Mỗi K-tự đẳng cấu đều trộn.
:::

::: proof
*Phần 1.* Với $\mathcal{K} = \sigma(x_0, x_1, \dots)$, giao trong tính chất 3 là σ-đại số đuôi của các ký hiệu độc lập $x_0, x_1, \dots$. Theo @thm:indep-kolmogorov-01 nó chỉ có các tập có độ đo $0$ hoặc $1$.

*Phần 2.* Đặt $\mathcal{G}_j = T^{-j}\mathcal{K}$ với $j \ge 0$. Các σ-đại số này giảm, và theo tính chất 3 giao của chúng là tầm thường. Cho $A \in \mathcal{B}$. Các hàm $\mathbb{E}[1_A \mid \mathcal{G}_j]$ tạo thành một [[backward-martingale|martingale ngược]]. Theo @thm:mconv-backward chúng hội tụ trong $L^1$ tới $\mu(A)$.

Trước hết cho $B \in T^m\mathcal{K}$ với một $m \ge 0$ nào đó. Với $n \ge m$ tập $T^{-n}B$ nằm trong $\mathcal{G}_{n-m}$, nên
$$ \lvert \mu(A \cap T^{-n}B) - \mu(A)\mu(B) \rvert = \Big\lvert \int_{T^{-n}B} \big( \mathbb{E}[1_A \mid \mathcal{G}_{n-m}] - \mu(A) \big) d\mu \Big\rvert \le \lVert \mathbb{E}[1_A \mid \mathcal{G}_{n-m}] - \mu(A) \rVert_1 . $$ {#eq:orn-k-bound}
Số này dần tới $0$. Bây giờ cho $B \in \mathcal{B}$ là một tập bất kỳ và $\varepsilon > 0$. Các σ-đại số $T^m\mathcal{K}$ tăng theo $m$. Vậy theo @lem:indep-approximation có $m$ và $B' \in T^m\mathcal{K}$ với $\mu(B \mathbin{\triangle} B') < \varepsilon$. Nếu ta thay $B$ bằng $B'$, mỗi số hạng trong hai số hạng ở vế trái thay đổi ít hơn $\varepsilon$. Vậy giới hạn trên của vế trái không quá $2\varepsilon$.
:::

Cận trong @eq:orn-k-bound là như nhau với mọi $B \in T^m\mathcal{K}$. Tính trộn chỉ nói về từng $B$ một.

## Phần không có entropy

::: definition def:orn-pinsker (Đại số Pinsker)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ khả nghịch. **Đại số Pinsker** của nó là họ $\mathcal{P}(T)$ gồm các tập $B \in \mathcal{B}$ với $h_\mu(T, \{ B, B^c \}) = 0$.
:::

::: proposition prop:orn-pinsker (Một σ-đại số bất biến)
Họ $\mathcal{P}(T)$ là một σ-đại số chứa các tập có độ đo không, và $T^{-1}\mathcal{P}(T) = \mathcal{P}(T)$.
:::

::: proof
Định nghĩa cho các tập có độ đo không và các phần bù. Cho $B_1, \dots, B_n \in \mathcal{P}(T)$, và gọi $\eta$ là phân hoạch mịn chung của các phân hoạch $\{ B_i, B_i^c \}$. Áp dụng @eq:kse-subadditive cho các khối có mỗi độ dài, ta được $h_\mu(T, \eta) \le \sum_i h_\mu(T, \{ B_i, B_i^c \}) = 0$. Phân hoạch theo $B_1 \cup \dots \cup B_n$ thô hơn $\eta$, nên entropy của nó cũng bằng $0$.

Bây giờ đặt $B = \bigcup_{i \ge 1} B_i$ và $D_n = B_1 \cup \dots \cup B_n$. Theo phần 3 của @prop:kse-rate, phân hoạch theo $B$ có entropy không quá $0 + H(\{ B, B^c \} \mid \{ D_n, D_n^c \})$. Số này là một hàm liên tục của các độ đo của $B \cap D_n$, $B \setminus D_n$ và $B^c$. Khi $n \to \infty$ nó dần tới giá trị của nó với $D_n = B$, và giá trị đó là $0$. Với khẳng định cuối, $T$ và $T^{-1}$ bảo toàn $\mu$, nên $B$, $T^{-1}B$ và $TB$ cho các phân hoạch có cùng $h_\mu(T, \cdot)$.
:::

Với một K-tự đẳng cấu, σ-đại số này là tầm thường, và điều ngược lại cũng đúng. Ta phát biểu điều này không chứng minh.

::: theorem thm:orn-rokhlin-sinai (Rokhlin và Sinai, phát biểu không chứng minh)
Cho $T$ là một hệ khả nghịch trên một không gian chuẩn. Khi đó $T$ là một K-tự đẳng cấu khi và chỉ khi $\mathcal{P}(T)$ chỉ có các tập có độ đo $0$ hoặc $1$. Nói cách khác, $h_\mu(T, \xi) > 0$ với mỗi phân hoạch hữu hạn $\xi$ có $H(\xi) > 0$ [@rokhlinsinai1961].
:::

## Những hệ nào là Bernoulli?

Ta phát biểu các kết quả sau đây không chứng minh.

- Mỗi phép dịch Markov hai phía, trộn, có hữu hạn trạng thái đều đẳng cấu với một phép dịch Bernoulli (Friedman và Ornstein [@friedmanornstein1970]).
- Mỗi tự đẳng cấu ergodic của xuyến $\mathbb{T}^d$ đều đẳng cấu với một phép dịch Bernoulli (Katznelson [@katznelson1971]). Vậy ánh xạ con mèo và phép dịch của một phân phối bất kỳ có entropy $\log \frac{3 + \sqrt 5}{2}$ là cùng một hệ.
- Hai phép dịch Bernoulli có hữu hạn ký hiệu và có cùng entropy luôn có một đẳng cấu là finitary theo cả hai chiều (Keane và Smorodinsky [@keanesmorodinsky1979]). Trong @exr:orn-finitary ta định nghĩa từ này.
- Một K-tự đẳng cấu không nhất thiết là Bernoulli. Lấy một đồng xu cân đối $x$ và một đồng xu cân đối $z$ độc lập với nó, trong đó $z$ nhận giá trị là các dấu. Đặt $R(z, x) = (\sigma z, \sigma^{z_0}x)$. Vậy một người đi bộ với các bước $z_i$ đọc khung cảnh $x$. Tích lệch này là một K-tự đẳng cấu [@denhollandersteif2006, Theorem 2.1] và không đẳng cấu với một phép dịch Bernoulli nào (Kalikow [@kalikow1982]).

Các lớp này được vẽ trong @fig:orn-hierarchy, với một hệ trong mỗi khoảng hở.

::: figure fig:orn-hierarchy {fig=n16-orn-hierarchy width=0.95}
Các lớp hệ khả nghịch, mỗi lớp nằm trong lớp tiếp theo. Bên ngoài hộp trong cùng, hệ ở bên phải nằm trong lớp của nó nhưng không nằm trong lớp nhỏ hơn.
:::

Trong hình này, phép quay không trộn yếu theo @thm:wmx-eigenfunctions, và phép biến đổi Chacon không trộn theo @thm:wmx-chacon. Hãy xét ánh xạ thời gian một của dòng horocycle trên một mặt compact có độ cong âm không đổi. Ánh xạ này trộn [@marcus1978] và có entropy $0$ [@paternain2006, Section 1]. Vậy theo @thm:orn-rokhlin-sinai nó không là một K-tự đẳng cấu.

::: check chk:orn-k
1. Một phép quay vô tỉ có là một K-tự đẳng cấu không?
2. Cho $T$ là tích của một phép dịch Bernoulli và một phép quay vô tỉ. Hãy nêu một tập trong $\mathcal{P}(T)$ có độ đo $\frac12$.
3. Cho $\mathcal{B}$ có một tập có độ đo $\frac12$. Với $\mathcal{K} = \mathcal{B}$, tính chất nào trong ba tính chất không đúng?
:::
