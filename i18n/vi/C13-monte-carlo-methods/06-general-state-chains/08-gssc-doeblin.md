---
title: "Định lý Doeblin"
source: content/C13-monte-carlo-methods/06-general-state-chains/08-gssc-doeblin.md
source_hash: "2334254a"
translator: agent
reviewed_by: ""
---

Định lý ergodic kiểm soát các trung bình dọc theo một quỹ đạo. Nó không nói gì về chính phân phối của $X_n$. Khi điều kiện chặn dưới đúng trên toàn bộ không gian, các đồng xu của @sec:gssc-splitting cho ta nhiều hơn hẳn: phân phối của $X_n$ hội tụ tới $\pi$ với tốc độ cấp số nhân, từ mọi điểm xuất phát, với một hằng số tường minh.

::: definition def:gssc-doeblin-condition (Điều kiện Doeblin) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Một hạch Markov $P$ trên $(E, \mathcal{E})$ thỏa mãn **điều kiện Doeblin** nếu tồn tại $m \ge 1$, $\varepsilon \in (0, 1]$ và một xác suất $\nu$ với
$$ P^m(x, B) \ge \varepsilon \, \nu(B) \quad \text{với mọi } x \in E \text{ và } B \in \mathcal{E} . $$ {#eq:gssc-doeblin}
:::

Như vậy toàn bộ không gian là một tập nhỏ. Xích AR(1) không thỏa mãn điều kiện này. Lấy $a$ với $\nu([-a, a]) > 0$; với mỗi $m$ cố định, $P^m(x, [-a, a]) \to 0$ khi $|x| \to \infty$ (@exr:gssc-ar1-two-step).

Trên một không gian tổng quát, ta lấy cận trên đúng theo $B \in \mathcal{E}$ trong @def:total-variation: $d_{TV}(\mu, \mu') = \sup_{B \in \mathcal{E}} |\mu(B) - \mu'(B)|$. Ta cần hai sự kiện. Thứ nhất, cho $(X, X')$ là các phần tử ngẫu nhiên của $E$ với các phân phối $\mu$ và $\mu'$, và cho $X = X'$ trên một biến cố $G$. Chứng minh của @lem:coupling-inequality, với $G^c$ thay cho $\{X \ne X'\}$, cho
$$ d_{TV}(\mu, \mu') \le \mathbb{P}(G^c) . $$ {#eq:gssc-coupling}
Thứ hai, với $h$ đo được có $0 \le h \le 1$, viết $h = \int_0^1 \mathbf{1}_{\{h > t\}} \, dt$. Theo định lý Fubini, $\mu(h) - \mu'(h) = \int_0^1 (\mu - \mu')(\{h > t\}) \, dt$, nên
$$ |\mu(h) - \mu'(h)| \le d_{TV}(\mu, \mu') . $$ {#eq:gssc-tv-functions}

::: theorem thm:gssc-doeblin (Định lý Doeblin) {lean="none: Mathlib has no convergence theorem for Markov kernels"}
Cho $P$ thỏa mãn @eq:gssc-doeblin. Khi đó $P$ có một xác suất bất biến duy nhất $\pi$, và với mọi phân phối $\mu$ trên $E$ và mọi $n \ge 0$,
$$ d_{TV}(\mu P^n, \pi) \le (1 - \varepsilon)^{\lfloor n/m \rfloor} . $$ {#eq:gssc-doeblin-rate}
:::

::: proof
*Bước 1: trường hợp $m = 1$ và hai điểm xuất phát.* Nếu @eq:gssc-doeblin đúng với $\varepsilon$, thì nó đúng với mỗi $\varepsilon' \in (0, \varepsilon)$, và cận với mọi $\varepsilon'$ như vậy cho cận với $\varepsilon$. Vậy cho $\varepsilon < 1$, và cho $R$ là hạch phần dư của @sec:gssc-splitting với $C = E$, sao cho $P(x, \cdot) = \varepsilon \nu + (1 - \varepsilon) R(x, \cdot)$ với mọi $x$. Trên $\bar{E} = E \times E \times \{0, 1\}$, định nghĩa hạch $K$ như sau. Từ $(x, x', 0)$: với xác suất $\varepsilon$, rút $z$ từ $\nu$ và chuyển tới $(z, z, 1)$; với xác suất $1 - \varepsilon$, rút $z$ từ $R(x, \cdot)$ và $z'$ từ $R(x', \cdot)$ một cách độc lập, và chuyển tới $(z, z', 0)$. Từ $(x, x', 1)$: rút $z$ từ $P(x, \cdot)$ và chuyển tới $(z, z, 1)$. Với một hình chữ nhật $B = A \times A' \times \{d\}$, ánh xạ $\bar{x} \mapsto K(\bar{x}, B)$ là một tổng các tích của các ánh xạ đo được. Các tập $B$ làm cho ánh xạ này đo được tạo thành một λ-hệ, nên $K$ là một hạch Markov. Theo @thm:mkv-ionescu-tulcea, tồn tại một xích $(X_n, X'_n, D_n)$ với hạch $K$ và phân phối ban đầu $\mu \otimes \mu' \otimes \delta_0$.

Cờ $D_n$ trở thành $1$ chỉ với một bước chuyển tới một điểm $(z, z, 1)$, và sau đó nó giữ giá trị $1$ với các tọa độ bằng nhau. Vậy $X_n = X'_n$ trên $\{D_n = 1\}$. Với một $h$ đo được bị chặn trên $E$, trung bình của $h(z)$ dưới $K((x, x', 0), \cdot)$ là $\varepsilon \nu(h) + (1 - \varepsilon) Rh(x) = Ph(x)$, và dưới $K((x, x, 1), \cdot)$ nó là $Ph(x)$. Do đó $\mathbb{E}[h(X_{n+1}) \mid \bar{\mathcal{F}}_n] = Ph(X_n)$, và phép quy nạp trong chứng minh Phần 1 của @thm:gssc-nummelin-split chỉ ra rằng $(X_n)$ là một $P$-xích xuất phát từ $\mu$. Nhờ tính đối xứng, và vì $X_n = X'_n$ trên $\{D_n = 1\}$, $(X'_n)$ là một $P$-xích xuất phát từ $\mu'$. Từ một điểm có cờ $0$, cờ giữ giá trị $0$ với xác suất $1 - \varepsilon$, nên $\mathbb{P}(D_n = 0) = (1 - \varepsilon)^n$. Bây giờ @eq:gssc-coupling với $G = \{D_n = 1\}$ cho
$$ d_{TV}(\mu P^n, \mu' P^n) \le (1 - \varepsilon)^n . $$ {#eq:gssc-two-starts}

*Bước 2: $m$ tổng quát.* Hạch $P^m$ thỏa mãn trường hợp $m = 1$. Viết $n = km + r$ với $k = \lfloor n/m \rfloor$ và $0 \le r < m$. Áp dụng @eq:gssc-two-starts cho $P^m$ và $k$ bước với các phân phối $\mu P^r$ và $\mu' P^r$:
$$ d_{TV}(\mu P^n, \mu' P^n) \le (1 - \varepsilon)^{\lfloor n/m \rfloor} \quad \text{với mọi phân phối } \mu, \mu' . $$ {#eq:gssc-two-starts-m}

*Bước 3: giới hạn.* Cố định một phân phối $\mu$ và cho $\delta_n = (1 - \varepsilon)^{\lfloor n/m \rfloor}$. Với $\mu' = \mu P^j$, @eq:gssc-two-starts-m cho $|\mu P^n(B) - \mu P^{n+j}(B)| \le \delta_n$ với mọi $j$ và $B$. Vậy $\pi(B) = \lim_n \mu P^n(B)$ tồn tại, và $|\mu P^n(B) - \pi(B)| \le \delta_n$ với mọi $B$. Hàm tập $\pi$ cộng tính hữu hạn với $\pi(E) = 1$. Với $B_1, B_2, \ldots$ rời nhau có hợp là $B$, cho $U_k = \bigcup_{i > k} B_i$. Khi đó $0 \le \pi(U_k) \le \mu P^n(U_k) + \delta_n$ với mỗi $n$. Chọn $n$ với $\delta_n$ nhỏ, rồi chọn $k$ lớn: $\mu P^n(U_k) \to 0$ vì $\mu P^n$ là một độ đo. Vậy $\pi(B) = \sum_i \pi(B_i)$, và $\pi$ là một xác suất với $d_{TV}(\mu P^n, \pi) \le \delta_n$.

*Bước 4: tính bất biến và tính duy nhất.* Với $B \in \mathcal{E}$, hàm $h = P(\cdot, B)$ lấy giá trị trong $[0, 1]$. Theo @eq:gssc-tv-functions, $|\pi P(B) - \mu P^{n+1}(B)| = |\pi(h) - \mu P^n(h)| \le \delta_n$. Cho $n \to \infty$: $\pi P(B) = \pi(B)$. Nếu $\pi'$ là một xác suất bất biến khác, thì $d_{TV}(\pi', \pi) = d_{TV}(\pi' P^n, \pi P^n) \le \delta_n \to 0$ theo @eq:gssc-two-starts-m. Cuối cùng, với mọi $\mu$, $d_{TV}(\mu P^n, \pi) = d_{TV}(\mu P^n, \pi P^n) \le \delta_n$.
:::

Hằng số này không phụ thuộc vào điểm xuất phát: phép ghép cặp bỏ qua vị trí của hai bản sao, và chờ một đồng xu. Thời điểm gặp nhau $T = \min\{n : D_n = 1\}$ có phân phối hình học, $\mathbb{P}(T > n) = (1 - \varepsilon)^n$. Một $\varepsilon$ nhỏ cho một cận yếu, và trên một không gian lớn, $\varepsilon$ tốt nhất thường rất nhỏ. Chương 8 quay lại các cận như vậy cho các bộ lấy mẫu của Chương 7.

## Một xích trên đoạn đơn vị

Cho $E = [0, 1]$ và
$$ P(x, dy) = \frac{1 + xy}{1 + x/2} \, dy , \qquad x, y \in [0, 1] . $$
Mật độ $p(x, y)$ dương và có tích phân bằng $1$ theo $y$. Với $y$ cố định, đạo hàm của nó theo $x$ là $(y - \frac12)/(1 + x/2)^2$. Vậy cận dưới đúng của nó theo $x$ là $p(1, y) = \frac23 (1 + y)$ với $y < \frac12$ và $p(0, y) = 1$ với $y \ge \frac12$. Gọi cận dưới đúng này là $g$. Tích phân của nó là
$$ \varepsilon = \int_0^{1/2} \tfrac23 (1 + y) \, dy + \tfrac12 = \tfrac{5}{12} + \tfrac{6}{12} = \tfrac{11}{12} , $$
và @eq:gssc-doeblin đúng với $m = 1$ và $\nu = g/\varepsilon$. Mật độ $\pi(y) = (4 + 2y)/5$ là bất biến: $\pi(x) p(x, y) = \frac45 (1 + xy)$, và tích phân của nó theo $x$ là $\frac45 (1 + y/2) = \pi(y)$. @thm:gssc-doeblin cho $d_{TV}(P^n(x, \cdot), \pi) \le 12^{-n}$ với mọi $x$.

Ở đây khoảng cách có thể được tính chính xác. Với các phân phối có mật độ $p$ và $q$, $d_{TV} = \int (p - q)^+ \, dy$, và cận trên đúng đạt được tại $B = \{p > q\}$. Mật độ của $\mu P$ là $A + By$ với $A = \int \mu(dx)/(1 + x/2)$ và $B = \int x \, \mu(dx)/(1 + x/2)$. Vậy mật độ của $P^n(x, \cdot)$ tuyến tính theo $y$, và các hệ số biến đổi theo một ma trận đối xứng $2 \times 2$ có các giá trị riêng $1$ và $\lambda_2 = 10 \log(3/2) - 4 = 0.05465$. Hiệu $p_n - \pi$ là tuyến tính với tích phân bằng $0$, và nó nằm theo vectơ riêng thứ hai. Do đó $d_{TV}(P^n(x, \cdot), \pi) = \lambda_2^{n-1} \, d_{TV}(P(x, \cdot), \pi)$, với $d_{TV}(P(0, \cdot), \pi) = \frac{1}{20}$ và $d_{TV}(P(1, \cdot), \pi) = \frac{1}{30}$. Chương trình cho:

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|
| $d_{TV}(P^n(0, \cdot), \pi)$ | $0.05$ | $2.733 \cdot 10^{-3}$ | $1.493 \cdot 10^{-4}$ | $8.161 \cdot 10^{-6}$ | $4.460 \cdot 10^{-7}$ |
| cận $12^{-n}$ | $0.0833$ | $6.944 \cdot 10^{-3}$ | $5.787 \cdot 10^{-4}$ | $4.823 \cdot 10^{-5}$ | $4.019 \cdot 10^{-6}$ |

Tốc độ thật $0.05465$ tốt hơn tốc độ $1/12 = 0.0833$ của cận. Cận cho hai điểm xuất phát là chặt tại $n = 1$: các mật độ của $P(0, \cdot)$ và $P(1, \cdot)$ là $1$ và $(1 + y)/(3/2)$, nên $d_{TV}(P(0, \cdot), P(1, \cdot)) = \int_0^{1/2} \frac{1/2 - y}{3/2} \, dy = 1/12 = 1 - \varepsilon$. @fig:gssc-doeblin cho thấy một cặp được ghép và hai tốc độ.

::: figure fig:gssc-doeblin {fig=c13-gssc-doeblin width=0.95}
(a) Hai bản sao của xích trên $[0, 1]$ xuất phát từ $0$ và từ $1$, được vẽ với điều kiện ba đồng xu đầu tiên ra mặt sấp, một biến cố có xác suất $12^{-3}$. Cho đến thời điểm $3$, mỗi bản sao di chuyển theo hạch phần dư của riêng nó. Đồng xu thứ tư ra mặt ngửa, nên tại thời điểm $4$, cả hai bản sao nhận cùng một lần rút từ $\nu$, và sau đó chúng di chuyển cùng nhau. (b) Giá trị chính xác của $d_{TV}(P^n(0, \cdot), \pi)$ và cận $12^{-n}$, trên thang logarit.
:::

::: check chk:gssc-doeblin

1. Bước nào của chứng minh @thm:gssc-doeblin không đúng cho xích AR(1)?
2. Cho $P(x, \cdot) = \nu$ với mọi $x$. $\varepsilon$, $\pi$, và $d_{TV}(\mu P^n, \pi)$ với $n \ge 1$ bằng bao nhiêu?
3. Vì sao chứng minh dùng cờ $D_n$ thay cho biến cố $\{X_n = X'_n\}$?
:::
