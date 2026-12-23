---
title: "Một sợi dây dao động"
source: content/N7-functional-analysis/10-compact-spectral-theorem/01-cst-examples.md
source_hash: "8611e023"
translator: agent
reviewed_by: ""
---

Một sợi dây độ dài $1$ được cố định ở hai đầu. Một mode dao động là một chuyển động giữ nguyên hình dạng $u(x)$ và chỉ thay đổi độ lớn, như $u(x) \cos(\omega t)$. Theo phương trình sóng, hình dạng này là nghiệm của
$$ -u'' = \lambda u , \qquad u(0) = u(1) = 0 , $$
với $\lambda = \omega^2$ trong một hệ đơn vị thích hợp. Các nghiệm khác $0$ là các bội của $\sin(n \pi x)$, với $\lambda = n^2 \pi^2$ cho $n = 1, 2, \ldots$. Đó là các mode của @fig:cst-opening.

## Sợi dây như một phương trình tích phân

Toán tử $K$ của Chương 3 là toán tử tích phân trên $L^2[0, 1]$ với nhân $\min(x, y) - x y$. Với $f$ liên tục, hàm $K f$ là nghiệm của $-u'' = f$ với $u(0) = u(1) = 0$ (@sec:bop-examples). Vậy $K$ là nghịch đảo của toán tử vi phân, và bài toán trị riêng của sợi dây trở thành một bài toán trị riêng cho $K$.

::: proposition prop:cst-string (Sợi dây và toán tử $K$)
Cho $\lambda \in \mathbb{C}$, và cho $u$ là một hàm liên tục trên $[0, 1]$. Khi đó $u$ khả vi liên tục hai lần với $-u'' = \lambda u$ và $u(0) = u(1) = 0$ khi và chỉ khi $u = \lambda K u$.
:::

::: proof
Giả sử $u$ là nghiệm của bài toán. Hàm $f = \lambda u$ liên tục, và cả $u$ lẫn $K f$ đều là nghiệm của $-w'' = f$ với $w(0) = w(1) = 0$. Hiệu $d$ của chúng có $d'' = 0$, nên nó là hàm tuyến tính, và nó triệt tiêu tại $0$ và $1$. Vậy $u = K f = \lambda K u$. Ngược lại, cho $u = \lambda K u$. Khi đó $u = K(\lambda u)$ với $\lambda u$ liên tục, nên $u$ khả vi liên tục hai lần, $-u'' = \lambda u$, và $u(0) = u(1) = 0$.
:::

::: lean prop:cst-string
:::

Với $\lambda \ne 0$, đẳng thức $u = \lambda K u$ nói rằng $K u = \mu u$ với $\mu = 1/\lambda$. Mục 9.6 đã tìm mọi trị riêng của $K$ theo cách này: $\mu_n = 1/(n^2 \pi^2)$, và không gian riêng của $\mu_n$ được sinh bởi $\sin(n \pi x)$. @fig:cst-eigenvalues vẽ chúng trên đường thẳng thực. Chúng dương, giảm dần và dần tới $0$, một điểm nằm trong $\sigma(K)$ nhưng không phải là trị riêng.

::: figure fig:cst-eigenvalues {fig=n7-cst-eigenvalues width=0.8}
Các trị riêng $\mu_n = 1/(n^2 \pi^2)$ của $K$ với $n = 1, \dots, 12$, vẽ thành các chấm trên đường thẳng thực, ba trị riêng đầu tiên có ghi nhãn.
:::

## Ma trận và kế hoạch

Cho một ma trận đối xứng thực cỡ $n \times n$, ký hiệu là $A$. Khi đó có một cơ sở trực chuẩn $v_1, \dots, v_n$ gồm các vectơ riêng, với các trị riêng thực $\alpha_1, \dots, \alpha_n$. Đây là [[spectral-decomposition|phân tích phổ]] của ma trận đối xứng trong A1 (@thm:spectral-real). Trong cơ sở này, ma trận có dạng đường chéo:
$$ A x = \sum_{k=1}^{n} \alpha_k \langle v_k, x \rangle \, v_k . $$
A2 mở rộng điều này cho các toán tử chuẩn tắc (@thm:spec-complex). Các chứng minh dùng số chiều: đa thức đặc trưng có một nghiệm, hoặc $\langle x, A x \rangle$ đạt cực đại trên mặt cầu đơn vị compact.

Với $K$, cùng công thức đó sẽ là
$$ K f = \sum_{n=1}^{\infty} \frac{1}{n^2 \pi^2} \, \langle e_n, f \rangle \, e_n , \qquad e_n(x) = \sqrt2 \sin(n \pi x) . $$ {#eq:cst-string-expansion}
Với $f = 1$, các hệ số $\langle e_n, 1 \rangle = \sqrt2 \big( 1 - (-1)^n \big) / (n \pi)$ triệt tiêu với $n$ chẵn, và $K 1 = \frac12 x (1 - x)$ là nghiệm của $-u'' = 1$. Vậy công thức khẳng định rằng
$$ \frac{x (1 - x)}{2} = \frac{4}{\pi^3} \Big( \sin \pi x + \frac{\sin 3 \pi x}{27} + \frac{\sin 5 \pi x}{125} + \cdots \Big) . $$
Tại $x = \frac12$, đây là tổng đúng $1 - \frac{1}{27} + \frac{1}{125} - \cdots = \frac{\pi^3}{32}$. Mục 10.2 chứng minh @eq:cst-string-expansion cho mọi $f$, và cho mọi toán tử tự liên hợp compact.

Số chiều vô hạn gây ra hai cái giá. Mặt cầu đơn vị không compact, nên $\langle x, T x \rangle$ có thể không đạt cận trên đúng của nó, và tính compact của toán tử phải thay thế cho tính compact của mặt cầu. Một toán tử cũng có thể không có trị riêng nào, như $V$ và $M$ cho thấy (Mục 8.1). Các Mục 10.2 đến 10.4 chứng minh định lý và các hệ quả của nó, và các Mục 10.5 đến 10.8 áp dụng chúng cho các toán tử tích phân và cho N4.

::: check chk:cst-examples
1. Tìm mọi $\lambda$ sao cho $-u'' = \lambda u$ có một nghiệm $u \ne 0$ với $u(0) = 0$ và $u'(1) = 0$, và cho các nghiệm đó.
2. Hàm $u(x) = \sin(\pi x) + \sin(2 \pi x)$ có phải là một vectơ riêng của $K$ không? Hãy dùng @prop:cst-string.
3. Số hạng đầu tiên của chuỗi cho $K 1$ tại $x = \frac12$ là $4/\pi^3$. Nó cách $\frac18$ bao xa, và vì sao nó lớn hơn?
:::
