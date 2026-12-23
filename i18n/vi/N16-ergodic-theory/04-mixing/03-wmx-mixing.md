---
title: "Tính trộn"
source: content/N16-ergodic-theory/04-mixing/03-wmx-mixing.md
source_hash: "b8f9aefa"
translator: agent
reviewed_by: ""
---

::: definition def:wmx-mixing (Hệ trộn)
Một hệ là một **hệ trộn** nếu với mọi $A, B \in \mathcal{B}$
$$ \mu(A \cap T^{-n}B) \to \mu(A)\mu(B) \qquad \text{khi } n \to \infty . $$ {#eq:wmx-mixing}
Ta cũng nói rằng $T$ trộn, hoặc trộn mạnh.
:::

Một hệ trộn là ergodic, theo dạng 4 của @prop:wmx-cesaro. Nếu $\mu(A) > 0$, thì @eq:wmx-mixing nói rằng $\mu(T^{-n}B \cap A) / \mu(A) \to \mu(B)$: một đám điểm xuất phát trong $A$ có tỉ lệ $\mu(B)$ nằm trong $B$ sau một thời gian dài, bất kể $A$ là tập nào.

Tính trộn cũng có một dạng tôpô. Cho $X$ là một không gian mêtric compact, cho $T$ liên tục và trộn, và cho mỗi tập mở khác rỗng có độ đo dương. Với các tập mở $V, W$ khác rỗng, $\mu(V \cap T^{-n}W) \to \mu(V)\mu(W) > 0$. Vậy $V$ gặp $T^{-n}W$ với mọi $n$ lớn, và $T$ là [[topologically-mixing|trộn tôpô]].

## Cần thử những tập nào

::: proposition prop:wmx-dense-family (Tính trộn trên một họ trù mật)
Với mỗi hệ, các mệnh đề sau tương đương.

1. Hệ là hệ trộn.
2. Với mọi $f, g \in L^2$ ta có $\langle U^n f, g \rangle \to \int f \, d\mu \int \overline{g} \, d\mu$.
3. Giới hạn ở 2 đúng với mọi $f, g$ trong một họ nào đó có bao tuyến tính trù mật trong $L^2$.
:::

Chứng minh là @exr:wmx-dense-family. Đó là bước từ 3 suy ra 2 của @prop:wmx-cesaro mà không có trung bình. Vậy ta chỉ cần thử các tập trụ, các hình chữ nhật hoặc các sóng. Phép thử tiếp theo dùng mỗi lần một tập.

::: proposition prop:wmx-renyi (Rényi)
Cho $A \in \mathcal{B}$ và $\mu(A \cap T^{-n}A) \to \mu(A)^2$. Khi đó $\mu(C \cap T^{-n}A) \to \mu(C)\mu(A)$ với mỗi $C \in \mathcal{B}$. Vậy một hệ là hệ trộn nếu $\mu(A \cap T^{-n}A) \to \mu(A)^2$ với mỗi $A \in \mathcal{B}$. Ánh xạ không nhất thiết khả nghịch.
:::

::: proof
Đặt $f = 1_A - \mu(A)$. Khi đó $\int f \, d\mu = 0$ và $\langle U^n f, f \rangle = \mu(A \cap T^{-n}A) - \mu(A)^2 \to 0$. Cho $G$ là tập mọi $g \in L^2$ có $\langle U^n f, g \rangle \to 0$. Đó là một không gian tuyến tính. Nó đóng, vì $\lvert \langle U^n f, g \rangle - \langle U^n f, g' \rangle \rvert \le \lVert f \rVert \lVert g - g' \rVert$ với mọi $n$.

Các hằng số thuộc $G$, bởi vì $\int U^n f \, d\mu = 0$. Mỗi $U^j f$ thuộc $G$: toán tử $U$ bảo toàn tích vô hướng, nên $\langle U^n f, U^j f \rangle = \langle U^{n-j} f, f \rangle \to 0$ với $n \ge j$. Cho $H$ là bao tuyến tính đóng của các hằng số và mọi $U^j f$ với $j \ge 0$. Khi đó $H \subseteq G$. Nếu $g$ trực giao với $H$, thì $\langle U^n f, g \rangle = 0$ với mọi $n$, nên $g \in G$. Theo @thm:hilb-decomposition mỗi vectơ là tổng của một vectơ thuộc $H$ và một vectơ thuộc $H^\perp$, nên $G = L^2$. Với $g = 1_C$ đây là điều khẳng định.
:::

## Các phép dịch và các ánh xạ của xuyến

::: theorem thm:wmx-mixing-examples (Tính trộn trong các ví dụ)
1. Một phép dịch Markov của $P$ và $\pi$, một phía hay hai phía, là trộn khi và chỉ khi ma trận $P_S$ của @thm:wmx-markov nguyên thủy. Vậy mỗi phép dịch Bernoulli là trộn.
2. Một ánh xạ của xuyến $Tx = Mx$ với $\det M \ne 0$ là trộn khi và chỉ khi nó ergodic.
3. Không phép tịnh tiến nào của $\mathbb{T}^d$ là trộn.
:::

::: proof
1. Ta có thể giả sử $P_S = P$, như trước. Cho $P^m$ chỉ có các phần tử dương. Trong ma trận chuyển vị của nó, tổng mỗi cột bằng $1$, nên theo @thm:perron-positive các hàng của $P^{mq}$ dần tới $\pi$ khi $q \to \infty$. Khi đó các hàng của $P^{mq+r} = P^r P^{mq}$ dần tới $\pi$ với $r = 0, \dots, m - 1$, bởi vì các hàng của $P^r$ có tổng bằng $1$. Vậy $(P^n)_{ij} \to \pi_j$, và @eq:wmx-markov-correlation cho $\mu([u] \cap \sigma^{-n}[v]) \to \mu[u] \mu[v]$. Trong phép dịch hai phía, các tập $\sigma^s[u]$ và $\sigma^t[v]$ có cùng giới hạn. @lem:wmx-pi-dense và @prop:wmx-dense-family kết thúc nửa này. Ngược lại, cho phép dịch là trộn. Khi đó $\pi_i (P^n)_{ij} = \mu([i] \cap \sigma^{-n}[j]) \to \pi_i \pi_j > 0$ với mỗi cặp trong hữu hạn cặp, nên $P^n$ chỉ có các phần tử dương với $n$ lớn. Trong một phép dịch Bernoulli mọi phần tử của $P_S$ đều dương.
2. Cho $T$ là ergodic và $B = M^{\mathsf T}$. Theo chứng minh của @thm:wmx-toral các điểm $k, Bk, B^2k, \dots$ đều khác nhau với $k \ne 0$. Vậy $\langle U^n e_k, e_l \rangle = \langle e_{B^n k}, e_l \rangle$ là $1$ với nhiều nhất một $n$ và là $0$ với mọi giá trị khác, và nó dần tới $0 = \int e_k \, dm \int \overline{e_l} \, dm$. Với $k = 0$ hai vế bằng nhau. Bây giờ dùng @prop:wmx-dense-family.
3. Với $k \ne 0$ số $\langle U^n e_k, e_k \rangle = e^{2 \pi i n \, k \cdot \alpha}$ có môđun $1$ với mỗi $n$, nhưng $\int e_k \, dm = 0$.
:::

::: example ex:wmx-markov (Sai số của một phép dịch Markov)
Lấy ma trận có các hàng $(0.9, 0.1)$ và $(0.5, 0.5)$ của @ex:mps-markov, với $\pi = (\frac56, \frac16)$. Các trị riêng của nó là $1$ và $0.4$. Ma trận $\Pi$ có cả hai hàng bằng $\pi$ thỏa mãn $P\Pi = \Pi P = \Pi^2 = \Pi$, và $P - \Pi = 0.4 \, (1 - \Pi)$. Vậy $P^n = \Pi + 0.4^n (1 - \Pi)$, và
$$ \mu([0] \cap \sigma^{-n}[0]) = \pi_0 (P^n)_{00} = \tfrac56 \left( \tfrac56 + \tfrac16 \, 0.4^n \right) = \tfrac{25}{36} + \tfrac{5}{36} \, 0.4^n . $$ {#eq:wmx-markov-error}
Sai số là một hằng số nhân với $0.4^n$, tức một đường thẳng có hệ số góc $\log 0.4$ trên thang lôgarit (@fig:wmx-markov-error). Sau $25$ bước nó khoảng $1.6 \cdot 10^{-11}$.
:::

::: figure fig:wmx-markov-error {fig=n16-wmx-markov-error width=0.8}
Sai số $\mu([0] \cap \sigma^{-n}[0]) - \mu[0]^2$ của @ex:wmx-markov trên thang lôgarit. Các chấm được tính từ các lũy thừa của $P$ bằng số dấu phẩy động. Chúng rời khỏi đường thẳng khi sai số xuống tới cỡ sai số làm tròn, gần $10^{-15}$.
:::

::: example ex:wmx-brownian (Các số gia của chuyển động Brown)
Cho $C$ là không gian các quỹ đạo liên tục $w : [0, \infty) \to \mathbb{R}$ với độ đo Wiener $\mathbb{W}$ (@def:brown-wiener-measure), và đặt $(Tw)(t) = w(t + 1) - w(1)$. Theo @thm:brown-invariance quỹ đạo $Tw$ lại là một chuyển động Brown, và nó độc lập với $w$ trên $[0, 1]$. Vậy $T$ bảo toàn $\mathbb{W}$. Các đoạn $\xi_n(s) = w(n + s) - w(n)$ của quỹ đạo, với $0 \le s \le 1$ và $n \ge 0$, độc lập và có cùng phân phối, và $T$ đưa $(\xi_0, \xi_1, \dots)$ tới $(\xi_1, \xi_2, \dots)$. Đây là một phép dịch Bernoulli mà các ký hiệu là các quỹ đạo.

Nó là trộn. Cho $A$ và $B$ chỉ phụ thuộc vào quỹ đạo trên $[0, N]$. Với $n \ge N$ tập $T^{-n}B$ phụ thuộc vào các số gia sau thời điểm $n$, nên nó độc lập với $A$. Các tập loại này, với mọi $N$, tạo thành một π-hệ sinh ra σ-đại số của $C$.
:::

::: check chk:wmx-mixing
1. Cho $\mu(A) = 0$ hoặc $\mu(A) = 1$. Kiểm tra @eq:wmx-mixing cho $A$ này và mỗi $B$.
2. Có khi nào ánh xạ đồng nhất của một hệ là trộn không?
3. Tìm $\mu([0] \cap \sigma^{-n}[1])$ cho phép dịch Markov của @ex:wmx-markov, và giới hạn của nó.
:::
