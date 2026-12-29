---
title: "Bất đẳng thức"
source: content/G26-convex-geometry/05-brunn-minkowski/02-brmk-inequality.md
source_hash: "d5c2c470"
translator: agent
reviewed_by: ""
---

## Hai hộp

Trong chương này, một *hộp* là một tập $P = [\alpha_1, \beta_1] \times \dots \times [\alpha_n, \beta_n]$ với $\alpha_i < \beta_i$ cho mọi $i$. Các cạnh $\beta_i - \alpha_i$ của nó dương, và $\operatorname{vol}(P) = \prod_i (\beta_i - \alpha_i) > 0$. Tổng của hai hộp là một hộp: tổng của các đoạn $[\alpha_i, \beta_i]$ và $[\gamma_i, \delta_i]$ là $[\alpha_i + \gamma_i, \beta_i + \delta_i]$, nên các cạnh cộng lại với nhau.

::: lemma lem:brmk-boxes (Hai hộp) {lean="none: Mathlib không có bất đẳng thức Brunn-Minkowski"}
Cho $P$ và $Q$ là các hộp trong $\mathbb{R}^n$ với các cạnh $a_1, \dots, a_n$ và $b_1, \dots, b_n$. Khi đó
$$ \operatorname{vol}(P + Q)^{1/n} = \Big( \prod_{i=1}^n (a_i + b_i) \Big)^{1/n} \ge \Big( \prod_{i=1}^n a_i \Big)^{1/n} + \Big( \prod_{i=1}^n b_i \Big)^{1/n} . $$
Dấu bằng xảy ra khi và chỉ khi $a = \lambda b$ với một $\lambda > 0$ nào đó, tức là khi $P$ là ảnh tịnh tiến của một ảnh vị tự của $Q$.
:::

::: proof
Chia bất đẳng thức cho vế trái. Ta phải chứng minh $S_a + S_b \le 1$, trong đó
$$ S_a = \Big( \prod_{i=1}^n \frac{a_i}{a_i + b_i} \Big)^{1/n} , \qquad S_b = \Big( \prod_{i=1}^n \frac{b_i}{a_i + b_i} \Big)^{1/n} . $$
Mọi thương ở đây đều dương. Bất đẳng thức giữa các trung bình (@prop:lag-am-gm) cho
$$ S_a + S_b \le \frac1n \sum_{i=1}^n \frac{a_i}{a_i + b_i} + \frac1n \sum_{i=1}^n \frac{b_i}{a_i + b_i} = \frac1n \sum_{i=1}^n 1 = 1 . $$
Dấu bằng xảy ra khi và chỉ khi các số $a_i/(a_i + b_i)$ bằng nhau và các số $b_i/(a_i + b_i)$ bằng nhau. Điều kiện thứ nhất nói rằng $1/(1 + b_i/a_i)$ không phụ thuộc vào $i$, tức là thương $a_i / b_i = \lambda$ như nhau với mọi $i$. Khi đó điều kiện thứ hai cũng đúng.
:::

::: example ex:brmk-boxes (Các cạnh 1, 2, 4 và 4, 2, 1)
Trong $\mathbb{R}^3$, cho $P$ có các cạnh $1, 2, 4$ và $Q$ có các cạnh $4, 2, 1$. Cả hai có thể tích $8$. Tổng có các cạnh $5, 4, 5$ và thể tích $100$. Các căn bậc ba cho $100^{1/3} \approx 4.6416$, so với $2 + 2 = 4$. Hai hình lập phương cạnh $2$ sẽ cho thể tích $64$ và đẳng thức $4 = 2 + 2$.
:::

Chương trình `examples/G26/brunn` tính các thể tích này. Phần kiểm thử của nó cũng kiểm tra các hộp có các cạnh $1, 2, 4$ và $2, 4, 8$. Hộp thứ hai là ảnh vị tự hệ số $2$ của hộp thứ nhất, và các căn bậc ba cho $6 = 2 + 4$.

```go file=examples/G26/brunn/brunn.go region=boxes
// BoxSum returns the volumes of two boxes with sides a[i] and b[i] and of
// their sum, which is the box with sides a[i] + b[i].
func BoxSum(a, b []float64) (va, vb, vsum float64) {
    va, vb, vsum = 1, 1, 1
    for i := range a {
        va *= a[i]
        vb *= b[i]
        vsum *= a[i] + b[i]
    }
    return va, vb, vsum
}
```

## Hợp của các hộp

Một *hợp của các hộp* là một hợp hữu hạn các hộp $P_1 \cup \dots \cup P_p$ có các phần trong đôi một rời nhau. Biên của một hộp là một tập có độ đo không. Các phần trong rời nhau, nên thể tích của hợp bằng $\sum_i \operatorname{vol}(P_i)$. Chứng minh bất đẳng thức cho các hợp như vậy cắt cả hai tập bằng các siêu phẳng song song. Ý tưởng này là của Hadwiger và Ohmann [@hadwigerohmann1956], và @fig:brmk-cut minh họa nó trong mặt phẳng.

::: figure fig:brmk-cut {fig=g26-brmk-cut width=0.95}
(a) Một hợp $A$ của ba hộp, bị đường thẳng $x = c$ cắt thành $A^-$ (màu xám) và $A^+$ (tô màu). Mỗi phía của đường thẳng chứa trọn một hộp. (b) Một hợp $B$ của hai hộp, bị $x = d$ cắt sao cho $B^+$ chiếm cùng một phần diện tích của $B$ như $A^+$ chiếm của $A$. (c) Các tổng $A^- + B^-$ và $A^+ + B^+$ nằm ở hai phía của đường thẳng $x = c + d$.
:::

::: theorem thm:brmk-compact (Bất đẳng thức Brunn-Minkowski) {lean="none: Mathlib không có bất đẳng thức Brunn-Minkowski"}
Cho $A$ và $B$ là các tập compact khác rỗng trong $\mathbb{R}^n$, $n \ge 1$. Khi đó $A + B$ là tập compact, và
$$ \operatorname{vol}(A + B)^{1/n} \ge \operatorname{vol}(A)^{1/n} + \operatorname{vol}(B)^{1/n} . $$
:::

Chứng minh có hai bước, và bước thứ nhất có ba phần.

1. Bước 1 dành cho các hợp của các hộp, bằng quy nạp theo tổng số hộp. Trường hợp đầu tiên là @lem:brmk-boxes.
2. Trong Bước 1, một nhát cắt bằng siêu phẳng $x_j = c$ chia $A$ thành hai hợp có ít hộp hơn, và một nhát cắt song song chia $B$ theo cùng tỉ lệ.
3. Trong Bước 1, giả thiết quy nạp áp dụng cho hai nửa cho ta bất đẳng thức cho $A$ và $B$.
4. Bước 2 dành cho các tập compact, nhờ các hợp của những hình lập phương nhỏ giảm dần về $A$ và về $B$.

::: proof
Ánh xạ $(a, b) \mapsto a + b$ liên tục và $A \times B$ compact, nên $A + B$ compact.

*Bước 1: các hợp của các hộp.* Cho $A$ là hợp của $p$ hộp và $B$ là hợp của $q$ hộp. Ta chứng minh bất đẳng thức bằng quy nạp theo $k = p + q \ge 2$. Khi $k = 2$, các tập $A$ và $B$ là các hộp, và @lem:brmk-boxes cho bất đẳng thức. Cho $k \ge 3$, và giả sử bất đẳng thức đúng với mọi cặp có tổng cộng ít hơn $k$ hộp. Bất đẳng thức không đổi khi ta đổi chỗ $A$ và $B$, nên ta có thể giả sử $p \ge 2$.

Gọi $P_1 = \prod_i [\alpha_i, \beta_i]$ và $P_2 = \prod_i [\alpha'_i, \beta'_i]$ là hai hộp của $A$. Nếu các khoảng mở $(\alpha_i, \beta_i)$ và $(\alpha'_i, \beta'_i)$ giao nhau với mọi $i$, thì các phần trong của $P_1$ và $P_2$ có một điểm chung. Vậy với một $j$ nào đó, hai khoảng này rời nhau, chẳng hạn $\beta_j \le \alpha'_j$. Đặt $c = \beta_j$. Khi đó $P_1 \subseteq \{ x_j \le c \}$ và $P_2 \subseteq \{ x_j \ge c \}$.

Với một hộp $P$ của $A$ có $\beta_j(P) > c$, tập $P \cap \{ x_j \ge c \}$ là một hộp, vì đoạn thứ $j$ của nó là $[\max(\alpha_j(P), c), \beta_j(P)]$ và có độ dài dương. Gọi $A^+$ là hợp của các hộp này. Tương tự, gọi $A^-$ là hợp của các hộp $P \cap \{ x_j \le c \}$, lấy theo các hộp $P$ của $A$ có $\alpha_j(P) < c$. Phần trong của mỗi hộp mới nằm trong phần trong của hộp $P$ sinh ra nó, nên $A^+$ và $A^-$ là các hợp của các hộp. Hơn nữa:

- $A^+ \subseteq A \cap \{ x_j \ge c \}$ và $A^- \subseteq A \cap \{ x_j \le c \}$;
- $P_2$ là một hộp của $A^+$, và $P_1$ là một hộp của $A^-$;
- $P_1$ không sinh ra hộp nào của $A^+$, và $P_2$ không sinh ra hộp nào của $A^-$, nên mỗi tập $A^+$ và $A^-$ có không quá $p - 1$ hộp;
- mỗi hộp $P$ của $A$ là hợp của hai mảnh của nó, và hai mảnh này giao nhau theo một tập có độ đo không, nên $\operatorname{vol}(A^+) + \operatorname{vol}(A^-) = \operatorname{vol}(A)$.

Đặt $\theta = \operatorname{vol}(A^+) / \operatorname{vol}(A)$. Khi đó $0 < \theta < 1$, vì $A^+ \supseteq P_2$ và $A^- \supseteq P_1$.

Bây giờ ta cắt $B$. Với $d \in \mathbb{R}$, đặt $\varphi(d) = \operatorname{vol}(B \cap \{ x_j \ge d \})$. Với một hộp $Q$ của $B$, thể tích của $Q \cap \{ x_j \ge d \}$ bằng tích của các cạnh của $Q$ khác cạnh thứ $j$ và của số $\max(0, \beta_j(Q) - \max(d, \alpha_j(Q)))$. Đây là một hàm liên tục của $d$, nên $\varphi$ liên tục. Ngoài ra $\varphi(d) = \operatorname{vol}(B)$ khi $d$ nhỏ hơn mọi $\alpha_j(Q)$, và $\varphi(d) = 0$ khi $d$ lớn hơn mọi $\beta_j(Q)$. Theo định lý giá trị trung gian (@thm:intermediate-value), có một $d$ với $\varphi(d) = \theta \operatorname{vol}(B)$.

Định nghĩa $B^+$ và $B^-$ bằng siêu phẳng $x_j = d$, như ta đã định nghĩa $A^+$ và $A^-$. Khi đó mỗi tập $B^+$ và $B^-$ là hợp của không quá $q$ hộp, với $\operatorname{vol}(B^+) = \theta \operatorname{vol}(B) > 0$ và $\operatorname{vol}(B^-) = (1 - \theta) \operatorname{vol}(B) > 0$. Vậy cả hai đều khác rỗng.

Các tổng thỏa mãn $A^+ + B^+ \subseteq \{ x_j \ge c + d \}$ và $A^- + B^- \subseteq \{ x_j \le c + d \}$. Vậy chúng chỉ giao nhau trong siêu phẳng $\{ x_j = c + d \}$, một tập có độ đo không, và cả hai đều nằm trong $A + B$. Cặp $A^+, B^+$ có không quá $(p - 1) + q = k - 1$ hộp, và cặp $A^-, B^-$ cũng vậy. Viết $\alpha = \operatorname{vol}(A)^{1/n}$ và $\beta = \operatorname{vol}(B)^{1/n}$. Giả thiết quy nạp cho
$$ \begin{aligned} \operatorname{vol}(A + B) &\ge \operatorname{vol}(A^+ + B^+) + \operatorname{vol}(A^- + B^-) \\ &\ge \big( \theta^{1/n} \alpha + \theta^{1/n} \beta \big)^n + \big( (1 - \theta)^{1/n} \alpha + (1 - \theta)^{1/n} \beta \big)^n \\ &= \theta (\alpha + \beta)^n + (1 - \theta)(\alpha + \beta)^n = (\alpha + \beta)^n . \end{aligned} $$
Đây là bất đẳng thức cho $A$ và $B$.

*Bước 2: các tập compact.* Với $k \ge 1$, gọi $A_k$ là hợp của các hình lập phương đóng $\prod_i [m_i 2^{-k}, (m_i + 1) 2^{-k}]$, $m \in \mathbb{Z}^n$, có giao với $A$. Tập $A$ bị chặn, nên chỉ có hữu hạn hình lập phương như vậy, và $A_k$ là một hợp của các hộp. Định nghĩa $B_k$ theo cùng cách. Các tập này có ba tính chất.

- $A \subseteq A_k$, nên $\operatorname{vol}(A_k) \ge \operatorname{vol}(A)$.
- $A_{k + 1} \subseteq A_k$. Một hình lập phương cạnh $2^{-k-1}$ có giao với $A$ thì nằm trong một hình lập phương cạnh $2^{-k}$ của lưới, và hình lập phương này cũng có giao với $A$.
- Với mỗi điểm của $A_k$, có một điểm của $A$ cách nó không quá $\sqrt{n} \, 2^{-k}$, đường kính của một hình lập phương của $A_k$.

Vậy các tập compact $A_k + B_k$ giảm dần. Ta chứng minh rằng giao của chúng là $A + B$. Giao này chứa $A + B$, vì $A + B$ nằm trong mỗi $A_k + B_k$. Ngược lại, cho $x$ nằm trong mọi $A_k + B_k$, và viết $x = a_k + b_k$ với $a_k \in A_k$ và $b_k \in B_k$. Chọn $a'_k \in A$ với $|a_k - a'_k| \le \sqrt{n} \, 2^{-k}$, và chọn $b'_k \in B$ theo cùng cách. Tập $A \times B$ compact, nên một dãy con của $(a'_k, b'_k)$ hội tụ tới một điểm $(a, b) \in A \times B$. Dọc theo dãy con này, $a_k + b_k \to a + b$, và do đó $x = a + b \in A + B$.

Tập $A_1 + B_1$ bị chặn và có thể tích hữu hạn. Theo tính liên tục từ trên của độ đo (@thm:salg-continuity), $\operatorname{vol}(A_k + B_k) \to \operatorname{vol}(A + B)$. Bước 1 cho
$$ \operatorname{vol}(A_k + B_k)^{1/n} \ge \operatorname{vol}(A_k)^{1/n} + \operatorname{vol}(B_k)^{1/n} \ge \operatorname{vol}(A)^{1/n} + \operatorname{vol}(B)^{1/n} , $$
và cho $k \to \infty$ ta được định lý.
:::

Chứng minh không bao giờ cần các hộp có thể tích $0$: mỗi hộp trong phép quy nạp có các cạnh dương, và một tập có thể tích $0$, chẳng hạn một điểm, chỉ xuất hiện ở Bước 2, qua các hình lập phương của $A_k$.

## Ba dạng của bất đẳng thức

Theo @prop:omeas-dilation, thể tích của một ảnh vị tự là $\operatorname{vol}(\lambda A) = |\lambda|^n \operatorname{vol}(A)$. Với các trọng số $1 - t$ và $t$, bất đẳng thức có những dạng mà số chiều ít xuất hiện hơn. Một trong các dạng đó cần bất đẳng thức giữa các trung bình có trọng số.

::: lemma lem:brmk-means (Trung bình có trọng số của hai số) {lean="none: Mathlib có kết quả này dưới tên Real.geom_mean_le_arith_mean_weighted"}
Cho $x, y \ge 0$ và $0 \le t \le 1$. Khi đó $x^{1 - t} y^t \le (1 - t) x + t y$, với quy ước $0^0 = 1$. Nếu $x, y > 0$ và $0 < t < 1$, thì dấu bằng xảy ra chỉ khi $x = y$.
:::

::: proof
Khi $t = 0$, $t = 1$ hay $xy = 0$, ta kiểm tra trực tiếp được bất đẳng thức. Cho $x, y > 0$ và $0 < t < 1$, và đặt $m = (1 - t) x + t y > 0$. Hàm $\psi(z) = z - 1 - \log z$ trên $(0, \infty)$ có $\psi'(z) = 1 - 1/z$. Vậy $\psi$ giảm trên $(0, 1]$ và tăng trên $[1, \infty)$, và $\psi(z) > \psi(1) = 0$ khi $z \ne 1$. Do đó $\log z \le z - 1$, và dấu bằng xảy ra chỉ khi $z = 1$. Vậy
$$ (1 - t) \log \frac{x}{m} + t \log \frac{y}{m} \le (1 - t) \Big( \frac{x}{m} - 1 \Big) + t \Big( \frac{y}{m} - 1 \Big) = 0 . $$
Vế trái bằng $\log (x^{1 - t} y^t / m)$, và ta được bất đẳng thức. Dấu bằng buộc $x/m = 1 = y/m$, nên $x = y$.
:::

::: corollary cor:brmk-measurable (Các tập đo được và ba dạng) {lean="none: Mathlib không có bất đẳng thức Brunn-Minkowski"}
Cho $A, B \subseteq \mathbb{R}^n$ khác rỗng và đo được Lebesgue, và cho $0 \le t \le 1$.

1. Nếu $A + B$ đo được, thì $\operatorname{vol}(A + B)^{1/n} \ge \operatorname{vol}(A)^{1/n} + \operatorname{vol}(B)^{1/n}$, với quy ước $\infty^{1/n} = \infty$.
2. Nếu $(1 - t) A + t B$ đo được, thì $\operatorname{vol}((1 - t) A + t B)^{1/n} \ge (1 - t) \operatorname{vol}(A)^{1/n} + t \operatorname{vol}(B)^{1/n}$.
3. Nếu $(1 - t) A + t B$ đo được và $A$, $B$ có thể tích hữu hạn, thì $\operatorname{vol}((1 - t) A + t B) \ge \operatorname{vol}(A)^{1 - t} \operatorname{vol}(B)^t$.

Các tổng đo được khi $A$ và $B$ compact, khi chúng đóng, hay khi chúng mở.
:::

::: proof
*Dạng 1.* Nếu $\operatorname{vol}(A) = \infty$, lấy $b \in B$. Khi đó $A + b \subseteq A + B$, và $\operatorname{vol}(A + b) = \operatorname{vol}(A) = \infty$ theo @prop:omeas-dilation. Điều này cũng đúng khi $\operatorname{vol}(B) = \infty$. Vậy giả sử cả hai thể tích hữu hạn, và cho $\varepsilon > 0$. Độ đo Lebesgue trên $\mathbb{R}^n$ là chính quy trong: theo @thm:omeas-regularity (chứng minh của định lý này vẫn đúng trong $\mathbb{R}^n$, xem @sec:omeas-rn), có một tập compact $A' \subseteq A$ với $\operatorname{vol}(A') > \operatorname{vol}(A) - \varepsilon$. Ta thêm vào $A'$ một điểm của $A$ để $A'$ khác rỗng; điều này cần thiết khi $\operatorname{vol}(A) < \varepsilon$. Chọn $B' \subseteq B$ theo cùng cách. Khi đó $A' + B' \subseteq A + B$, và @thm:brmk-compact cho
$$ \begin{aligned} \operatorname{vol}(A + B)^{1/n} &\ge \operatorname{vol}(A')^{1/n} + \operatorname{vol}(B')^{1/n} \\ &\ge \max(\operatorname{vol}(A) - \varepsilon, 0)^{1/n} + \max(\operatorname{vol}(B) - \varepsilon, 0)^{1/n} . \end{aligned} $$
Cho $\varepsilon \to 0$.

*Dạng 2 từ dạng 1.* Với $0 < t < 1$, áp dụng dạng 1 cho các tập đo được $(1 - t) A$ và $t B$. Thể tích của chúng là $(1 - t)^n \operatorname{vol}(A)$ và $t^n \operatorname{vol}(B)$, và lấy căn bậc $n$ ta được dạng 2. Khi $t = 0$, tập $(1 - t) A + t B$ là $A$, và dạng 2 là một đẳng thức. Trường hợp $t = 1$ cũng vậy.

*Dạng 3 từ dạng 2.* Nâng dạng 2 lên lũy thừa $n$, và áp dụng @lem:brmk-means cho $x = \operatorname{vol}(A)^{1/n}$ và $y = \operatorname{vol}(B)^{1/n}$:
$$ \operatorname{vol}((1 - t) A + t B) \ge \big( (1 - t) x + t y \big)^n \ge \big( x^{1 - t} y^t \big)^n = \operatorname{vol}(A)^{1 - t} \operatorname{vol}(B)^t . $$

*Tính đo được.* Với các tập compact, đây là @thm:brmk-compact, và các ảnh vị tự của tập compact là tập compact. Nếu $B$ mở, thì $A + B$ là hợp của các tập mở $a + B$, $a \in A$, nên nó mở. Nếu $A$ và $B$ đóng, đặt $A_m = A \cap [-m, m]^n$ và $B_m = B \cap [-m, m]^n$. Mỗi điểm $a + b$ của $A + B$ nằm trong một tập $A_m + B_m$ nào đó, nên $A + B$ là hợp đếm được của các tập compact $A_m + B_m$.
:::

Dạng 3 không chứa số chiều $n$. @exr:brmk-multiplicative cho thấy dạng 3 cho mọi tập suy lại được dạng 1, nên ba dạng là tương đương. Với hai vật thể lồi $K$ và $L$, dạng 2 nói rằng $g(t) = \operatorname{vol}((1 - t) K + t L)^{1/n}$ nằm trên dây cung của nó trên $[0, 1]$. Cho $t, t' \in [0, 1]$, $0 \le \theta \le 1$ và $t'' = (1 - \theta) t + \theta t'$. Theo @exr:cbod-dilates, $(1 - \theta)((1 - t) K + t L) + \theta((1 - t') K + t' L) = (1 - t'') K + t'' L$. Vậy dạng 2 cho hai vật thể này cho $g(t'') \ge (1 - \theta) g(t) + \theta g(t')$, và $g$ là hàm lõm. Tập $(1 - t) K + t L$ đi từ $K$ đến $L$, và tính lõm này là nguồn gốc của ba mục tiếp theo.

::: check chk:brmk-inequality

1. Tìm thể tích của các hộp có các cạnh $1, 1, 8$ và $2, 2, 2$ và của tổng của chúng, rồi kiểm tra bất đẳng thức.
2. Cho $A = [0, 1]^2$ và cho $B$ là đoạn thẳng $[0, 1] \times \{0\}$. Tìm $\operatorname{vol}(A + B)$, rồi kiểm tra dạng 1 và dạng 3 với $t = 1/2$.
3. Trong Bước 1 của chứng minh @thm:brmk-compact, tại sao siêu phẳng $x_j = c$ phải để lại trọn một hộp của $A$ ở mỗi phía?
:::
