---
title: "Từ 10^15 đến một bảng nhỏ"
source: content/T8-diophantine-approximation/06-linear-forms-in-logarithms/07-dbak-reduction.md
source_hash: "894d1dd9"
translator: agent
reviewed_by: ""
---

Các chữ số của số Fibonacci $F_{10} = 55$ bằng nhau. Có số nào lớn hơn với tính chất này không? Định lý Matveev sẽ để lại phạm vi $n < 10^{15}$. Phạm vi này quá lớn để tìm trực tiếp, nhưng một phép tính với một liên phân số thay nó bằng $n \leq 82$.

Viết $\lVert x\rVert$ cho khoảng cách từ $x$ đến số nguyên gần nhất.

::: lemma lem:dbak-reduction (Phép rút gọn) {lean="none: not in the pinned Mathlib"}
Cho $\tau$, $\nu$, $A$, $B$, $M$ là các số thực với $A > 0$, $B > 1$ và $M \geq 1$. Cho $q \geq 1$ là một số nguyên với
$$ \varepsilon = \lVert\nu q\rVert - M\lVert\tau q\rVert > 0 . $$ {#eq:dbak-epsilon}
Khi đó không có các số nguyên $m$ và $n$ nào với
$$ \lvert n\tau - m + \nu\rvert < AB^{-n} \qquad\text{và}\qquad \max\Bigl(0, \frac{\log(Aq/\varepsilon)}{\log B}\Bigr) \leq n \leq M . $$ {#eq:dbak-reduction}
:::

::: proof
Cho $0 \leq n \leq M$, và giả sử $\lvert n\tau - m + \nu\rvert < AB^{-n}$. Cho $p$ là một số nguyên với $\lvert\tau q - p\rvert = \lVert\tau q\rVert$. Khi đó
$$ q(n\tau - m + \nu) = n(\tau q - p) + \nu q + (np - mq) . $$
Dấu ngoặc cuối là một số nguyên, nên $\lvert\nu q + np - mq\rvert \geq \lVert\nu q\rVert$. Do đó
$$ qAB^{-n} > \lVert\nu q\rVert - n\lVert\tau q\rVert \geq \lVert\nu q\rVert - M\lVert\tau q\rVert = \varepsilon . $$
Vậy $B^n < Aq/\varepsilon$, và $n < \log(Aq/\varepsilon)/\log B$.
:::

Bước này là **phép rút gọn Baker-Davenport**. Baker và Davenport tìm ra nó năm 1969 [@bakerdavenport1969], còn dạng với $\varepsilon$ là của Dujella và Pethő [@dujellapetho1998]. Ta tìm $q$ bằng cách nào? Lấy mẫu số $q > 6M$ của một phân số hội tụ của $\tau$. Khi đó $\lVert\tau q\rVert < \frac1q$ (@thm:cfr-error), nên $M\lVert\tau q\rVert < \frac16$. Nếu $\lVert\nu q\rVert \geq \frac16$, bổ đề áp dụng được. Nếu $\varepsilon \leq 0$, ta thử phân số hội tụ tiếp theo. Cận mới cho $n$ khoảng bằng $\log M/\log B$: một bước lấy lôgarit của cận. Một trường hợp nhỏ ở trong @fig:dbak-reduction.

::: figure fig:dbak-reduction {fig=t8-dbak-reduction width=0.85}
Bổ đề cho các số của @ex:dbak-fibonacci với $c = 3$, nhưng với $M = 100$ và $q = 445$. Các điểm là khoảng cách từ $q(n\tau + \nu)$ đến số nguyên gần nhất. Chúng nằm trong dải có nửa bề rộng $M\lVert\tau q\rVert$ quanh mức $\lVert\nu q\rVert$. Một nghiệm cần một điểm nằm dưới đường cong $qAB^{-n}$. Kể từ $n = 19$, đường cong nằm dưới dải.
:::

Bổ đề không bao giờ áp dụng được nếu $\nu = a + b\tau$ với các số nguyên nhỏ $a, b$ (@exr:dbak-reduction-fails). Với $\nu = 0$, các thương riêng của $\tau$ cho câu trả lời. Chương trình của mục này làm việc với các khoảng có đầu mút cho bởi những số nguyên chính xác, nên mỗi bất đẳng thức đều được chứng minh.

## Các số Fibonacci có các chữ số bằng nhau

::: example ex:dbak-fibonacci (Số 55 là lớn nhất)
Theo @thm:dbak-matveev (phát biểu mà không chứng minh) và @lem:dbak-reduction, các số Fibonacci duy nhất có các chữ số thập phân bằng nhau là $0, 1, 2, 3, 5, 8$ và $55$. Ta dùng bốn bước của @fig:dbak-pipeline.

*Dạng tuyến tính.* Cho $F_n = c\,\frac{10^m - 1}9$ với một chữ số $1 \leq c \leq 9$ và $n \geq 13$. Ta có $\sqrt5F_n = \varphi^n - \psi^n$ với $\psi = -1/\varphi$. Đặt
$$ \Gamma = \varphi^n10^{-m}\frac{9}{c\sqrt5} - 1 = 10^{-m}\Bigl(\frac{9\psi^n}{c\sqrt5} - 1\Bigr) . $$ {#eq:dbak-fibonacci}
Vì $\frac9{\sqrt5}\varphi^{-13} < 0.01$, dấu ngoặc âm, nên $\Gamma \neq 0$ và $\lvert\Gamma\rvert < 1.01 \cdot 10^{-m}$. Từ $F_n < 10^m$ ta được $\varphi^n < \sqrt5 \cdot 10^m + 1$, và do đó $\lvert\Gamma\rvert < 2.3\,\varphi^{-n}$.

*Cận ban đầu.* Lấy $K = \mathbb{Q}(\sqrt5)$, $d = 2$, và các số $\varphi$, $10$ và $\frac9{c\sqrt5}$ với các số mũ $n$, $-m$ và $1$. Do $10^{m-1} \leq F_n < \varphi^n$, ta có $m \leq n$, và được phép lấy $B = n$. Hai độ cao đầu cho $A_1 = \log\varphi$ và $A_2 = 2\log10$. Bình phương của số thứ ba là $\frac{81}{5c^2}$. Vậy theo @eq:dbak-height-rational, $2h$ là $\log\max(u, w)$ đối với phân số này, viết ở dạng tối giản $\frac uw$. Giá trị lớn nhất là $\log320$, với $c = 8$. Theo phần 3 của @prop:dbak-height-rules, $\lvert\log\alpha\rvert \leq d\,h(\alpha)$, nên được phép lấy $A_3 = \log320$. Ở đây @thm:dbak-matveev cho
$$ n\log\varphi - \log2.3 < -\log\lvert\Gamma\rvert < 1.24 \cdot 10^{13}(1 + \log n) . $$
Điều này sai với $n \geq 10^{15}$. Vậy $n < 10^{15}$.

*Phép rút gọn.* Cho $\tau = \frac{\log\varphi}{\log10} = 0.208987\ldots$ và $\nu = \log\frac9{c\sqrt5}/\log10$. Vì $\lvert\Gamma\rvert < 0.005$, số $\Lambda = \log(1 + \Gamma)$ có $\lvert\Lambda\rvert < 2.4\,\varphi^{-n}$, và sau khi chia cho $\log10$, ta được
$$ \lvert n\tau - m + \nu\rvert < 2\varphi^{-n} . $$
Ta dùng @lem:dbak-reduction với $M = 10^{15}$, $A = 2$ và $B = \varphi$. Phân số hội tụ đầu tiên của $\tau = [0; 4, 1, 3, 1, 1, 1, 6, 4, 2, \dots]$ có mẫu số lớn hơn $6M$ có $q = 9146274886090674$. Với chín chữ số, $\varepsilon$ nằm giữa $0.120$ ($c = 7$) và $0.485$. Vậy $n \leq 82$ trong cả chín trường hợp.

*Bảng.* Chương trình tính $F_{13}, \dots, F_{82}$. Không số nào có các chữ số bằng nhau. Trong các số $F_0, \dots, F_{12}$ có $0, 1, 1, 2, 3, 5, 8$ và $55$.
:::

::: figure fig:dbak-pipeline {fig=t8-dbak-pipeline width=0.95}
Bốn bước cho các số Fibonacci. Chỉ có cận ban đầu dùng một định lý mà quyển sách này phát biểu mà không chứng minh.
:::

Luca chứng minh điều này năm 2000 bằng một cách sơ cấp, với các đồng dư thức [@luca2000]. Cách dùng lôgarit tổng quát hơn, và @exr:dbak-alternating dùng lại nó.

## Các phương trình của Baker và Davenport

::: example ex:dbak-davenport (Hai phương trình có một ẩn chung)
Theo @thm:dbak-matveev (phát biểu mà không chứng minh) và @lem:dbak-reduction, chỉ có hai số nguyên dương $x$ để $3x^2 - 2 = y^2$ và $8x^2 - 7 = z^2$ có nghiệm nguyên $y$ và $z$, đó là $x = 1$ và $x = 11$.

*Hai dãy số.* Cho $x, y, z > 0$. Khi đó $w = y + x\sqrt3$ thỏa mãn $w(y - x\sqrt3) = -2$. Nhân $w$ với một lũy thừa của $2 + \sqrt3$, số có chuẩn bằng $1$, cho đến khi nó nằm trong $(\sqrt3 - 1, \sqrt3 + 1]$. Thương của hai đầu mút là $2 + \sqrt3$, nên làm được điều này. Số $x$ mới là $\frac{1}{2\sqrt3}(w + \frac2w)$. Hàm lồi này của $w$ bằng $1$ tại cả hai đầu mút và dương, nên $x = 1$, và $w = \sqrt3 + 1$. Do đó $w$ ban đầu là $(1 + \sqrt3)(2 + \sqrt3)^m$, và $m \geq 0$ vì $w \geq 1 + \sqrt3$. Bằng cách tương tự, có thể đưa $z + x\sqrt8$ vào $[\sqrt8 - 1, 5 + 2\sqrt8)$ bằng một lũy thừa của $3 + \sqrt8$. Ở đó $x < 2$, và do đó $z + x\sqrt8 = (\pm1 + \sqrt8)(3 + \sqrt8)^k$ với $k \geq 0$.

*Dạng tuyến tính.* Cho $P = \frac1{\sqrt3}(y + x\sqrt3)$ và $Q = \frac1{\sqrt8}(z + x\sqrt8)$. Cả hai phương trình cho $2x$, cụ thể là
$$ P + \frac{2}{3P} = 2x = Q + \frac{7}{8Q} . $$ {#eq:dbak-two-sequences}
Hàm $t + \frac2{3t}$ tăng với $t \geq 1$, và $P > 1$. Nếu $P \leq Q$, vế trái không quá $Q + \frac2{3Q}$, và số này quá nhỏ. Vậy $P > Q$ và $P - Q < \frac7{8Q}$. Cho $m \geq 1$. Khi đó $x \geq 3$, và suy ra $Q > 0.96P$. Với $\Lambda = \log\frac PQ$, ta được
$$ 0 < \Lambda < \frac PQ - 1 < \frac{7}{8Q^2} < 0.385\,(2 + \sqrt3)^{-2m} . $$
Ở đây $\Lambda = m\log(2 + \sqrt3) - k\log(3 + \sqrt8) + \log\alpha_3$ với $\alpha_3 = \frac{(1 + \sqrt3)\sqrt8}{\sqrt3(\sqrt8 \pm 1)}$, và $k \leq m$ do $Q < P$.

*Cận ban đầu.* Mọi số đều nằm trong $\mathbb{Q}(\sqrt2, \sqrt3)$, nên $d = 4$. Các độ cao của hai phần tử khả nghịch cho $A_1 = 2\log(2 + \sqrt3)$ và $A_2 = 2\log(3 + \sqrt8)$. Các số $1 + \frac1{\sqrt3}$ và $1 \pm \frac1{\sqrt8}$ có các đa thức $3x^2 - 6x + 2$ và $8x^2 - 16x + 7$ với các độ đo Mahler $3 + \sqrt3$ và $8 + \sqrt8$. Vậy được phép lấy $A_3 = 2\log(3 + \sqrt3) + 2\log(8 + \sqrt8)$. Đối với $\Gamma = \frac PQ - 1$, @thm:dbak-matveev cho $2m\log(2 + \sqrt3) < 4 \cdot 10^{14}(1 + \log m)$, và do đó $m < 10^{16}$.

*Phép rút gọn.* Chia cho $\log(3 + \sqrt8)$ và lấy $A = 0.22$ và $B = (2 + \sqrt3)^2$. Với $q = 94729525691142289$, bổ đề cho $m \leq 14$ đối với dấu $+$ và $m \leq 15$ đối với dấu $-$. Bước thứ hai lấy các cận này làm $M$, với $q = 87$ và $q = 518$, và cho $m \leq 1$ và $m \leq 2$.

*Bảng.* Với $m = 0, 1, 2$, ta có $x = 1, 3, 11$, và $8x^2 - 7$ là $1$, $65$ và $961 = 31^2$.
:::

Tích của hai số bất kỳ trong các số $1, 3, 8, 120$ cộng với $1$ là một số chính phương. Nếu $N > 0$ có thể thay thế $120$, thì $N + 1 = x^2$, và $3x^2 - 2$ và $8x^2 - 7$ là các số chính phương. Vậy $x = 11$ và $N = 120$ [@bakerdavenport1969].

::: check chk:dbak-reduction
1. Cho $\varepsilon = 0.1$, $q = 1000$, $A = 2$ và $B = 10$. Những $n \leq M$ nào còn lại?
2. Vì sao $M\lVert\tau q\rVert$ phải nhỏ, và tính chất nào của các phân số hội tụ cho điều này?
3. Trong @ex:dbak-fibonacci, ta dùng $n \geq 13$ ở đâu?
:::
