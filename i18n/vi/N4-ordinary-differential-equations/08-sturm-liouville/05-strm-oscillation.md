---
title: "Định lý dao động"
source: content/N4-ordinary-differential-equations/08-sturm-liouville/05-strm-oscillation.md
source_hash: "7e63d8d1"
translator: agent
reviewed_by: ""
---

Góc của mục trước tăng từ $0$ tới vô cùng khi $\lambda$ chạy trên $\mathbb{R}$. Mỗi mức $\beta + (k - 1)\pi$ bị vượt qua đúng một lần, và mỗi lần vượt qua là một trị riêng. Điều này cho cùng một lúc sự tồn tại của các trị riêng, thứ tự của chúng và số không điểm của mỗi hàm riêng.

## Trị riêng và không điểm

::: theorem thm:strm-oscillation (Định lý dao động Sturm)
Một bài toán Sturm-Liouville chính quy có vô số trị riêng. Chúng là thực và đơn, và tạo thành một dãy
$$ \lambda_1 < \lambda_2 < \lambda_3 < \cdots , \qquad \lambda_k \to \infty . $$
Trị riêng $\lambda_k$ là nghiệm duy nhất của $\theta(b, \lambda) = \beta + (k - 1)\pi$, và mỗi hàm riêng ứng với $\lambda_k$ có đúng $k - 1$ không điểm trong khoảng mở $(a, b)$.
:::

::: proof
Theo @eq:strm-eigen-angle, $\lambda$ là một trị riêng đúng khi $\theta(b, \lambda) = \beta + j\pi$ với một số nguyên $j \ge 0$. Theo @prop:strm-pruefer-monotone, hàm $\lambda \mapsto \theta(b, \lambda)$ liên tục và tăng thực sự, với các giới hạn $0$ và $\infty$. Các mức $\beta + (k - 1)\pi$ với $k \ge 1$ là dương, nên theo định lý giá trị trung gian, mỗi mức được đạt tại đúng một $\lambda_k$, và $\lambda_1 < \lambda_2 < \cdots$ vì các mức tăng. Các $\lambda_k$ không bị chặn, vì $\theta(b, \cdot)$ hữu hạn tại mỗi $\lambda$. Không có trị riêng thực nào khác, và theo @thm:strm-real-orthogonal không có trị riêng phức nào. Chúng là đơn theo @prop:strm-simple.

Cho $y$ là hàm riêng ứng với $\lambda_k$ với góc $\theta = \theta(\cdot, \lambda_k)$. Các không điểm của nó trong $(a, b)$ là các điểm $t$ với $\theta(t) = j\pi$ cho một số nguyên $j$. Góc bắt đầu tại $\alpha < \pi$, nó đi qua mỗi mức $j\pi$ nhiều nhất một lần và chỉ theo chiều đi lên, và nó kết thúc tại $\theta(b) = \beta + (k - 1)\pi$. Vì $0 < \beta \le \pi$, ta có $(k - 1)\pi < \theta(b) \le k\pi$. Vậy $\theta$ đi qua các mức $\pi, 2\pi, \dots, (k - 1)\pi$ bên trong $(a, b)$ và không đi qua mức nào khác: nó không đi qua $0$ sau $a$, và nó chỉ đạt $k\pi$ khi $\beta = \pi$, và khi đó là tại $t = b$. Mỗi hàm riêng ứng với $\lambda_k$ là một bội của $y$, với cùng các không điểm.
:::

Định lý gọi tên các trị riêng qua các hàm riêng của chúng: hàm riêng thứ nhất không có không điểm nào bên trong, hàm riêng thứ hai có một không điểm, và cứ thế. Hàm riêng thứ nhất không đổi dấu, và nó là hình dạng của mode thấp nhất. Cách đếm này là nội dung bài báo năm 1836 của Sturm, bài báo đã tìm ra nó bằng định lý so sánh. Chứng minh ở đây, qua góc, là của Prüfer.

@fig:strm-eigenfunctions minh họa định lý cho một cái trống hình vành khuyên. Một màng nằm giữa hai đường tròn bán kính $1$ và $2$, cố định trên cả hai đường tròn, có các mode xuyên tâm $y(r)$ với $(r y')' + \lambda r y = 0$ và $y(1) = y(2) = 0$. Theo $t = r - 1$, đây là bài toán
$$ -\big( (1 + t) y' \big)' = \lambda (1 + t) y , \qquad y(0) = y(1) = 0 , $$
với $p = w = 1 + t$ và $q = 0$. Các nghiệm là tổ hợp của $J_0(\sqrt{\lambda} r)$ và $Y_0(\sqrt{\lambda} r)$ từ Chương 6, và không có công thức nào được biết cho các trị riêng. @alg:strm-pruefer-shoot cho $\lambda_1 = 9.7533$, $\lambda_2 = 39.3560$, $\lambda_3 = 88.7026$ và $\lambda_4 = 157.7894$.

::: figure fig:strm-eigenfunctions {fig=n4-strm-eigenfunctions width=1.0}
Bốn hàm riêng đầu tiên của $-((1 + t) y')' = \lambda (1 + t) y$ trên $[0, 1]$ với $y(0) = y(1) = 0$, tức là các mode xuyên tâm của một vành khuyên giữa các bán kính $1$ và $2$, với $k = 1$ (nét liền), $2$ (nét đứt), $3$ (chấm chấm) và $4$ (gạch chấm). Chúng có chuẩn có trọng bằng $1$, và hàm thứ $k$ có $k - 1$ không điểm bên trong khoảng. Các trị riêng của chúng là $9.7533$, $39.3560$, $88.7026$ và $157.7894$.
:::

Các trị riêng gần với các trị riêng của sợi dây, $(k\pi)^2 = 9.8696, 39.4784, 88.8264, 157.9137$. Các hiệu là $-0.116$, $-0.122$, $-0.124$, $-0.124$, và chúng dần tới $-\frac18$. Lý do là phép đổi biến $u = \sqrt{1 + t} \, y$, cũng là phép đổi biến đã cho @eq:frob-bessel-normal. Nó biến phương trình thành
$$ -u'' - \frac{1}{4 (1 + t)^2} \, u = \lambda u , \qquad u(0) = u(1) = 0 . $$
Đây là sợi dây với một thế nhỏ $q = -\frac{1}{4 (1 + t)^2}$. Với $k$ lớn, hàm riêng gần với $\sqrt2 \sin k\pi t$, và trị riêng dịch đi xấp xỉ giá trị trung bình của thế, $-\frac14 \int_0^1 \frac{dt}{(1 + t)^2} = -\frac18$.

## Sự tăng của các trị riêng

Các trị riêng tăng nhanh đến mức nào? Với sợi dây có độ dài $\ell$, $\lambda_k = (k\pi / \ell)^2$. Với một bài toán tổng quát, độ dài phải được đo theo đúng cách. Với biến mới $s = \int_a^t \sqrt{w / p} \, d\tau$ và một hàm mới $u = (p w)^{1/4} y$, phương trình có dạng $-u_{ss} + \tilde q \, u = \lambda u$ trên một khoảng có độ dài
$$ \ell = \int_a^b \sqrt{\frac{w(t)}{p(t)}} \, dt , $$
khi $p$ và $w$ thuộc lớp $C^2$. Đây là phép biến đổi Liouville của @exr:strm-liouville. So sánh góc với các góc của các phương trình hệ số hằng $u'' + (\lambda \pm C) u = 0$, trong đó $C$ là một chặn của $|\tilde q|$, khi đó cho thấy $\sqrt{\lambda_k}$ sai khác $k \pi / \ell$ một lượng bị chặn. Vậy
$$ \lambda_k = \Big( \frac{k \pi}{\ell} \Big)^2 \big( 1 + O(1/k) \big) , \qquad k \to \infty . $$ {#eq:strm-weyl}
Đây là trường hợp một chiều của định luật Weyl, mà N9 chứng minh cho toán tử Laplace của một miền. Với @ex:strm-euler, nó cho $\ell = \int_0^1 \frac{dt}{1 + t} = \ln 2$, và các trị riêng chính xác là $(k\pi / \ln 2)^2 + \frac14$. Với vành khuyên, $\ell = 1$.

@fig:strm-weyl kiểm tra định luật trên một bài toán có cả ba hệ số và một điều kiện loại ba:
$$ -\big( (1 + t) y' \big)' + t \, y = \lambda y , \qquad y(0) = 0 , \quad y'(1) + y(1) = 0 . $$
Ở đây $\ell = \int_0^1 (1 + t)^{-1/2} \, dt = 2 (\sqrt2 - 1) = 0.8284$, và điều kiện tại $t = 1$ là $\cos\beta \, y(1) - 2 \sin\beta \, y'(1) = 0$ với $\cot\beta = -2$. Các trị riêng đầu tiên là $6.6374$, $35.7098$, $93.2728$, $179.5706$ và $294.6239$. Hình bên phải cho thấy số hạng tiếp theo của định luật. Độ lệch $\ell \sqrt{\lambda_k} / \pi - k$ dần tới $-\frac12$, chứ không tới $0$. Với $\lambda$ lớn, đạo hàm $y'(1)$ có độ lớn cỡ $\sqrt{\lambda}$ nhân với $y$, nên số hạng $y(1)$ trong điều kiện ngày càng ít quan trọng. Điều kiện tác động như $y'(1) = 0$, và với sợi dây với $y(0) = 0$ và $y'(\ell) = 0$, các trị riêng là $\big( (k - \frac12) \pi / \ell \big)^2$.

::: figure fig:strm-weyl {fig=n4-strm-weyl width=1.0}
Các trị riêng của $-((1 + t) y')' + t y = \lambda y$ trên $[0, 1]$ với $y(0) = 0$ và $y'(1) + y(1) = 0$. Bên trái: $\lambda_k$ với $k = 1, \dots, 12$ (các chấm) và số hạng $(k \pi / \ell)^2$ của định luật @eq:strm-weyl (nét đứt), với $\ell = 2(\sqrt2 - 1)$. Bên phải: độ lệch $\ell \sqrt{\lambda_k} / \pi - k$, đi từ $-0.32$ tại $k = 1$ về phía $-\frac12$ (nét đứt). Nó bằng $-0.490$ tại $k = 12$.
:::

## Hai hệ quả

Hàm riêng thứ nhất không có không điểm nào trong $(a, b)$, và mọi hàm riêng khác đều có. Điều này cho một phép thử cho trị riêng nhỏ nhất: nếu $\lambda$ có một hàm riêng không có không điểm nào trong $(a, b)$ thì $\lambda = \lambda_1$. Với các bài toán có $q \ge 0$, $\alpha \in [0, \frac{\pi}{2}]$ và $\beta \in [\frac{\pi}{2}, \pi]$, mọi trị riêng đều ít nhất bằng $0$, như @exr:strm-lower-bound chỉ ra. Cùng với định lý dao động, điều này cho biết các trị riêng nằm ở đâu trên đường thẳng.

Các không điểm của các hàm riêng liên tiếp xen kẽ nhau: giữa hai không điểm liên tiếp của $y_k$ có một không điểm của $y_{k + 1}$. Với các điều kiện Dirichlet, ở đây các đầu mút $a$ và $b$ được tính là không điểm. Điều này suy ra từ @thm:strm-comparison, vì $y_{k+1}$ là nghiệm của phương trình với hệ số lớn hơn $\lambda_{k+1} w - q$. @exr:strm-interlace-modes yêu cầu các chi tiết, và @fig:strm-eigenfunctions cho thấy mô hình này.

::: check chk:strm-oscillation
1. Hàm riêng thứ năm của bài toán vành khuyên có bao nhiêu không điểm trong $(0, 1)$?
2. Tính $\ell$ cho $-y'' = \lambda (1 + t)^2 y$ trên $[0, 1]$ với $y(0) = y(1) = 0$, và dự đoán $\lambda_{10}$ từ @eq:strm-weyl.
3. Một bài toán chính quy có một hàm riêng với đúng hai không điểm trong $(a, b)$. Nó ứng với trị riêng nào?
:::
