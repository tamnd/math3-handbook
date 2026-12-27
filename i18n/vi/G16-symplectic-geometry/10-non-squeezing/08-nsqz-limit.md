---
title: "Giới hạn"
source: content/G16-symplectic-geometry/10-non-squeezing/08-nsqz-limit.md
source_hash: "467c5f00"
translator: agent
reviewed_by: ""
---

Với mỗi $N \ge 1$ ta có một quỹ đạo xấp xỉ $x_N$ với $\beta \le \Phi(x_N) \le \pi\rho^2$. Mục này cho $N$ tiến tới vô cực. Các vòng $x_N$ có một giới hạn, giới hạn là một quỹ đạo của $K$, và tác dụng của nó vẫn ít nhất là $\beta$. Khi đó cột mốc của cuốn sách này được chứng minh.

## Các cận không phụ thuộc vào $N$

::: lemma lem:nsqz-uniform (Các cận đều) {lean="none: depends on the critical points of the finite-dimensional problems"}
Cho $B_1 = \bigl(1 + 2(\pi + \varepsilon)/\kappa\bigr)B_0$. Với mọi $N \ge 1$ và mọi số thực $s$ và $t$
$$ \lVert x_N \rVert_2 \le \frac{B_0}\kappa , \qquad \lVert x_N' \rVert_2 \le B_1 , \qquad |x_N(t)| \le \frac{B_0}\kappa + B_1 , \qquad |x_N(t) - x_N(s)| \le B_1|t - s|^{1/2} . $$ {#eq:nsqz-uniform}
:::

::: proof
Cận thứ nhất là một phần của @lem:nsqz-gap. Theo @eq:nsqz-approximate ta có $ix_N' = P_N(\nabla K(x_N))$, và $P_N$ không làm cho chuẩn $\lVert \cdot \rVert_2$ lớn hơn. Theo phần 4 của @lem:nsqz-bounds, $|\nabla K(z)| \le 2(\pi + \varepsilon)|z| + B_0$. Vậy
$$ \lVert x_N' \rVert_2 \le \lVert \nabla K(x_N) \rVert_2 \le 2(\pi + \varepsilon)\lVert x_N \rVert_2 + B_0 \le B_1 . $$
Với $s < t \le s + 1$, bất đẳng thức Cauchy-Schwarz cho
$$ |x_N(t) - x_N(s)| \le \int_s^t|x_N'| \le (t - s)^{1/2}\lVert x_N' \rVert_2 \le B_1(t - s)^{1/2} . $$
Nếu $t - s > 1$, ta dời $s$ đi một số nguyên. Cuối cùng, một thời điểm $t_0$ nào đó có $|x_N(t_0)| \le \lVert x_N \rVert_2$, và mỗi $t$ có khoảng cách nhiều nhất là $1$ đến một $t_0 + j$ nào đó với $j$ nguyên. Điều này cho cận thứ ba.
:::

Ta dùng chuẩn $\lVert x_N' \rVert_2$ chứ không dùng giá trị lớn nhất của $|x_N'|$. Một phép chiếu $P_N$ có thể làm cho giá trị lớn nhất của một hàm liên tục lớn hơn, theo một thừa số tăng cùng với $N$. Với chuẩn $\lVert \cdot \rVert_2$ điều này không xảy ra, và cận có bậc $\frac12$ trong @eq:nsqz-uniform là đủ.

## Giới hạn là một quỹ đạo

::: proposition prop:nsqz-limit (Sự hội tụ) {lean="none: depends on the critical points of the finite-dimensional problems"}
Một dãy con của $(x_N)$ hội tụ đều đến một vòng trơn $x$ với $x' = X_K(x)$ và $\Phi(x) \ge \beta$.
:::

::: proof
*Một giới hạn đều.* Theo @lem:nsqz-uniform, $2n$ tọa độ thực của các $x_N$ bị chặn và đồng liên tục trên $[0, 1]$. Theo @thm:asc-arzela-ascoli, áp dụng lần lượt cho từng tọa độ, một dãy con hội tụ đều đến một $x$ liên tục. Vì $x_N(0) = x_N(1)$, $x$ là một vòng. Từ đây $N$ chạy qua dãy con này.

*Vế phải.* Đặt $g_N = \nabla K(x_N)$ và $g = \nabla K(x)$. Mọi vòng có các giá trị nằm trong cùng một hình cầu, và $\nabla K$ liên tục đều trên đó. Vậy $g_N \to g$ một cách đều. Ta khẳng định rằng $\lVert P_Ng_N - g \rVert_2 \to 0$. Ta có
$$ \lVert P_Ng_N - g \rVert_2 \le \lVert P_N(g_N - g) \rVert_2 + \lVert P_Ng - g \rVert_2 \le \lVert g_N - g \rVert_2 + \lVert P_Ng - g \rVert_2 . $$ {#eq:nsqz-projection-limit}
Số hạng thứ nhất tiến tới $0$. Với số hạng thứ hai, cho $\eta > 0$. Theo @cor:sw-trigonometric, áp dụng cho mỗi tọa độ phức của $g(\frac\theta{2\pi})$, có một tổng lượng giác $w \in E_{N_0}$ với $\lVert g - w \rVert_2 < \eta$. Với $N \ge N_0$ ta có $P_Nw = w$. Vậy $g - P_Ng$ là phần của $g - w$ trực giao với $E_N$, và chuẩn của nó nhỏ hơn $\eta$.

*Phương trình.* Ta lấy tích phân của @eq:nsqz-approximate:
$$ x_N(t) = x_N(0) - i\int_0^t(P_Ng_N)(s)\,ds . $$ {#eq:nsqz-integrated}
Với $0 \le t \le 1$, các tích phân của $P_Ng_N$ và $g$ khác nhau nhiều nhất là $\lVert P_Ng_N - g \rVert_2$. Vậy ở giới hạn $x(t) = x(0) - i\int_0^t\nabla K(x(s))\,ds$. Do đó $x$ khả vi, và $x' = -i\nabla K(x) = X_K(x)$. Nếu $x$ thuộc lớp $C^k$, thì vế phải thuộc lớp $C^k$, và $x$ thuộc lớp $C^{k + 1}$. Vậy $x$ là trơn.

*Tác dụng.* Theo @lem:nsqz-action và @eq:nsqz-approximate
$$ \Phi(x_N) = \frac12\int\langle P_Ng_N, x_N\rangle\,dt - \int K(x_N)\,dt . $$ {#eq:nsqz-action-limit}
Ở đây $P_Ng_N \to g$ theo chuẩn $\lVert \cdot \rVert_2$, và $x_N \to x$ một cách đều. Vậy vế phải hội tụ đến $\frac12\int\langle g, x\rangle - \int K(x)$. Vì $g = ix'$, đây là $\Phi(x)$. Mọi giá trị $\Phi(x_N)$ đều ít nhất là $\beta$, nên $\Phi(x) \ge \beta$.
:::

## Kết thúc chứng minh

::: proof (Chứng minh @thm:nsqz-periodic)
Cho $n$, $m$ và $H$ như trong định lý. Ta thực hiện các lựa chọn theo thứ tự của danh sách trong @sec:nsqz-extension. Lựa chọn đầu trong đó thay $H$ bằng $H \circ \psi$, và như vậy là đủ. Theo @prop:nsqz-critical-points, có các điểm tới hạn $x_N$ với mọi $N \ge 1$. Theo @prop:nsqz-limit, có một vòng trơn $x$ với $x' = X_K(x)$ và $\Phi(x) \ge \beta > 0$. Theo @cor:nsqz-enough, vòng $x$, chạy ngược lại, là một quỹ đạo của $H$ có chu kỳ $1$ và không là hằng.
:::

::: proof (Chứng minh @thm:nsqz-gromov)
@thm:nsqz-periodic đúng với mọi $n \ge 1$. Theo @prop:nsqz-periodic-implies, định lý không nén được đúng với mọi $n \ge 1$.
:::

Chứng minh này không dùng gì từ @sec:nsqz-curves và không dùng gì từ Chương 9. Các công cụ của nó là dòng của một phương trình vi phân, các tổng Fourier, định lý Arzelà và Ascoli, và bậc của một ánh xạ.

## Nhìn lại

Mỗi giả thiết của @thm:nsqz-periodic có vị trí của nó trong chứng minh.

- *Giá nằm trong $Z(1)$.* Vậy nó đặt vừa vào ellipsoid $\{ q < 1 \}$, có trục ngắn nhất ứng với diện tích $\pi$. Các trục lớn có các trọng số $M^{-2}$. Với một giá dài, chúng làm cho $\rho$ lớn hơn và $\kappa$ nhỏ hơn. Chúng không thay đổi $\beta$ và cũng không thay đổi điều kiện $m > \pi$.
- *Giá trị lớn nhất lớn hơn $\pi$.* Vậy $K$ có thể tăng nhanh hơn $\pi q$ ở bên ngoài, và $\Phi$ nhiều nhất là $0$ trên phần xa của $\partial\Sigma_N$.
- *$H = m$ ở gần một điểm.* Vậy $K$ triệt tiêu ở gần $0$, và phần bậc hai thắng trên mặt cầu nhỏ $\Gamma_N$.
- *$0 \le H \le m$.* Vậy $0 \le K$, và $K \le C|z|^4$ với mọi $z$.

Chứng minh tìm được một quỹ đạo và không cho biết nó ở đâu. Với một hàm trong mặt phẳng, @exr:nsqz-compute tìm nó bằng máy tính trong $E_8$. Giá trị tới hạn ở đó là $.6069$, và quỹ đạo gần với một đường tròn bán kính $.46$.

Hãy lấy cận trên đúng của tất cả các số $m$ sao cho có một hàm trên một tập mở, như trong định lý, không có quỹ đạo nhanh nào. Đây là một số mới gắn với tập đó. Với hình cầu và với hình trụ bán kính $1$, số này là $\pi$. Chương 11 biến số này thành một định nghĩa.

::: check chk:nsqz-limit
1. Cận nào trong @eq:nsqz-uniform cho thấy họ $(x_N)$ là đồng liên tục?
2. Vì sao $\Phi(x_N) \to \Phi(x)$ không suy ra được từ sự hội tụ đều $x_N \to x$ nếu không có phương trình?
3. Chứng minh dùng ở chỗ nào việc không $x_N$ nào có tác dụng nhỏ?
:::
