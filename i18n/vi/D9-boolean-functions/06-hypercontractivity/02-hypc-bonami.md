---
title: "Bổ đề Bonami"
source: content/D9-boolean-functions/06-hypercontractivity/02-hypc-bonami.md
source_hash: "cb1f883a"
translator: agent
reviewed_by: ""
---

Bắt đầu với bậc $1$. Cho $\ell = a_1 x_1 + \dots + a_n x_n$ với các số thực $a_i$. Khai triển $\ell^4$ thành các số hạng $a_i a_j a_k a_m \, x_i x_j x_k x_m$. Theo @lem:wcub-characters, trung bình của $x_i x_j x_k x_m$ bằng $1$ nếu mỗi chỉ số xuất hiện một số chẵn lần, và bằng $0$ trong các trường hợp khác. Vậy chỉ còn lại hai loại số hạng: cả bốn chỉ số bằng nhau, và hai chỉ số khác nhau, mỗi chỉ số xuất hiện hai lần. Với mỗi cặp, loại thứ hai có $3$ thứ tự, vì $x_i x_i x_j x_j$, $x_i x_j x_i x_j$ và $x_i x_j x_j x_i$ là các số hạng khác nhau. Do đó
$$ \mathbb{E}[\ell^4] = \sum_i a_i^4 + 3 \sum_{i \ne j} a_i^2 a_j^2 = 3 \Big( \sum_i a_i^2 \Big)^2 - 2 \sum_i a_i^4 \le 3 \, \mathbb{E}[\ell^2]^2 . $$ {#eq:hypc-linear}
Khi mọi $a_i$ đều bằng $1/\sqrt{n}$, đây là giá trị $3 - 2/n$ của bảng trong @sec:hypc-opening. Vậy với bậc $1$, tỉ số giữa mômen bậc bốn và bình phương của mômen bậc hai nhỏ hơn $3$. Nó có thể gần $3$ tùy ý. Bổ đề Bonami cho một cận loại này với mỗi bậc.

::: lemma lem:hypc-bonami (Bổ đề Bonami) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Cho $k \ge 0$, và cho $f : \{-1, 1\}^n \to \mathbb{R}$ có bậc không quá $k$. Khi đó
$$ \mathbb{E}[f^4] \le 9^k \, \mathbb{E}[f^2]^2 , \qquad \text{tức là} \qquad \lVert f \rVert_4 \le \sqrt{3}^{\,k} \, \lVert f \rVert_2 . $$ {#eq:hypc-bonami}
:::

Cận này phụ thuộc vào $k$ và không phụ thuộc vào $n$. Đây là **bổ đề Bonami**. Chứng minh tách tọa độ cuối cùng ra và dùng bổ đề cho $n - 1$ tọa độ.

::: proof
Ta dùng quy nạp theo $n$, cho mọi $k$ cùng một lúc. Với $n = 0$, hàm $f$ là một hằng số $c$, và $\mathbb{E}[f^4] = c^4 = \mathbb{E}[f^2]^2$.

Cho $n \ge 1$, và giả sử bổ đề đúng với $n - 1$ tọa độ. Viết $x = (x', x_n)$ với $x' = (x_1, \dots, x_{n-1})$. Cho $h = D_n f$ là đạo hàm của @def:infl-derivative, và cho $g = f - x_n h$. Theo @eq:infl-derivative,
$$ g = \sum_{S \not\ni n} \hat{f}(S) \, \chi_S , \qquad h = \sum_{S \ni n} \hat{f}(S) \, \chi_{S \setminus \{n\}} . $$
Vậy $g$ và $h$ chỉ phụ thuộc vào $x'$, $f = g + x_n h$, bậc của $g$ không quá $k$, và bậc của $h$ không quá $k - 1$. Nếu $k = 0$ thì $h = 0$. Đặt $G = \mathbb{E}[g^2]$ và $H = \mathbb{E}[h^2]$. Theo đẳng thức Parseval (@thm:wcub-parseval), mỗi $\hat{f}(S)^2$ xuất hiện trong đúng một trong hai tổng, nên $\mathbb{E}[f^2] = G + H$.

Vì $x_n^2 = 1$,
$$ f^4 = g^4 + 4 x_n g^3 h + 6 g^2 h^2 + 4 x_n g h^3 + h^4 . $$
Dấu $x_n$ độc lập với $x'$ và có trung bình $0$, nên hai số hạng chứa $x_n$ có trung bình $0$. Bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz-expectation), áp dụng cho $g^2$ và $h^2$, cho $\mathbb{E}[g^2 h^2] \le \sqrt{\mathbb{E}[g^4] \, \mathbb{E}[h^4]}$. Theo bổ đề cho $n - 1$ tọa độ, $\mathbb{E}[g^4] \le 9^k G^2$ và $\mathbb{E}[h^4] \le 9^{k-1} H^2$. Nếu $k = 0$ thì $h = 0$ và các số hạng chứa $h$ bằng $0$. Trong mọi trường hợp,
$$ \begin{aligned} \mathbb{E}[f^4] &\le 9^k G^2 + 6 \sqrt{9^k \cdot 9^{k-1}} \, G H + 9^{k-1} H^2 \\ &= 9^k \Big( G^2 + 2 G H + \frac{H^2}{9} \Big) \le 9^k (G + H)^2 . \end{aligned} $$
Đây là @eq:hypc-bonami cho $f$. Lấy căn bậc bốn để được dạng với các chuẩn.
:::

Chứng minh này cho thấy số $9$ đến từ đâu. Với một hằng số $C$ thay cho $9$, số hạng ở giữa là $6 \sqrt{C^k C^{k-1}} \, G H = (6/\sqrt{C}) \, C^k G H$, và phép quy nạp thành công khi $6/\sqrt{C} \le 2$, tức là khi $C \ge 9$. Vậy $9$ là hằng số nhỏ nhất mà với nó chứng minh này có hiệu lực. Với $k$ nhỏ, tỉ số trong các ví dụ nhỏ hơn nhiều so với $9^k$. Với các dạng tuyến tính, hằng số tốt nhất là $3$, theo @eq:hypc-linear, và các tỉ số của các hàm $Q_n$ bậc $2$ dần tới $15$, không phải tới $81$.

::: pitfall pit:hypc-boolean (Các hàm Boole)
Với một hàm Boole $f$, có các giá trị $\pm 1$, cả hai vế của @eq:hypc-bonami đều tầm thường: $f^4 = f^2 = 1$, nên $\mathbb{E}[f^4] = \mathbb{E}[f^2]^2 = 1$. Bổ đề này là một mệnh đề về các hàm thực. Khi dùng nó cho các hàm Boole, ta áp dụng nó cho một hàm thực tạo từ $f$, như $D_i f$, $f - \hat{f}(\emptyset)$ hoặc phần ở mức $1$ của $f$.
:::

Một mômen bậc bốn lớn là dấu hiệu của một hàm có các đỉnh cao. Bổ đề chặn mômen này, và hệ quả tiếp theo biến cận đó thành một cận dưới cho xác suất của các giá trị lớn. Chứng minh chính là bất đẳng thức Paley-Zygmund, được chứng minh ngay tại chỗ dùng.

::: corollary cor:hypc-anticoncentration (Một đa thức bậc thấp thường lớn) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Cho $f : \{-1, 1\}^n \to \mathbb{R}$ có bậc không quá $k$, và cho $0 \le \theta < 1$. Khi đó
$$ \Pr\big[ f(x)^2 > \theta \, \mathbb{E}[f^2] \big] \ge (1 - \theta)^2 \, 9^{-k} \qquad \text{nếu } f \ne 0 . $$
Với $\theta = \frac{1}{4}$: $\Pr\big[ \lvert f(x) \rvert > \frac{1}{2} \lVert f \rVert_2 \big] \ge \frac{9}{16} \cdot 9^{-k}$.
:::

::: proof
Đặt $F = f^2$, $\mu = \mathbb{E}[F] > 0$ và $B = \{x : F(x) > \theta \mu\}$. Ngoài $B$, ta có $F \le \theta \mu$. Theo bất đẳng thức Cauchy-Schwarz cho $F$ và $1_B$,
$$ \mu = \mathbb{E}[F \, 1_B] + \mathbb{E}[F \, 1_{B^c}] \le \sqrt{\mathbb{E}[F^2] \, \Pr[B]} + \theta \mu . $$
Vậy $(1 - \theta) \mu \le \sqrt{\mathbb{E}[f^4] \Pr[B]}$. Bình phương hai vế, và dùng $\mathbb{E}[f^4] \le 9^k \mu^2$ từ @lem:hypc-bonami: $(1 - \theta)^2 \mu^2 \le 9^k \mu^2 \Pr[B]$. Chia cho $9^k \mu^2$.
:::

Với $k = 2$, hệ quả cho $\frac{9}{16} \cdot \frac{1}{81} = \frac{1}{144}$. Hàm $Q_{12}$ của @fig:hypc-spread có xác suất $\frac{761}{2048} \approx 0.372$, nên với $f$ này cận còn xa mới chặt. Nhưng cận đúng với mọi $n$ và mọi $f$ bậc $2$, không cần điều kiện nào khác. Với $\theta = 0$, hệ quả nói rằng $\Pr[f \ne 0] \ge 9^{-k}$. Cận này yếu hơn cận $2^{-k}$ của @lem:dsen-nonzero. Cái lợi của hệ quả là các giá trị không chỉ khác $0$, mà còn lớn ít nhất bằng một nửa $\lVert f \rVert_2$.

::: example ex:hypc-quadratic (Một dạng bậc 2)
Cho $f = x_1 x_2 + x_2 x_3 + x_3 x_1$ trên $\{-1, 1\}^3$. Nếu ba dấu bằng nhau thì $f = 3$. Trong trường hợp khác, hai dấu bằng nhau và một dấu khác, và $f = 1 - 1 - 1 = -1$. Vậy $f = 3$ với xác suất $\frac{1}{4}$ và $f = -1$ với xác suất $\frac{3}{4}$. Khi đó $\mathbb{E}[f^2] = \frac{9}{4} + \frac{3}{4} = 3$ và $\mathbb{E}[f^4] = \frac{81}{4} + \frac{3}{4} = 21$, nên tỉ số là $\frac{21}{9} = \frac{7}{3}$, giá trị của $Q_3$ trong bảng. Ở đây $\lVert f \rVert_2 = \sqrt{3}$, và $\lvert f \rvert \ge 1 > \frac{1}{2} \sqrt{3}$ tại mọi điểm.
:::

::: check chk:hypc-bonami

1. Tính $\mathbb{E}[\ell^4]$ với $\ell = 3 x_1 - x_2 + 2 x_3 + 5 x_4$ bằng @eq:hypc-linear.
2. Trong chứng minh của @lem:hypc-bonami, tại sao số hạng $4 x_n g^3 h$ có trung bình $0$, mặc dù $g$ và $h$ không độc lập với nhau?
3. Thực hiện phép quy nạp với hằng số $8$ thay cho $9$. Bất đẳng thức nào không còn đúng?
:::
