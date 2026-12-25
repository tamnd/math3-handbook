---
title: Bóng, hộp và hình lập phương
source: content/D4-probabilistic-method/07-exposure-martingales/04-expo-applications.md
source_hash: "3d511d96"
translator: agent
reviewed_by: ""
---

Bất đẳng thức hiệu bị chặn cần các tọa độ độc lập và một hàm thay đổi ít khi một tọa độ thay đổi. Mục này áp dụng nó cho ba hàm như vậy.

## Hộp rỗng

Ta ném $m$ quả bóng vào $n$ cái hộp, mỗi quả rơi đều và độc lập với các quả khác, và gọi $Z$ là số hộp rỗng. Trong P3 ta đã thấy rằng di chuyển một quả bóng làm $Z$ thay đổi không quá 1. Vậy @thm:expo-bounded-differences, với hộp của $m$ quả bóng làm tọa độ và $c_k = 1$, cho $\mathbb{P}(Z - \mathbb{E}Z \ge s) \le e^{-2s^2/m}$. Với $m = n = 100$ ta có $\mathbb{E}Z = 36.6032$, và với $s = 10$ cận này là $e^{-2} \approx 0.135$, so với $e^{-1/2} \approx 0.607$ trong P3. Các mẫu của P3 cho khoảng $0.0008$. Thang đo của cận vẫn sai, vì độ lệch chuẩn của $Z$ vào khoảng 3.1 chứ không phải 10.

## Số độc lập

Số độc lập $\alpha(G)$ là cỡ lớn nhất của một tập độc lập của $G$ (D1, @def:col-clique-independent).

::: proposition prop:expo-independence (Số độc lập gần trung bình của nó) {lean="none: rests on cor:expo-graph-lipschitz"}
Cho $G = G(n, p)$ với $n \ge 2$ và $0 \le p \le 1$. Với mỗi $\lambda > 0$,
$$ \mathbb{P}\big( |\alpha(G) - \mathbb{E}\alpha(G)| \ge \lambda \sqrt{n - 1} \big) \le 2 e^{-2\lambda^2} . $$
:::

::: proof
Hàm $\alpha$ là Lipschitz theo đỉnh. Thật vậy, cho $H$ và $H'$ trùng nhau trên mọi cặp không chứa $v$, và cho $I$ là một tập độc lập của $H$ có cỡ $\alpha(H)$. Khi đó $I \setminus \{v\}$ độc lập trong $H'$, nên $\alpha(H') \ge \alpha(H) - 1$, và theo tính đối xứng $|\alpha(H) - \alpha(H')| \le 1$. Phần 2 của @cor:expo-graph-lipschitz chặn mỗi đuôi bởi $e^{-2\lambda^2}$, và ta cộng hai đuôi lại.
:::

@fig:expo-independence cho thấy mệnh đề yếu đến mức nào khi $p = 1/2$. Phần bù của $G(n, 1/2)$ lại là $G(n, 1/2)$, nên $\alpha(G)$ có cùng phân phối với số clique. Theo @thm:smm-clique-two-point của Chương 3, whp nó nhận một trong hai giá trị với mọi $n$ đủ lớn. Mệnh đề cho một cửa sổ cỡ $\sqrt{n}$ cho một đại lượng cỡ $2\log_2 n$. Giá trị của nó nằm ở chỗ nó đúng với mọi $p$.

::: figure fig:expo-independence {fig=d4-expo-independence width=1}
Phân phối của số độc lập $\alpha$ của $G(100, 1/2)$ từ 400 mẫu (hạt giống 9): có 2, 306, 89 và 3 đồ thị với $\alpha = 8, 9, 10, 11$, và trung bình mẫu là $\bar{\alpha} = 9.2325$. Dấu ngoặc có nửa độ rộng $\lambda \sqrt{99} = 12.18$ với $\lambda = 1.2239$, đặt tâm tại trung bình mẫu. Ngoài cùng cửa sổ đó quanh $\mathbb{E}\alpha$, mệnh đề cho phép xác suất không quá 0.1.
:::

## Các tập lớn trong hình lập phương

Phương pháp này áp dụng được cho mọi tích hữu hạn của các không gian xác suất. Cho $\Omega = \Omega_1 \times \cdots \times \Omega_N$ với các tập hữu hạn $\Omega_k$, và cho $\xi = (\xi_1, \dots, \xi_N)$ có các tọa độ độc lập. Phân phối của nó là [[product-measure|độ đo tích]] của các phân phối của $\xi_k$ (N6, @def:fub-product-measure). Khoảng cách Hamming $d_H(x, y)$ là số tọa độ mà tại đó $x$ và $y$ khác nhau (N3, @def:ms-hamming-distance). Với một tập khác rỗng $A \subseteq \Omega$, đặt $d_H(x, A) = \min_{y \in A} d_H(x, y)$.

::: theorem thm:expo-cube (Phần lớn các điểm ở gần một tập lớn) {lean="none: rests on thm:expo-bounded-differences"}
Cho $\Omega$ và $\xi$ như trên, cho $0 < \varepsilon < 1$, và cho $A \subseteq \Omega$ với $\mathbb{P}(\xi \in A) \ge \varepsilon$. Khi đó
$$ \mathbb{P}\Big( d_H(\xi, A) \ge \sqrt{2 N \ln(1/\varepsilon)} \Big) \le \varepsilon . $$
Đặc biệt, nếu $A \subseteq \{0, 1\}^n$ có ít nhất $\varepsilon 2^n$ điểm thì có ít nhất $(1 - \varepsilon) 2^n$ điểm $x$ của hình lập phương thỏa $d_H(x, A) < \sqrt{2 n \ln(1/\varepsilon)}$.
:::

::: proof
Đặt $Z = d_H(\xi, A)$. Đổi một tọa độ của $x$ làm $d_H(x, y)$ thay đổi không quá 1 với mỗi $y$, nên nó làm $d_H(x, A)$ thay đổi không quá 1. Đặt $\lambda = \sqrt{\ln(1/\varepsilon)/2}$, sao cho $e^{-2\lambda^2} = \varepsilon$, và đặt $w = \lambda \sqrt{N}$, số này dương vì $\varepsilon < 1$. Giả sử $\mathbb{E}Z > w$. Khi đó đuôi dưới của @thm:expo-bounded-differences với $c_k = 1$ cho
$$ \mathbb{P}(\xi \in A) = \mathbb{P}(Z = 0) \le \mathbb{P}(Z - \mathbb{E}Z \le -\mathbb{E}Z) \le e^{-2 (\mathbb{E}Z)^2/N} < e^{-2w^2/N} = \varepsilon , $$
trái với cách chọn $A$. Vậy $\mathbb{E}Z \le w$. Khi đó
$$ \mathbb{P}(Z \ge 2w) \le \mathbb{P}(Z - \mathbb{E}Z \ge w) \le \varepsilon , $$
và $2w = \sqrt{2 N \ln(1/\varepsilon)}$. Với hình lập phương, ta lấy $\Omega_k = \{0, 1\}$ với phân phối đều, sao cho $\mathbb{P}(\xi \in A) = |A|/2^n$.
:::

Với một tập có độ đo ít nhất $\varepsilon$, định lý đặt phần lớn hình lập phương trong khoảng cách $O(\sqrt{n})$ tới tập đó, dù đường kính của hình lập phương là $n$. @fig:expo-cube cho thấy một quả cầu Hamming, một tập có lân cận nhỏ, và so bán kính 60.70 của định lý với bán kính 46 mà tập này cần. Đây là một bất đẳng thức đẳng chu trên hình lập phương. @exr:expo-cube-half so sánh định lý với bất đẳng thức Hoeffding cho một nửa hình lập phương.

::: figure fig:expo-cube {fig=d4-expo-cube width=1}
Phân phối của trọng số của một điểm trong hình lập phương $\{0, 1\}^{400}$. Tập $A$ gồm các điểm có trọng số không quá 177 có độ đo $0.01216 \ge 0.01$. Một điểm có trọng số $w > 177$ ở khoảng cách $w - 177$ tới $A$, nên lân cận bán kính $t$ là tập các điểm có trọng số không quá $177 + t$. Với $\varepsilon = 0.01$, @thm:expo-cube cho bán kính $20 \sqrt{2 \ln 100} = 60.70$. Lân cận bán kính 60 có độ đo $1 - 8.5 \cdot 10^{-5}$, và độ đo lần đầu đạt 0.99 tại bán kính 46.
:::

::: check chk:expo-applications
1. Với $n = 100$ và mức 0.05, @prop:expo-independence cho cửa sổ nào?
2. Tại sao chứng minh của @thm:expo-cube cần $\varepsilon < 1$?
3. Trong hình lập phương $\{0, 1\}^{400}$, cho $A$ là tập các điểm có trọng số không quá 177. @thm:expo-cube nói gì về các điểm có trọng số ít nhất 238?
:::
