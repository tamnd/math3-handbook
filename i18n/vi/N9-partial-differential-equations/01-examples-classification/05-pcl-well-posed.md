---
title: Dữ kiện và bài toán đặt chỉnh
source: content/N9-partial-differential-equations/01-examples-classification/05-pcl-well-posed.md
source_hash: "3f7af5a5"
translator: agent
reviewed_by: ""
---

## Ba kiểu dữ kiện

Cho $U$ là một tập mở bị chặn trong $\mathbb{R}^n$ có biên thuộc lớp $C^1$ và pháp tuyến đơn vị hướng ra ngoài $\nu$. Dữ kiện Dirichlet cho các giá trị của $u$ trên $\partial U$. Dữ kiện Neumann cho đạo hàm theo pháp tuyến $\partial_\nu u$ trên $\partial U$. [[dirichlet-problem|Bài toán Dirichlet]] cho phương trình Laplace đòi tìm một hàm điều hòa với dữ kiện Dirichlet cho trước.

Với một phương trình cấp $m$, dữ kiện Cauchy cho $u$ và mọi đạo hàm theo pháp tuyến cấp nhỏ hơn $m$ trên một mặt $S$. Với $m = 2$, chúng cho $u$ và $\partial_\nu u$. **Bài toán Cauchy** đòi tìm một nghiệm gần $S$ với dữ kiện Cauchy cho trước. Với một phương trình vi phân thường, mặt là một điểm, và bài toán Cauchy là [[initial-value-problem|bài toán giá trị ban đầu]]. Khi $S$ là tập $t = 0$ và phương trình có cấp $m$ theo $t$, dữ kiện là $u$, $u_t$, ..., $\partial_t^{m-1} u$ tại thời điểm $0$. Với phương trình truyền nhiệt, cấp theo $t$ là $1$, và người ta vẫn nói bài toán Cauchy dù chỉ có $u(x, 0) = g(x)$ được cho. @fig:pcl-data vẽ dữ kiện phù hợp với mỗi loại, như các Chương 3 đến 6 chứng minh.

::: figure fig:pcl-data {fig=n9-pcl-data width=0.95}
Nơi dữ kiện được cho với mỗi loại. (a) Phương trình Laplace: một điều kiện trên toàn bộ biên. (b) Phương trình truyền nhiệt trên một khoảng: $u$ tại $t = 0$ và một điều kiện tại mỗi đầu mút. (c) Phương trình sóng trên một khoảng: $u$ và $u_t$ tại $t = 0$ và một điều kiện tại mỗi đầu mút.
:::

::: definition def:pcl-well-posed (Bài toán đặt chỉnh)
Một bài toán gồm một phương trình, một tập $X$ các dữ kiện và một tập $Y$ các hàm trong đó ta tìm nghiệm. Trên $X$ và $Y$ có cho một khoảng cách. Bài toán là một **bài toán đặt chỉnh** nếu:

1. với mỗi $g \in X$ có một nghiệm $u \in Y$;
2. với mỗi $g \in X$ có nhiều nhất một nghiệm trong $Y$;
3. nghiệm phụ thuộc liên tục vào dữ kiện: nếu $g_n \to g$ trong $X$ thì các nghiệm thỏa mãn $u_n \to u$ trong $Y$.
:::

::: lean def:pcl-well-posed
:::

Hadamard đòi hỏi hai tính chất đầu năm 1902 [@hadamard1902], và các bài giảng của ông bàn đến tính chất thứ ba [@hadamard1923]. Dữ kiện đo được có sai số, và một chương trình làm tròn các số. Không có tính chất thứ ba, nghiệm tính được có thể chẳng liên quan gì đến nghiệm đúng. Một khẳng định rằng một bài toán đặt chỉnh phải nêu rõ $X$ và $Y$.

::: example ex:pcl-neumann (Một bài toán không có tính duy nhất)
Xét $\Delta u = 0$ trong $U$ với $\partial_\nu u = h$ trên $\partial U$. Nếu $u$ là một nghiệm thì $u + C$ cũng vậy với mỗi hằng số $C$, và tính chất thứ hai không thỏa mãn. Tính chất thứ nhất cũng không thỏa mãn. Theo định lý divergence, $\int_{\partial U} h \, dS = \int_U \Delta u \, dx = 0$ với một nghiệm thuộc lớp $C^2$ đến tận biên. Vậy không có nghiệm như thế khi $\int_{\partial U} h \, dS \ne 0$.
:::

::: example ex:pcl-heat-circle (Phương trình truyền nhiệt trên đường tròn)
Gọi $X$ là tập các hàm thực liên tục trên đường tròn có chuỗi Fourier hội tụ tuyệt đối, với khoảng cách $\max |f - g|$. Gọi $Y$ là tập các hàm liên tục bị chặn trên $\mathbb{T} \times [0, \infty)$ thỏa mãn $u_t = u_{\theta\theta}$ với $t > 0$, với khoảng cách $\sup |u - v|$. Theo @thm:fwrk-heat, với mỗi $f \in X$ có đúng một nghiệm. Theo phần 3 của định lý đó, nghiệm bị chặn bởi $\max |f|$. Cũng phần đó, áp dụng cho $f - g$, cho $\sup |u - v| \le \max |f - g|$. Vậy bài toán đặt chỉnh.
:::

## Ví dụ Hadamard

Xét phương trình Laplace trong mặt phẳng với dữ kiện Cauchy trên đường thẳng $y = 0$:
$$ u_{xx} + u_{yy} = 0 , \qquad u(x, 0) = 0 , \qquad u_y(x, 0) = g(x) . $$ {#eq:pcl-hadamard-problem}
Đường thẳng này không đặc trưng, nên theo @prop:pcl-cauchy-data dữ kiện phù hợp với phương trình.

::: proposition prop:pcl-hadamard (Ví dụ Hadamard) {lean="none: thư viện này chỉ có việc các hàm này giải bài toán, chưa có việc bài toán không đặt chỉnh"}
Với $n \ge 1$, đặt $g_n(x) = e^{-\sqrt n} \sin nx$ và
$$ u_n(x, y) = \frac{e^{-\sqrt n}}{n} \sin nx \, \sinh ny . $$

1. Hàm $u_n$ là nghiệm của @eq:pcl-hadamard-problem với $g = g_n$ trên toàn mặt phẳng.
2. Với mỗi $k \ge 0$, $\sup_x |g_n^{(k)}(x)| \to 0$ khi $n \to \infty$.
3. Với mỗi $y \ne 0$, $\sup_x |u_n(x, y)| \to \infty$ khi $n \to \infty$.

Cho $X$ chứa $0$ và mọi $g_n$, với một khoảng cách dùng các chuẩn sup của $g$ và của hữu hạn đạo hàm. Cho $Y$ chứa $0$ và mọi $u_n$, và cho sự hội tụ trong $Y$ kéo theo sự hội tụ đều trên một đường thẳng $y = y_0$ với $0 < |y_0| < \delta$. Khi đó bài toán Cauchy @eq:pcl-hadamard-problem trên dải $|y| < \delta$ đặt không chỉnh.
:::

::: proof
Phần 1. Ta có $(u_n)_{xx} = -n^2 u_n$ và $(u_n)_{yy} = n^2 u_n$. Ngoài ra $\sinh 0 = 0$, và $(u_n)_y = e^{-\sqrt n} \sin nx \cosh ny$ bằng $g_n$ tại $y = 0$.

Phần 2. Đạo hàm $g_n^{(k)}$ bằng $\pm n^k e^{-\sqrt n}$ nhân $\sin nx$ hoặc $\cos nx$. Vậy giá trị tuyệt đối lớn nhất của nó là $n^k e^{-\sqrt n}$, và số này tiến về $0$, vì với $s = \sqrt n$ nó bằng $s^{2k} e^{-s}$.

Phần 3. Giá trị lớn nhất theo $x$ là
$$ \sup_x |u_n(x, y)| = \frac{e^{-\sqrt n}}{n} \sinh n|y| = \frac{e^{n|y| - \sqrt n}}{2n} \big( 1 - e^{-2n|y|} \big) . $$ {#eq:pcl-hadamard-size}
Với $y \ne 0$ cố định, số mũ $n|y| - \sqrt n$ ít nhất bằng $n|y|/2$ khi $n$ lớn, và $e^{n|y|/2}/n \to \infty$.

Với khẳng định cuối, giả sử bài toán đặt chỉnh. Theo tính duy nhất, $u_n$ là nghiệm ứng với $g_n$, và $0$ là nghiệm ứng với $g = 0$. Theo phần 2, $g_n \to 0$ trong $X$. Vậy $u_n \to 0$ đều trên đường thẳng $y = y_0$, mâu thuẫn với phần 3.
:::

::: example ex:pcl-hadamard-numbers (Dữ kiện Hadamard với $n = 100$)
Với $n = 100$, dữ kiện có độ lớn $e^{-10} = 4.54 \cdot 10^{-5}$. Tại $y = 1$, nghiệm có độ lớn
$$ \frac{e^{-10}}{100} \sinh 100 = \frac{e^{90}}{200} \big( 1 - e^{-200} \big) = 6.10 \cdot 10^{36} . $$
Tại $y = 0.1$, nơi $e^{-10} \sinh 10$ gần bằng $\frac12$, độ lớn vẫn chỉ là $0.0050$. @fig:pcl-hadamard vẽ sự tăng theo $n$.
:::

::: figure fig:pcl-hadamard {fig=n9-pcl-hadamard width=0.75}
Độ lớn $e^{-\sqrt n}$ của dữ kiện và độ lớn @eq:pcl-hadamard-size của nghiệm tại $y = 1$, trên thang lôgarit. Tại $n = 100$, chúng là $4.5 \cdot 10^{-5}$ và $6.1 \cdot 10^{36}$.
:::

Sự tồn tại cũng không có. Nếu $g$ không giải tích thực, @eq:pcl-hadamard-problem không có nghiệm thuộc lớp $C^2$ trên một dải $0 \le y < \delta$ (@exr:pcl-hadamard-lectures).

## Phương trình truyền nhiệt ngược thời gian

Giả sử nhiệt độ của một thanh được biết tại thời điểm $T$. Tại thời điểm $0$ nó bằng bao nhiêu? Với $s = T - t$, phương trình truyền nhiệt $u_t = u_{xx}$ trở thành $u_s = -u_{xx}$. Nghiệm của nó với dữ kiện $\sin nx$ tại $s = 0$ là $e^{n^2 s} \sin nx$. Vậy một sai số có tần số $n$ tăng lên theo thừa số $e^{n^2 s}$, còn nhiều hơn trong ví dụ Hadamard. @exr:pcl-backward-heat làm chính xác điều này.

Việc tìm nguồn của một vụ ô nhiễm là một bài toán như vậy. Khi đó người ta cần thêm thông tin, chẳng hạn một cận cho nghiệm [@isakov2017].

::: check chk:pcl-well-posed
1. Những tính chất nào trong ba tính chất không thỏa mãn với $u_x = 0$ trên mặt phẳng với dữ kiện $u(x, 0) = g(x)$?
2. Trong @prop:pcl-hadamard, thay $e^{-\sqrt n}$ bằng $\frac1n$. Các phần 2 và 3 có còn đúng không?
3. Một chương trình giải @eq:pcl-hadamard-problem với sai số làm tròn cỡ $10^{-16}$. Khoảng $n$ bằng bao nhiêu thì sai số tại $y = 1$ có cỡ $1$?
:::
