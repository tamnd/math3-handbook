---
title: "Hàm tựa đối xứng"
source: content/D6-algebraic-combinatorics/05-quasisymmetric-functions/02-qsym-ring.md
source_hash: "ea7c4dd1"
translator: agent
reviewed_by: ""
---

Ta làm việc với các chuỗi theo các biến $x_1, x_2, \dots$ có hệ số nguyên, như trong @sec:symf-ring. Một hàm đối xứng cho $x_1^2 x_2$ và $x_1 x_2^2$ cùng một hệ số. Các chuỗi của chương này chỉ phải cho các hệ số bằng nhau trên một họ đơn thức nhỏ hơn. Chẳng hạn, $x_1^2 x_2$, $x_1^2 x_3$ và $x_2^2 x_5$ phải có cùng một hệ số, vì trong mỗi đơn thức đó, chỉ số nhỏ hơn mang bình phương.

## Hợp thành và đơn thức

Một hợp thành $\alpha = (\alpha_1, \dots, \alpha_k)$ của $n$ là một dãy các số nguyên dương có tổng bằng $n$ (@def:smb-composition). Ta viết $\alpha \vDash n$, $\lvert \alpha \rvert = n$ và $\ell(\alpha) = k$. Hợp thành rỗng $\varnothing$ là hợp thành duy nhất của $0$. Mỗi đơn thức có bậc dương có đúng một dạng $x_{i_1}^{\alpha_1} \cdots x_{i_k}^{\alpha_k}$ với $i_1 < \dots < i_k$ và mọi $\alpha_j \ge 1$. Ta gọi $\alpha$ là hợp thành của đơn thức đó: đó là các số mũ, đọc theo thứ tự của các chỉ số.

::: definition def:qsym-ring (Hàm tựa đối xứng) {lean="none: Mathlib không có hàm tựa đối xứng"}
Một **hàm tựa đối xứng** là một chuỗi $f$ có bậc bị chặn theo $x_1, x_2, \dots$ với hệ số nguyên, có tính chất sau. Với mỗi hợp thành $\alpha$, mọi đơn thức có hợp thành $\alpha$ có cùng một hệ số trong $f$. Các hàm tựa đối xứng tạo thành tập $\operatorname{QSym}$. Gọi $\operatorname{QSym}^n$ là tập các hàm tựa đối xứng thuần nhất bậc $n$, cùng với $0$. Với $\alpha = (\alpha_1, \dots, \alpha_k)$, **hàm tựa đối xứng đơn thức** là

$$ M_\alpha = \sum_{i_1 < i_2 < \dots < i_k} x_{i_1}^{\alpha_1} x_{i_2}^{\alpha_2} \cdots x_{i_k}^{\alpha_k} , $$ {#eq:qsym-monomial}

và $M_\varnothing = 1$.
:::

Vậy $M_{21} = x_1^2 x_2 + x_1^2 x_3 + x_2^2 x_3 + \cdots$. Hàm này tựa đối xứng nhưng không đối xứng: đơn thức $x_1 x_2^2$ có hệ số $0$ trong $M_{21}$.

Mỗi hàm đối xứng đều tựa đối xứng. Thật vậy, một hàm đối xứng $f$ cho mọi sắp xếp lại của một số mũ cùng một hệ số, và các đơn thức có cùng một hợp thành là sắp xếp lại của nhau. Hàm đối xứng đơn thức $m_\lambda$ là tổng các đơn thức có số mũ, khi được sắp xếp, cho $\lambda$. Nhóm các đơn thức này theo hợp thành của chúng, ta được

$$ m_\lambda = \sum_{\alpha} M_\alpha , $$ {#eq:qsym-m-in-mono}

với tổng lấy theo các sắp xếp lại khác nhau $\alpha$ của các phần của $\lambda$. Chẳng hạn, $m_{21} = M_{21} + M_{12}$ và $m_{211} = M_{211} + M_{121} + M_{112}$. Vậy $\Lambda \subseteq \operatorname{QSym}$.

## Hợp thành như các tập hợp

Với $\alpha \vDash n$, gọi $D(\alpha) = \{\alpha_1, \alpha_1 + \alpha_2, \dots, \alpha_1 + \dots + \alpha_{k-1}\}$ là tập các tổng riêng phần của nó nhỏ hơn $n$. Với $n \ge 1$, ánh xạ $\alpha \mapsto D(\alpha)$ là một song ánh từ tập các hợp thành của $n$ lên tập các tập con của $\{1, \dots, n - 1\}$. Ánh xạ ngược của nó cắt dãy $1, 2, \dots, n$ sau mỗi phần tử của tập con và đếm độ dài của các mảnh. Vậy có $2^{n-1}$ hợp thành của $n \ge 1$. @fig:qsym-compositions cho trường hợp $n = 4$.

Ta nói $\beta$ *mịn hơn* $\alpha$ nếu $D(\alpha) \subseteq D(\beta)$. Khi đó $\beta$ nhận được từ $\alpha$ bằng cách cắt các phần thành các phần nhỏ hơn. Chẳng hạn, $(1, 2, 1)$ mịn hơn $(3, 1)$, vì $\{3\} \subseteq \{1, 3\}$.

::: figure fig:qsym-compositions {fig=d6-qsym-compositions width=0.97}
Bên trái (a): các tập con của $\{1, 2, 3\}$, sắp thứ tự theo quan hệ bao hàm, với tập rỗng ở dưới cùng. Bên phải (b): các hợp thành của $4$ ở cùng các chỗ. Một đoạn thẳng đi lên từ $\alpha$ đến $\beta$ khi $\beta$ cắt một phần của $\alpha$ thành hai.
:::

::: definition def:qsym-fundamental (Hàm tựa đối xứng cơ bản) {lean="none: Mathlib không có hàm tựa đối xứng"}
Cho $n \ge 0$ và $D \subseteq \{1, \dots, n - 1\}$. **Hàm tựa đối xứng cơ bản** là

$$ F_{n,D} = \sum x_{i_1} x_{i_2} \cdots x_{i_n} , $$ {#eq:qsym-fundamental}

với tổng lấy theo các dãy số nguyên dương $i_1 \le i_2 \le \dots \le i_n$ sao cho $i_j < i_{j+1}$ với mỗi $j \in D$. Với $\alpha \vDash n$, ta viết $F_\alpha = F_{n, D(\alpha)}$. Với $n = 0$, dãy rỗng duy nhất cho $F_\varnothing = F_{0, \varnothing} = 1$.
:::

Hai trường hợp đã quen thuộc. Với $D = \varnothing$, dãy chỉ cần không giảm, nên $F_{n, \varnothing} = h_n$. Với $D = \{1, \dots, n - 1\}$, dãy phải tăng ngặt, nên $F_{n, \{1, \dots, n-1\}} = e_n$. Trong bậc $3$,

$$ F_{21} = F_{3, \{2\}} = M_{21} + M_{111} , \qquad F_{12} = F_{3, \{1\}} = M_{12} + M_{111} . $$

::: proposition prop:qsym-bases (Hai cơ sở) {lean="none: Mathlib không có hàm tựa đối xứng"}
Cho $n \ge 0$.

1. Các $M_\alpha$ với $\alpha \vDash n$ là một $\mathbb{Z}$-cơ sở của $\operatorname{QSym}^n$. Mỗi $f \in \operatorname{QSym}$ là tổng hữu hạn các phần thuần nhất của nó, và mỗi phần thuộc $\operatorname{QSym}$.
2. Với $\alpha \vDash n$, $F_\alpha = \sum_\beta M_\beta$, với tổng lấy theo các $\beta \vDash n$ mịn hơn $\alpha$.
3. Với $\alpha \vDash n$, $M_\alpha = \sum_\beta (-1)^{\ell(\beta) - \ell(\alpha)} F_\beta$, với tổng lấy theo các $\beta \vDash n$ mịn hơn $\alpha$.
4. Các $F_\alpha$ với $\alpha \vDash n$ là một $\mathbb{Z}$-cơ sở của $\operatorname{QSym}^n$.

Vậy $\operatorname{QSym}^n$ là tự do có hạng $2^{n-1}$ với $n \ge 1$, và có hạng $1$ với $n = 0$.
:::

::: proof
1. Cho $f \in \operatorname{QSym}^n$, và gọi $c_\alpha$ là hệ số chung của các đơn thức có hợp thành $\alpha$. Mỗi đơn thức bậc $n$ có một hợp thành của $n$, nên $f = \sum_{\alpha \vDash n} c_\alpha M_\alpha$. Không có đơn thức nào xuất hiện trong hai hàm $M_\alpha$ khác nhau, nên các hệ số $c_\alpha$ là duy nhất. Điều kiện của @def:qsym-ring nói về từng đơn thức một, và mọi đơn thức có hợp thành $\alpha$ đều có bậc $\lvert \alpha \rvert$. Vậy mỗi phần thuần nhất của một hàm tựa đối xứng $f$ là tựa đối xứng. Có hữu hạn phần, vì $f$ có bậc bị chặn.
2. Đặt $D = D(\alpha)$. Một dãy $i_1 \le \dots \le i_n$ cho đơn thức $x_{i_1} \cdots x_{i_n}$. Gọi hợp thành của đơn thức này là $\beta$. Các chỉ số bằng nhau đứng liền nhau trong dãy, thành các khối có độ dài $\beta_1, \beta_2, \dots$. Vậy $i_j < i_{j+1}$ đúng khi và chỉ khi $j \in D(\beta)$. Ngược lại, mỗi đơn thức bậc $n$ đến từ đúng một dãy không giảm: ta liệt kê các chỉ số của nó theo thứ tự, mỗi chỉ số lặp lại số lần bằng số mũ của nó. Vậy đơn thức có hệ số $1$ trong $F_{n,D}$ nếu $D \subseteq D(\beta)$, và có hệ số $0$ trong trường hợp ngược lại. Đây là khẳng định.
3. Viết $A = D(\alpha)$. Với các tập $A \subseteq C$, tổng $\sum_{A \subseteq B \subseteq C} (-1)^{\lvert B \rvert - \lvert A \rvert}$ bằng $1$ nếu $A = C$ và bằng $0$ trong trường hợp ngược lại, theo định lý nhị thức cho $(1 - 1)^{\lvert C \setminus A \rvert}$. Lưu ý rằng $\ell(\beta) - \ell(\alpha) = \lvert D(\beta) \rvert - \lvert A \rvert$. Theo phần 2,
$$ \sum_{D(\beta) \supseteq A} (-1)^{\ell(\beta) - \ell(\alpha)} F_\beta = \sum_{D(\gamma) \supseteq A} M_\gamma \sum_{A \subseteq D(\beta) \subseteq D(\gamma)} (-1)^{\lvert D(\beta) \rvert - \lvert A \rvert} = M_\alpha . $$
4. Theo phần 3, $\operatorname{QSym}^n$ là bao tuyến tính của các $F_\alpha$. Số các $F_\alpha$ bằng số các $M_\alpha$. Sắp thứ tự các hợp thành theo một cách bất kỳ mở rộng quan hệ bao hàm giữa các tập $D(\alpha)$. Khi đó phần 2 liên hệ hai họ bằng một ma trận tam giác có các số $1$ trên đường chéo. Một ma trận như vậy khả nghịch trên $\mathbb{Z}$, nên các $F_\alpha$ là một cơ sở.
:::

Chẳng hạn, $M_{21} = F_{21} - F_{111}$, vì các hợp thành mịn hơn $(2, 1)$ là $(2, 1)$ và $(1, 1, 1)$.

## Tích

Tổng của hai hàm tựa đối xứng là tựa đối xứng. Với tích, ta cần một cách gộp hai hợp thành.

::: definition def:qsym-overlapping-shuffle (Cách trộn có chồng) {lean="none: Mathlib không có hàm tựa đối xứng"}
Cho $\alpha$ có $k$ phần và $\beta$ có $l$ phần, và cho $m \ge 0$. Một *cách trộn có chồng* của $\alpha$ và $\beta$ với $m$ chỗ là một cặp ánh xạ tăng ngặt $\rho \colon \{1, \dots, k\} \to \{1, \dots, m\}$ và $\tau \colon \{1, \dots, l\} \to \{1, \dots, m\}$. Hợp các ảnh của chúng phải phủ $\{1, \dots, m\}$. Cặp này cho hợp thành $\gamma(\rho, \tau)$ của $\lvert \alpha \rvert + \lvert \beta \rvert$ có $m$ phần

$$ \gamma_r = \sum_{\rho(i) = r} \alpha_i + \sum_{\tau(j) = r} \beta_j , \qquad r = 1, \dots, m . $$
:::

Mỗi chỗ $r$ nhận nhiều nhất một phần của $\alpha$ và nhiều nhất một phần của $\beta$, và tổng cộng nhận ít nhất một phần. Vậy $\max(k, l) \le m \le k + l$. Với $\alpha = (1)$ và $\beta = (2)$, có ba cách trộn có chồng. Với $m = 2$, phần $1$ đứng ở chỗ thứ nhất hoặc chỗ thứ hai, và điều này cho $(1, 2)$ và $(2, 1)$. Với $m = 1$, cả hai phần cùng chung một chỗ, và điều này cho $(3)$.

::: proposition prop:qsym-product (Tích của các hàm đơn thức) {lean="none: Mathlib không có hàm tựa đối xứng"}
Với mọi hợp thành $\alpha$ và $\beta$,

$$ M_\alpha M_\beta = \sum_{(\rho, \tau)} M_{\gamma(\rho, \tau)} , $$ {#eq:qsym-product}

với tổng lấy theo mọi cách trộn có chồng $(\rho, \tau)$ của $\alpha$ và $\beta$ với số chỗ bất kỳ. Vậy $\operatorname{QSym}$ là một vành con của vành các chuỗi, và $\operatorname{QSym}^a \operatorname{QSym}^b \subseteq \operatorname{QSym}^{a+b}$.
:::

::: proof
Đặt $k = \ell(\alpha)$ và $l = \ell(\beta)$. Tích $M_\alpha M_\beta$ là tổng của $x_{i_1}^{\alpha_1} \cdots x_{i_k}^{\alpha_k} \, x_{j_1}^{\beta_1} \cdots x_{j_l}^{\beta_l}$ theo mọi cặp dãy $i_1 < \dots < i_k$ và $j_1 < \dots < j_l$. Ta đếm số lần một đơn thức cho trước xuất hiện.

Lấy một cặp như vậy. Gọi $s_1 < \dots < s_m$ là các phần tử của tập $\{i_1, \dots, i_k, j_1, \dots, j_l\}$. Định nghĩa $\rho(a) = r$ nếu $i_a = s_r$, và $\tau(b) = r$ nếu $j_b = s_r$. Cả hai ánh xạ đều tăng ngặt, và các ảnh của chúng phủ $\{1, \dots, m\}$. Tích của hai số hạng là $x_{s_1}^{\gamma_1} \cdots x_{s_m}^{\gamma_m}$ với $\gamma = \gamma(\rho, \tau)$. Ngược lại, một cách trộn có chồng $(\rho, \tau)$ và một dãy $s_1 < \dots < s_m$ cho lại cặp dãy bởi $i_a = s_{\rho(a)}$ và $j_b = s_{\tau(b)}$. Vậy các cặp dãy tương ứng một đối một với các bộ ba gồm $\rho$, $\tau$ và $s$.

Một đơn thức $x_{s_1}^{\gamma_1} \cdots x_{s_m}^{\gamma_m}$ với $s_1 < \dots < s_m$ xác định $s$ và hợp thành $\gamma$ của nó. Do đó hệ số của nó trong $M_\alpha M_\beta$ là số cách trộn có chồng $(\rho, \tau)$ với $\gamma(\rho, \tau) = \gamma$. Số này chỉ phụ thuộc vào $\gamma$. Điều này chứng minh @eq:qsym-product và chỉ ra rằng $M_\alpha M_\beta$ là tựa đối xứng bậc $\lvert \alpha \rvert + \lvert \beta \rvert$.

Giờ cho $f, g \in \operatorname{QSym}$. Theo phần 1 của @prop:qsym-bases, mỗi hàm là một tổ hợp $\mathbb{Z}$-tuyến tính của các hàm $M_\alpha$. Tổng này hữu hạn, vì với mỗi cỡ không vượt quá cận của bậc chỉ có hữu hạn hợp thành. Tích là song tuyến tính, nên $fg$ là một tổ hợp hữu hạn của các tích $M_\alpha M_\beta$, và nó tựa đối xứng. Ngoài ra $1 = M_\varnothing$ thuộc $\operatorname{QSym}$, và $-f$ cũng vậy.
:::

Với $\alpha = (1)$ và $\beta = (2)$, ba cách trộn có chồng ở trên cho

$$ M_1 M_2 = M_{12} + M_{21} + M_3 . $$

Ở vế trái, $(x_1 + x_2 + \cdots)(x_1^2 + x_2^2 + \cdots)$ chứa mỗi đơn thức $x_1 x_2^2$, $x_2 x_1^2$ và $x_1^3$ một lần, và đây là các số hạng đầu tiên của ba hàm ở vế phải. Gói dựng các cách trộn có chồng theo chỗ đầu tiên của chúng. Chỗ đó chứa phần đầu tiên của $\alpha$, phần đầu tiên của $\beta$, hoặc cả hai.

```go file=examples/D6/quasi/quasi.go region=quasi-shuffle
add(a[0], quasiShuffles(a[1:], b))
add(b[0], quasiShuffles(a, b[1:]))
add(a[0]+b[0], quasiShuffles(a[1:], b[1:]))
```

::: check chk:qsym-ring
1. Viết $m_{31}$ và $m_{22}$ theo cơ sở $M_\alpha$.
2. Những hợp thành nào mịn hơn $(2, 2)$? Viết $F_{22}$ theo cơ sở $M_\alpha$.
3. Liệt kê các cách trộn có chồng của $(1)$ và $(1)$, và tìm $M_1 M_1$.
:::
