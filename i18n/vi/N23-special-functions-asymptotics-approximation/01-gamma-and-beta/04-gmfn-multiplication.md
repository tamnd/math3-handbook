---
title: "Công thức nhân Gauss"
source: content/N23-special-functions-asymptotics-approximation/01-gamma-and-beta/04-gmfn-multiplication.md
source_hash: "28588592"
translator: agent
reviewed_by: ""
---

## Công thức

Công thức nhân đôi Legendre (@thm:gz-duplication) viết tích $\Gamma(z) \Gamma(z + \frac12)$ qua $\Gamma(2z)$. Gauss đã tìm ra công thức cho $m$ thừa số cách đều nhau. Định lý Bohr-Mollerup cho một chứng minh ngắn: ta viết ra một hàm thỏa mãn các giả thiết của định lý, và khi đó hàm này phải là $\Gamma$.

::: theorem thm:gmfn-multiplication (Công thức nhân Gauss) {lean="none: Mathlib chỉ có trường hợp m = 2"}
Cho $m \ge 1$ là một số nguyên, và cho $z \in \mathbb{C}$ sao cho $mz$ không thuộc $\{0, -1, -2, \dots\}$. Khi đó
$$ \prod_{k=0}^{m-1} \Gamma \Big( z + \frac km \Big) = (2\pi)^{\frac{m-1}{2}} \, m^{\frac12 - mz} \, \Gamma(mz) . $$ {#eq:gmfn-multiplication}
:::

Đây là **công thức nhân Gauss**. Số $z + \frac km$ là một số nguyên $\le 0$ với một $k$ nào đó thỏa mãn $0 \le k < m$ khi và chỉ khi $mz$ là một số nguyên $\le 0$. Vậy định lý loại trừ đúng các cực điểm của các thừa số ở vế trái, và đó cũng là các cực điểm của vế phải.

Chứng minh cần một hằng số, và ta tính hằng số này trước.

::: lemma lem:gmfn-sine-product (Một tích các sin) {lean="none: Mathlib không có tích này"}
Với mỗi số nguyên $m \ge 1$, $\displaystyle \prod_{k=1}^{m-1} \sin \frac{\pi k}{m} = \frac{m}{2^{m-1}}$.
:::

::: proof
Đặt $\omega = e^{2\pi i/m}$. Các nghiệm của $w^m - 1$ là $m$ số khác nhau $\omega^k$ với $0 \le k < m$. Ta chia $w^m - 1 = \prod_{k=0}^{m-1} (w - \omega^k)$ cho $w - 1$ và được $1 + w + \dots + w^{m-1} = \prod_{k=1}^{m-1} (w - \omega^k)$. Tại $w = 1$ đẳng thức này trở thành $m = \prod_{k=1}^{m-1} (1 - \omega^k)$. Vì $|1 - e^{i\theta}| = 2 |\sin \frac\theta2|$, môđun của thừa số thứ $k$ là $2 \sin \frac{\pi k}{m} > 0$.
:::

::: proof (của @thm:gmfn-multiplication)
*Hàm cần xét.* Với $x > 0$ đặt
$$ f(x) = (2\pi)^{\frac{1-m}{2}} \, m^{x - \frac12} \prod_{k=0}^{m-1} \Gamma \Big( \frac{x + k}{m} \Big) . $$
Ta chỉ ra rằng $f = \Gamma$. Với $x = mz$, đây là @eq:gmfn-multiplication với $z > 0$.

*Quy tắc.* Trong $f(x + 1)$ các đối số là $\frac{x + 1}{m}, \dots, \frac{x + m}{m}$. So với $f(x)$, đối số $\frac xm$ được thay bằng $\frac xm + 1$, và các đối số khác vẫn như cũ. Vậy tích được nhân thêm thừa số $\frac xm$, lũy thừa của $m$ được nhân thêm thừa số $m$, và $f(x + 1) = x f(x)$.

*Tính lồi.* Hàm $\ln f$ là tổng của một hằng số, một hàm tuyến tính của $x$, và các hàm $\ln \Gamma(\frac{x + k}{m})$. Các hàm này lồi theo @prop:gmfn-gamma-log-convex, vì một hàm lồi của một hàm tuyến tính là hàm lồi. Vậy $f$ lồi loga.

*Giá trị tại 1.* Ta có $f(1) = (2\pi)^{(1-m)/2} m^{1/2} P$ với $P = \prod_{k=1}^{m} \Gamma(\frac km) = \prod_{k=1}^{m-1} \Gamma(\frac km)$. Các số $\frac km$ và $1 - \frac km$ chạy qua cùng một tập. Vậy công thức phản xạ và @lem:gmfn-sine-product cho
$$ P^2 = \prod_{k=1}^{m-1} \Gamma \Big( \frac km \Big) \Gamma \Big( 1 - \frac km \Big) = \prod_{k=1}^{m-1} \frac{\pi}{\sin (\pi k/m)} = \frac{(2\pi)^{m-1}}{m} . $$ {#eq:gmfn-multiplication-constant}
Vì $P > 0$, điều này cho $f(1) = 1$. Theo @thm:gmfn-bohr-mollerup, $f = \Gamma$ trên $(0, \infty)$.

*Số phức.* Cả hai vế của @eq:gmfn-multiplication chỉnh hình trên tập tất cả các $z$ sao cho $mz \notin \{0, -1, -2, \dots\}$. Tập này mở và liên thông, và hai vế trùng nhau với $z > 0$. Định lý đồng nhất (@thm:cif-identity) cho thấy công thức đúng trên cả tập này.
:::

Với $m = 1$ công thức không nói gì, và với $m = 2$ đó là công thức nhân đôi. Đạo hàm lôgarit của @eq:gmfn-multiplication là một công thức cho [[digamma-function|hàm digamma]]:
$$ \psi(mz) = \ln m + \frac1m \sum_{k=0}^{m-1} \psi \Big( z + \frac km \Big) , \qquad mz \notin \{0, -1, -2, \dots\} . $$ {#eq:gmfn-digamma-multiplication}

::: example ex:gmfn-multiplication-check (Một phép thử với ba thừa số)
Lấy $m = 3$ và $z = 0.7$. Vế trái là $\Gamma(0.7) \, \Gamma(1.0333\ldots) \, \Gamma(1.3666\ldots) = 1.2980553 \cdot 0.9818260 \cdot 0.8895933$. Vế phải là $2\pi \cdot 3^{-1.6} \cdot \Gamma(2.1)$. Một phép tính với 30 chữ số cho $1.1337550119$ ở cả hai vế. Với $m = 3$ và $z = 1$ công thức nói rằng $\Gamma(\frac43) \, \Gamma(\frac53) = 2\pi \cdot 3^{-5/2} \cdot 2 = \frac{4\pi}{9 \sqrt3}$. Kết quả này phù hợp với công thức phản xạ, vì $\Gamma(\frac43) \Gamma(\frac53) = \frac13 \cdot \frac23 \cdot \Gamma(\frac13) \Gamma(\frac23)$ và $\Gamma(\frac13) \Gamma(\frac23) = \frac{2\pi}{\sqrt3}$.
:::

## Tích vô hạn của các hàm hữu tỉ

Tích Wallis $\prod_{n \ge 1} \frac{4n^2}{4n^2 - 1} = \frac\pi2$ có các thừa số là các hàm hữu tỉ của $n$. Định lý tiếp theo tính được mọi tích thuộc loại này mà hội tụ tuyệt đối. Hàm $1/\Gamma$ là hàm nguyên, và các không điểm của nó là các điểm $0, -1, -2, \dots$. Tại các điểm này ta hiểu $1/\Gamma$ bằng 0.

::: theorem thm:gmfn-rational-product (Tích của các hàm hữu tỉ) {lean="none: Mathlib không có phát biểu nào về các tích thuộc loại này"}
Cho $a_1, \dots, a_r$ và $b_1, \dots, b_r$ là các số phức với $\sum_i a_i = \sum_i b_i$, và giả sử không có $b_i$ nào thuộc $\{0, -1, -2, \dots\}$. Khi đó
$$ \prod_{n=0}^{\infty} \, \prod_{i=1}^{r} \frac{n + a_i}{n + b_i} = \prod_{i=1}^{r} \frac{\Gamma(b_i)}{\Gamma(a_i)} , $$ {#eq:gmfn-rational-product}
và tích vô hạn theo $n$ hội tụ tuyệt đối.
:::

::: proof
*Sự hội tụ.* Hai đa thức $\prod_i (n + a_i)$ và $\prod_i (n + b_i)$ theo $n$ có cùng hệ số của $n^r$ và cùng hệ số của $n^{r-1}$. Vậy hiệu của chúng có bậc không vượt quá $r - 2$ (hiệu bằng 0 với $r = 1$). Thừa số thứ $n$ là $1 + c_n$ trong đó $|c_n| \le C/n^2$ với $n \ge 1$, còn $C$ là một hằng số phụ thuộc vào các $a_i$ và $b_i$. Tích hội tụ tuyệt đối (@thm:ent-product-convergence).

*Giá trị.* Với mỗi $w \in \mathbb{C}$, công thức giới hạn của Gauss (@eq:gz-gauss) cho
$$ \frac{1}{N! \, N^w} \prod_{n=0}^{N} (n + w) \longrightarrow \frac{1}{\Gamma(w)} \qquad (N \to \infty) . $$ {#eq:gmfn-gauss-inverse}
Nếu $w$ là một trong các điểm $0, -1, -2, \dots$, thì vế trái bằng 0 với $N \ge |w|$, và điều này phù hợp với vế phải. Ta lấy tích của các thương này với $w = a_1, \dots, a_r$ và chia cho tích ứng với $w = b_1, \dots, b_r$. Các giới hạn của mẫu số khác 0. Các giai thừa triệt tiêu, và các lũy thừa của $N$ cũng triệt tiêu, vì $N^{\sum a_i} = N^{\sum b_i}$. Phần còn lại là tích riêng của @eq:gmfn-rational-product, và giới hạn của nó là $\prod_i \Gamma(b_i)/\Gamma(a_i)$.
:::

Giả thiết về các tổng là cần thiết để giới hạn là một số khác 0. Nếu $s = \sum_i a_i - \sum_i b_i$, thì cùng chứng minh đó cho thấy rằng các tích riêng, chia cho $N^s$, tiến tới vế phải của @eq:gmfn-rational-product.

::: example ex:gmfn-rational-products (Ba tích)
1. Lấy $a = (\frac14, \frac34)$ và $b = (\frac12, \frac12)$. Cả hai tổng bằng 1. Theo công thức phản xạ,
$$ \prod_{n=0}^{\infty} \frac{(n + \frac14)(n + \frac34)}{(n + \frac12)^2} = \frac{\Gamma(\frac12)^2}{\Gamma(\frac14) \Gamma(\frac34)} = \frac{\pi}{\pi / \sin \frac\pi4} = \frac{1}{\sqrt2} . $$
2. Tích Wallis là $\prod_{n \ge 0} \frac{(n + 1)^2}{(n + \frac12)(n + \frac32)} = \Gamma(\frac12) \Gamma(\frac32) = \frac\pi2$.
3. Lấy $a = (1 + i, 1 - i)$ và $b = (1, 1)$. Khi đó $\prod_{n \ge 1} \big( 1 + \frac{1}{n^2} \big) = \frac{1}{\Gamma(1 + i) \Gamma(1 - i)}$. Vì $\Gamma(1 + i) = i \, \Gamma(i)$, công thức phản xạ tại $z = i$ cho giá trị $\frac{\sin \pi i}{\pi i} = \frac{\sinh \pi}{\pi} = 3.6760779$. Kết quả này phù hợp với tích của hàm sin (@thm:ent-sine-product).
:::

::: check chk:gmfn-multiplication
1. Viết giá trị của $\Gamma(\frac14) \Gamma(\frac12) \Gamma(\frac34)$ từ @eq:gmfn-multiplication-constant và kiểm tra lại bằng công thức phản xạ.
2. Tích $\prod_{n \ge 0} \frac{(n + 1)(n + 2)}{(n + \frac12)(n + \frac32)}$ có hội tụ tới một giới hạn hữu hạn hay không?
3. Tìm $\prod_{n \ge 0} \frac{(n - 2)(n + 5)}{(n + 1)(n + 2)}$ bằng hai cách.
:::
