---
title: Hiệu quả
source: content/P2-statistics/08-rank-permutation-tests/08-perm-efficiency.md
source_hash: "7bed9f4c"
translator: agent
reviewed_by: ""
---

Một kiểm định hạng giữ được mức của nó với mọi phân phối liên tục. Nó mất bao nhiêu lực khi dữ liệu là chuẩn, và nó được gì khi dữ liệu không chuẩn? Mục này đo phần mất mát bằng một tỉ số các cỡ mẫu và chứng minh rằng với kiểm định Wilcoxon so với kiểm định $t$, phần mất mát này không bao giờ lớn.

## Hiệu quả tương đối tiệm cận

Xét một bài toán một mẫu với mật độ $f(x - \theta)$, trong đó $f$ đối xứng quanh 0 với phương sai $\sigma^2$, và kiểm định $H_0 : \theta = 0$ với $\theta > 0$. Có thể so sánh hai kiểm định ở mức $\alpha$ qua các cỡ mẫu chúng cần để đạt cùng [[power-function|lực]] tại cùng một giả thuyết đối. Với một giả thuyết đối cố định, cả hai lực đều tiến về 1, nên phép so sánh dùng các giả thuyết đối tiến gần $H_0$ khi $n$ tăng.

::: definition def:perm-are (Hiệu quả tương đối tiệm cận) {lean="none: định nghĩa dùng một giới hạn của các cỡ mẫu nhỏ nhất trên mọi mức, mọi power và mọi dãy giả thuyết đối; môđun không có họ kiểm định cùng với hàm power của chúng"}
Cố định $\alpha$ và một lực $\beta \in (\alpha, 1)$. Với các giả thuyết đối $\theta_\nu \to 0$, cho $n_1(\nu)$ và $n_2(\nu)$ là các cỡ mẫu nhỏ nhất để kiểm định 1 và kiểm định 2 ở mức $\alpha$ đạt lực $\beta$ tại $\theta_\nu$. **Hiệu quả tương đối tiệm cận** của kiểm định 2 so với kiểm định 1 là giới hạn của $\frac{n_1(\nu)}{n_2(\nu)}$, khi giới hạn này tồn tại và không phụ thuộc vào $\alpha$, $\beta$ và dãy $\theta_\nu$.
:::

Một hiệu quả 0.9 có nghĩa là kiểm định 2 cần khoảng $\frac{1}{0.9} = 1.11$ lần số quan sát của kiểm định 1. Phương pháp của Pitman tính nó từ trung bình và phương sai của các thống kê [@vandervaart1998, Chapter 14]. Giả sử một kiểm định bác bỏ khi $T_n$ lớn, và gần $\theta = 0$, $\sqrt n \, (T_n - \mu(\theta))/\tau(\theta)$ tiến về phân phối chuẩn tắc, đủ đều theo $\theta$, với $\mu$ khả vi và $\tau$ liên tục. Độ hiệu nghiệm của kiểm định là $e = \frac{\mu'(0)^2}{\tau(0)^2}$, và hiệu quả của kiểm định 2 so với kiểm định 1 là $\frac{e_2}{e_1}$. Ta dùng kết quả này mà không chứng minh.

::: proposition prop:perm-are-sign (Hiệu quả của kiểm định dấu) {lean="none: dựa trên def:perm-are"}
Cho $f$ liên tục tại 0 với $f(0) > 0$. Hiệu quả của kiểm định dấu so với [[t-test|kiểm định t]] (@prop:hyt-t-test) là $4 \sigma^2 f(0)^2$. Với phân phối chuẩn, nó bằng $\frac{2}{\pi} = 0.637$.
:::

::: proof
Với kiểm định $t$, lấy $T_n = \bar X$: $\mu(\theta) = \theta$ và $\tau = \sigma$, nên $e_t = \frac{1}{\sigma^2}$. Thay $\sigma$ bằng độ lệch chuẩn mẫu không làm thay đổi giới hạn, theo định lý Slutsky (@thm:sdist-slutsky). Với kiểm định dấu, lấy $T_n = \frac Sn$, một trung bình của các hàm chỉ thị $1\{X_i > 0\}$: $\mu(\theta) = P_\theta(X > 0) = \int_{-\theta}^\infty f(x) \, dx$, nên $\mu'(0) = f(0)$, và $\tau(0) = \frac12$. Vậy $e_s = 4 f(0)^2$, và tỉ số là $4 \sigma^2 f(0)^2$. Với phân phối chuẩn, $f(0) = \frac{1}{\sigma \sqrt{2\pi}}$ cho $\frac{4}{2\pi}$.
:::

Vậy với dữ liệu chuẩn, kiểm định dấu cần khoảng $\frac{\pi}{2} = 1.57$ lần số quan sát của kiểm định $t$. Với phân phối Laplace $f(x) = \frac12 e^{-|x|}$, có $\sigma^2 = 2$ và $f(0) = \frac12$, hiệu quả bằng 2.

Với kiểm định hạng có dấu, cùng phương pháp cho độ hiệu nghiệm $12 \bigl(\int f^2\bigr)^2$, và hiệu quả so với kiểm định $t$ là
$$ e_{W, t}(f) = 12 \, \sigma^2 \Bigl( \int_{-\infty}^\infty f(x)^2 \, dx \Bigr)^2 . $$ {#eq:perm-are-wilcoxon}
Cùng giá trị này đúng với kiểm định tổng hạng so với [[two-sample-t-test|kiểm định t hai mẫu]] (@prop:hyt-two-sample) [@hodges1956]. Với phân phối chuẩn, $\int f^2 = \frac{1}{2 \sigma \sqrt \pi}$, nên $e_{W,t} = \frac{3}{\pi} = 0.955$. Với phân phối Laplace, nó bằng 1.5, và với [[cauchy-distribution|phân phối Cauchy]], kiểm định $t$ thất bại và hiệu quả là vô hạn.

## Cận của Hodges và Lehmann

::: theorem thm:perm-hodges-lehmann-bound (Hiệu quả của kiểm định Wilcoxon ít nhất là 0.864)
Với mọi mật độ $f$ có phương sai hữu hạn $\sigma^2 > 0$,
$$ 12 \, \sigma^2 \Bigl(\int f^2\Bigr)^2 \ge \frac{108}{125} = 0.864 , $$
với dấu bằng khi $f(x) = \frac{3}{20\sqrt5} (5 - x^2)$ trên $[-\sqrt5, \sqrt5]$ và bằng 0 ở ngoài.
:::

::: proof
Tịnh tiến $f$ không làm thay đổi $\int f^2$ hay $\sigma^2$, và $f_c(x) = \frac1c f(\frac xc)$ có $\int f_c^2 = \frac1c \int f^2$ và phương sai $c^2 \sigma^2$. Vậy vế trái không thay đổi dưới các phép biến đổi này, và ta có thể giả sử $f$ có trung bình 0 và phương sai 1. Khi đó $\int f = 1$ và $\int x^2 f = 1$.

Cho $a = \frac{3}{20\sqrt5}$, $g(x) = a(5 - x^2)$ với mọi $x$, và $h = \max(g, 0)$, mật độ trong phát biểu. Với mọi $x$, $(f - h)^2 \ge 0$ cho $f^2 \ge 2fh - h^2$, và $f \ge 0$ cùng với $h \ge g$ cho $fh \ge fg$. Do đó
$$ \int f^2 \ge 2 \int f g - \int h^2 = 2a(5 - 1) - \int h^2 = \frac{6}{5\sqrt5} - \int h^2 . $$
Tích phân trực tiếp cho $\int h^2 = a^2 \int_{-\sqrt5}^{\sqrt5} (5 - x^2)^2 \, dx = a^2 \cdot \frac{80\sqrt5}{3} = \frac{3}{5\sqrt5}$. Vậy $\int f^2 \ge \frac{3}{5\sqrt5}$, và $12 (\int f^2)^2 \ge 12 \cdot \frac{9}{125} = \frac{108}{125}$. Với $f = h$, mọi bước đều là đẳng thức, và $h$ có phương sai 1.
:::

::: lean thm:perm-hodges-lehmann-bound
:::

Hodges và Lehmann chứng minh cận này năm 1956 [@hodges1956]. Trong trường hợp xấu nhất, kiểm định Wilcoxon cần $\frac{125}{108} = 1.16$ lần số quan sát của kiểm định $t$, và với đuôi nặng nó có thể cần ít hơn nhiều. Kiểm định dấu không có cận dưới như vậy: với phân phối đều, $4 \sigma^2 f(0)^2 = \frac13$.

## Lực bằng mô phỏng

Hiệu quả là một giới hạn cho các phép tịnh tiến nhỏ và các mẫu lớn. @fig:perm-power tính lực với $n = 20$ bằng mô phỏng. Với dữ liệu chuẩn, kiểm định $t$ và kiểm định Wilcoxon gần nhau (lực 0.56 và 0.54 tại phép tịnh tiến 0.5), và kiểm định dấu tụt lại phía sau (0.39). Với dữ liệu Cauchy, thứ tự đảo ngược: tại phép tịnh tiến 1, kiểm định $t$ có lực 0.18, kiểm định Wilcoxon 0.51 và kiểm định dấu 0.62. Phân phối Cauchy có $4 f(0)^2 = \frac{4}{\pi^2}$ so với $12 (\int f^2)^2 = \frac{3}{\pi^2}$ của kiểm định Wilcoxon, nên ở đó kiểm định dấu tốt hơn trong hai kiểm định.

::: figure fig:perm-power {fig=p2-perm-power width=0.82}
Lực của các kiểm định một mẫu hai phía ở mức 0.05 với $n = 20$ và một phép tịnh tiến $\theta$, từ 2000 mẫu tại mỗi $\theta$ (hạt giống 85). Các đường cong là kiểm định $t$ (nét liền), kiểm định hạng có dấu Wilcoxon (nét đứt) và kiểm định dấu (nét chấm). (a) Dữ liệu chuẩn. (b) Dữ liệu Cauchy.
:::

Các kiểm định hạng tốn ít khi dữ liệu là chuẩn và bảo vệ trước các đuôi nặng. Đó là lý lẽ ủng hộ chúng mà các con số của mục này đưa ra.

::: check chk:perm-efficiency
1. Nếu hiệu quả của kiểm định 2 so với kiểm định 1 là 0.637, kiểm định 2 cần khoảng bao nhiêu quan sát khi kiểm định 1 cần 100?
2. Tìm hiệu quả của kiểm định dấu so với kiểm định $t$ với mật độ logistic $f(x) = \frac{e^{-x}}{(1 + e^{-x})^2}$, có phương sai $\frac{\pi^2}{3}$.
3. Vì sao chứng minh của @thm:perm-hodges-lehmann-bound cần $h \ge g$ mà không chỉ cần $h = g$ trên $[-\sqrt5, \sqrt5]$?
:::
