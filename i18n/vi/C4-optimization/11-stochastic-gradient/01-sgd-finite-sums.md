---
title: "Tổng hữu hạn và gradient ngẫu nhiên"
source: content/C4-optimization/11-stochastic-gradient/01-sgd-finite-sums.md
source_hash: "b71f045a"
translator: agent
reviewed_by: ""
---

Phần lớn các bài toán khớp một mô hình với dữ liệu có cùng một dạng: hàm cần cực tiểu là một trung bình trên dữ liệu, với một số hạng cho mỗi mẫu.

## Tổng hữu hạn

::: definition def:sgd-finite-sum (Bài toán tổng hữu hạn)
Một **bài toán tổng hữu hạn** là bài toán cực tiểu hóa
$$ f(x) = \frac1n \sum_{i=1}^n f_i(x) $$ {#eq:sgd-finite-sum}
trên $x \in \mathbb{R}^d$, trong đó mỗi số hạng $f_i \colon \mathbb{R}^d \to \mathbb{R}$ khả vi. Ta viết $x^*$ cho một điểm cực tiểu và $f^* = f(x^*)$.
:::

::: lean def:sgd-finite-sum
:::

Gradient của $f$ là trung bình các gradient của các số hạng, $\nabla f(x) = \frac1n \sum_i \nabla f_i(x)$. Vậy một gradient của $f$ tốn $n$ gradient của các số hạng. Ta đếm công việc của mọi phương pháp trong chương này bằng số gradient của các số hạng. Một *lượt* qua dữ liệu gồm $n$ gradient như vậy, bằng chi phí của một gradient của $f$.

Bình phương tối thiểu là một tổng hữu hạn. Cho $a_1, \dots, a_n \in \mathbb{R}^d$ là các hàng của một ma trận $A$ và $b \in \mathbb{R}^n$. Khi đó
$$ f(x) = \frac{1}{2n} \lVert Ax - b \rVert^2 = \frac1n \sum_{i=1}^n \frac12 \big( \langle a_i, x \rangle - b_i \big)^2 , \qquad \nabla f_i(x) = \big( \langle a_i, x \rangle - b_i \big) a_i . $$
Ma trận Hesse của $f$ là $A^{\mathsf T} A / n$, nên $f$ là L-trơn với $L = \lambda_{\max}(A^{\mathsf T} A)/n$. Số hạng $f_i$ có ma trận Hesse $a_i a_i^{\mathsf T}$ và là L-trơn với hằng số $\lVert a_i \rVert^2$. Bài toán của @fig:sgd-opening có $n = 1000$ hàng trong $\mathbb{R}^{10}$, $L = 0.341$ và $\mu = 0.0208$, trị riêng nhỏ nhất của ma trận Hesse.

Trường hợp tổng quát là **cực tiểu hóa rủi ro thực nghiệm**. Ta có các mẫu $(a_i, y_i)$ với $i = 1, \dots, n$, một mô hình với các tham số $x$, và một hàm mất mát $\ell(x; a, y) \ge 0$ đo sai số của mô hình trên mẫu $(a, y)$. Rủi ro thực nghiệm là mất mát trung bình $\frac1n \sum_i \ell(x; a_i, y_i)$, một tổng hữu hạn với $f_i(x) = \ell(x; a_i, y_i)$. Một số hạng phạt như $\frac{\lambda}{2} \lVert x \rVert^2$ có thể được đưa vào mỗi số hạng.

## Gradient ngẫu nhiên

::: definition def:sgd-stochastic-gradient (Gradient ngẫu nhiên)
Cho $f$ là một tổng hữu hạn @eq:sgd-finite-sum, và cho chỉ số $i$ phân phối đều trên $\{1, \dots, n\}$, tức là mỗi chỉ số có xác suất $1/n$. **Gradient ngẫu nhiên** của $f$ tại $x$ là [[random-variable-school|biến ngẫu nhiên]] $\nabla f_i(x)$. Phương sai của nó tại $x$ là
$$ \sigma^2(x) = \frac1n \sum_{i=1}^n \lVert \nabla f_i(x) - \nabla f(x) \rVert^2 . $$ {#eq:sgd-variance}
:::

::: lean def:sgd-stochastic-gradient
:::

Gradient ngẫu nhiên tốn một gradient của một số hạng. Nó là một vectơ ngẫu nhiên, và ta viết $\mathbb{E}$ cho [[expected-value|giá trị kỳ vọng]] theo chỉ số ngẫu nhiên, hoặc về sau theo mọi chỉ số ngẫu nhiên của một lần chạy.

::: proposition prop:sgd-unbiased (Gradient ngẫu nhiên là không chệch)
Với mỗi $x$, $\mathbb{E}\, \nabla f_i(x) = \nabla f(x)$ và
$$ \mathbb{E} \lVert \nabla f_i(x) - \nabla f(x) \rVert^2 = \sigma^2(x) = \frac1n \sum_{i=1}^n \lVert \nabla f_i(x) \rVert^2 - \lVert \nabla f(x) \rVert^2 . $$ {#eq:sgd-variance-shortcut}
:::

::: proof
Mỗi chỉ số có xác suất $1/n$, nên $\mathbb{E}\, \nabla f_i(x) = \frac1n \sum_i \nabla f_i(x)$, và đại lượng này là $\nabla f(x)$. Đẳng thức thứ nhất của @eq:sgd-variance-shortcut chính là định nghĩa @eq:sgd-variance. Với đẳng thức thứ hai, khai triển $\lVert \nabla f_i(x) - \nabla f(x) \rVert^2 = \lVert \nabla f_i(x) \rVert^2 - 2 \langle \nabla f_i(x), \nabla f(x) \rangle + \lVert \nabla f(x) \rVert^2$ rồi lấy trung bình theo $i$. Theo phần thứ nhất, số hạng ở giữa có trung bình $-2 \lVert \nabla f(x) \rVert^2$. Đây là quy tắc rút gọn $\operatorname{Var} X = \mathbb{E} X^2 - (\mathbb{E} X)^2$ của @thm:rvr-shortcut, áp dụng cho từng thành phần rồi cộng lại.
:::

::: lean prop:sgd-unbiased
:::

Vậy gradient ngẫu nhiên đúng theo trung bình: nó là một ước lượng không chệch của $\nabla f(x)$. Sai số của nó được đo bởi $\sigma^2(x)$. Tại một điểm cực tiểu $\nabla f(x^*) = 0$, và @eq:sgd-variance-shortcut cho $\sigma^2(x^*) = \frac1n \sum_i \lVert \nabla f_i(x^*) \rVert^2$. Đại lượng này dương trừ khi $\nabla f_i(x^*) = 0$ với mọi $i$, điều xảy ra khi một bài toán bình phương tối thiểu khớp chính xác mọi hàng của nó.

Cho $a_1, \dots, a_n$ là các số và $f_i(x) = \frac12 (x - a_i)^2$ trên $\mathbb{R}$. Khi đó $f(x) = \frac{1}{2n} \sum_i (x - a_i)^2$ đạt cực tiểu tại trung bình $\bar a = \frac1n \sum_i a_i$, và $\nabla f_i(x) - \nabla f(x) = \bar a - a_i$. Vậy $\sigma^2(x) = \frac1n \sum_i (a_i - \bar a)^2$ với mọi $x$: phương sai của gradient ngẫu nhiên là phương sai $\sigma^2$ của các số đó, như nhau tại mọi điểm. Ta gọi bài toán này là *ví dụ trung bình*.

::: check chk:sgd-finite-sums
Lấy ví dụ trung bình với các số $0, 1, 5$. Tìm $\bar a$ và $\sigma^2$. Tại $x = 1$, liệt kê ba gradient ngẫu nhiên và kiểm tra @prop:sgd-unbiased và @eq:sgd-variance-shortcut. Số hạng nào kéo mạnh nhất tại $x = \bar a$?
:::

## Hồi quy logistic

Cho các mẫu là $(a_i, y_i)$ với $a_i \in \mathbb{R}^d$ và các nhãn $y_i \in \{-1, 1\}$. Một mô hình tuyến tính dự đoán nhãn $\operatorname{sign} \langle a, x \rangle$. Hồi quy logistic gán cho mỗi nhãn một xác suất: nhãn $y$ của $a$ có xác suất $1/(1 + e^{-y \langle a, x \rangle})$. Đây là [[logistic-function|hàm logistic]] của S24 tại $y \langle a, x \rangle$ (@def:twf-logistic), và xác suất của hai nhãn cộng lại bằng $1$ theo @prop:twf-logistic. Đại lượng $m = y \langle a, x \rangle$ là lề của mẫu. Nó dương khi mô hình dự đoán đúng nhãn, và lớn khi mô hình dự đoán đúng một cách tự tin.

::: definition def:sgd-logistic-loss (Hàm mất mát logistic)
**Hàm mất mát logistic** của lề $m$ là $\ell(m) = \log(1 + e^{-m})$. Hồi quy logistic với số hạng phạt $\lambda \ge 0$ cực tiểu hóa tổng hữu hạn
$$ f(x) = \frac1n \sum_{i=1}^n f_i(x) , \qquad f_i(x) = \log\big( 1 + e^{-y_i \langle a_i, x \rangle} \big) + \frac{\lambda}{2} \lVert x \rVert^2 . $$ {#eq:sgd-logistic}
:::

::: lean def:sgd-logistic-loss
:::

Mất mát $\ell(m)$ là âm của lôgarit xác suất của nhãn đúng. Vậy, với $\lambda = 0$, hồi quy logistic chọn các tham số làm cho các nhãn quan sát được có xác suất lớn nhất. @fig:sgd-logistic so sánh nó với hàm mất mát đếm số lỗi và với hàm mất mát bản lề $\max(0, 1 - m)$ của máy vectơ hỗ trợ. Hàm đếm số lỗi có đạo hàm $0$ ở mọi nơi nó khả vi, nên các phương pháp gradient không dùng được nó. Hàm mất mát logistic là một cận lồi trơn cho nó, sai khác một hệ số $1/\log 2$.

::: figure fig:sgd-logistic {fig=c4-sgd-logistic width=1}
Ba hàm mất mát theo lề $m = y \langle a, x \rangle$. Hàm mất mát đếm số lỗi bằng $1$ với $m \le 0$ và bằng $0$ với $m > 0$. Hàm mất mát bản lề $\max(0, 1 - m)$ lồi với một góc tại $m = 1$. Hàm mất mát logistic $\log(1 + e^{-m})$ lồi và trơn, bằng $\log 2 = 0.693$ tại $m = 0$ với độ dốc $-\frac12$ tại đó. Nó nằm trên $\max(0, -m)$, và cao hơn hàm đó không quá $\log 2$.
:::

::: proposition prop:sgd-logistic-gradient (Gradient của hàm mất mát logistic)
Hàm mất mát logistic có các đạo hàm $\ell'(m) = -1/(1 + e^{m})$ và $\ell''(m) = 1/\big((1 + e^m)(1 + e^{-m})\big)$, với $0 < \ell''(m) \le \frac14$. Với $m_i = y_i \langle a_i, x \rangle$, các số hạng của @eq:sgd-logistic có
$$ \nabla f_i(x) = -\frac{y_i}{1 + e^{m_i}} \, a_i + \lambda x , \qquad \nabla^2 f_i(x) = \ell''(m_i) \, a_i a_i^{\mathsf T} + \lambda I . $$ {#eq:sgd-logistic-gradient}
:::

::: proof
Đạo hàm của $\log(1 + e^{-m})$ là $-e^{-m}/(1 + e^{-m}) = -1/(1 + e^m)$. Đạo hàm của biểu thức này là $e^m/(1 + e^m)^2$, bằng $1/\big((1 + e^m)(1 + e^{-m})\big)$. Mẫu số là $2 + e^m + e^{-m} \ge 4$, nên $0 < \ell''(m) \le \frac14$. Theo quy tắc dây chuyền, gradient của $\ell(y_i \langle a_i, x \rangle)$ là $\ell'(m_i) y_i a_i$, và ma trận Hesse của nó là $\ell''(m_i) y_i^2 a_i a_i^{\mathsf T}$ với $y_i^2 = 1$. Số hạng phạt cộng thêm $\lambda x$ và $\lambda I$.
:::

::: lean prop:sgd-logistic-gradient
:::

Gradient của một số hạng là một bội của $a_i$, cộng với phần của số hạng phạt. Một mẫu có lề lớn chỉ dịch chuyển $x$ một chút.

::: proposition prop:sgd-logistic-convex (Hồi quy logistic là lồi và trơn) {lean="none: hằng số trơn của tổng cần giá trị riêng lớn nhất của một ma trận, điều dài để liên hệ với tính trơn trong Lean"}
Mỗi số hạng $f_i$ của @eq:sgd-logistic là lồi và L-trơn với hằng số $\lVert a_i \rVert^2/4 + \lambda$. Tổng $f$ là L-trơn với $L = \lambda_{\max}(A^{\mathsf T} A)/(4n) + \lambda$, trong đó $A$ có các hàng $a_i$. Khi $\lambda > 0$, mỗi $f_i$ và cả $f$ đều lồi mạnh với môđun $\lambda$.
:::

::: proof
Với một vectơ đơn vị $u$, $u^{\mathsf T} a_i a_i^{\mathsf T} u = \langle a_i, u \rangle^2 \le \lVert a_i \rVert^2$. Vậy @eq:sgd-logistic-gradient cho $\lambda I \preceq \nabla^2 f_i(x) \preceq (\lVert a_i \rVert^2/4 + \lambda) I$. Trung bình của các ma trận Hesse thỏa mãn $\nabla^2 f(x) \preceq \frac{1}{4n} \sum_i a_i a_i^{\mathsf T} + \lambda I = \frac{1}{4n} A^{\mathsf T} A + \lambda I$. Tính lồi suy ra từ @prop:cvxf-hessian-test, còn tính trơn và tính lồi mạnh suy ra từ @prop:cvxf-hessian-bounds.
:::

Cận $\frac14$ cho $\ell''$ chỉ đạt được tại $m = 0$, và $\ell''(m)$ nhỏ khi lề lớn. Vậy tính lồi mạnh đến từ số hạng phạt, và $\lambda$ thường nhỏ. Bài toán logistic của @fig:sgd-svrg có $n = 1000$ mẫu trong $\mathbb{R}^{10}$ và $\lambda = 10^{-3}$. Các hằng số của nó là $L = 0.0839$ cho $f$ và $L_{\max} = \max_i \lVert a_i \rVert^2/4 + \lambda = 0.552$ cho các số hạng, và $\mu \ge \lambda = 10^{-3}$.

::: check chk:sgd-logistic
Lấy một mẫu với $a = (1, 2)$ và $y = -1$, và cho $\lambda = 0$. Tại $x = (1, 0)$, tính lề, mất mát và gradient theo @eq:sgd-logistic-gradient. Một bước nhỏ theo chiều ngược của gradient làm tăng hay làm giảm lề?
:::
