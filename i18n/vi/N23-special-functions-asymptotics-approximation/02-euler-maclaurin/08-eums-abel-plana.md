---
title: "Công thức của Abel và Plana"
source: content/N23-special-functions-asymptotics-approximation/02-euler-maclaurin/08-eums-abel-plana.md
source_hash: "842a053e"
translator: agent
reviewed_by: ""
---

## Một tích phân thay cho mọi số hạng hiệu chỉnh

Các chu tuyến của mục trước cũng dùng được cho một tổng từ 0 đến vô cùng. Bây giờ chu tuyến có một cạnh nằm trên trục ảo, và cạnh này cho một tích phân mới. Tích phân đó thay thế tất cả các số hạng hiệu chỉnh, và không có gì phân kỳ.

::: theorem thm:eums-abel-plana (Công thức Abel-Plana) {lean="none: Mathlib không có công thức Abel-Plana"}
Cho $f$ chỉnh hình trên một tập mở chứa nửa mặt phẳng đóng $\operatorname{Re} z \ge 0$. Giả sử có các hằng số $C \ge 0$ và $\delta > 0$ sao cho
$$ |f(z)| \le C \, (1 + |z|)^{-1-\delta} \, e^{2\pi |\operatorname{Im} z|} \qquad \text{với } \operatorname{Re} z \ge 0 . $$ {#eq:eums-abel-plana-growth}
Khi đó
$$ \sum_{n=0}^{\infty} f(n) = \int_0^\infty f(x) \, dx + \frac{f(0)}{2} + i \int_0^\infty \frac{f(iy) - f(-iy)}{e^{2\pi y} - 1} \, dy , $$ {#eq:eums-abel-plana}
trong đó tổng và cả hai tích phân đều hội tụ tuyệt đối.
:::

Đây là **công thức Abel-Plana**.

::: proof
Kế hoạch là viết tổng trên $1, \dots, N$ thành một tích phân dọc theo biên của một hình chữ nhật có một chỗ khuyết nhỏ tại 0. Ta xử lý nửa dưới và nửa trên như trong @thm:eums-trapezoid-periodic. Sau đó chỗ khuyết co lại, các cạnh ngang tiến ra vô cùng, và cuối cùng cạnh phải cũng vậy.

*Sự hội tụ.* Trên trục thực, $|f(x)| \le C (1 + x)^{-1-\delta}$, nên tổng và tích phân thứ nhất hội tụ tuyệt đối. Hiệu $f(iy) - f(-iy)$ là $O(y)$ khi $y \to 0$, và $e^{2\pi y} - 1 \ge 2\pi y$. Vậy hàm dưới dấu tích phân cuối bị chặn gần 0. Với $y \ge 1$, hàm này có giá trị tuyệt đối không vượt quá một hằng số nhân với $(1 + y)^{-1-\delta}$.

*Chu tuyến.* Cho $N \ge 1$ là một số nguyên, $Y > 0$ và $0 < \varepsilon < \min(1, Y)$. Gọi $R$ là hình chữ nhật $0 \le \operatorname{Re} z \le N + \frac12$, $|\operatorname{Im} z| \le Y$ bỏ đi nửa đĩa $|z| < \varepsilon$. Hàm $g(z) = \frac{1}{e^{2\pi i z} - 1}$ có các cực điểm $1, \dots, N$ trong $R$, với các thặng dư $\frac{1}{2\pi i}$, và không có cực điểm nào trên biên. Vậy $\sum_{n=1}^{N} f(n)$ là tích phân của $f g$ trên $\partial R$. Các điểm $\varepsilon$ và $N + \frac12$ chia $\partial R$ thành một phần dưới $L_-$, từ $\varepsilon$ đến $N + \frac12$, và một phần trên $L_+$, từ $N + \frac12$ đến $\varepsilon$. Trên $L_+$ ta dùng $g(z) = -1 - \frac{1}{e^{-2\pi i z} - 1}$ từ @eq:eums-two-sides. Theo định lý Cauchy, tích phân của $-f$ trên $L_+$ là $\int_\varepsilon^{N + 1/2} f(x) \, dx$. Vậy
$$ \sum_{n=1}^{N} f(n) = \int_\varepsilon^{N + 1/2} f(x) \, dx + \int_{L_-} \frac{f(z)}{e^{2\pi i z} - 1} \, dz - \int_{L_+} \frac{f(z)}{e^{-2\pi i z} - 1} \, dz . $$ {#eq:eums-abel-plana-contour}

*Chỗ khuyết.* Gần 0, hai thương là $\frac{f(0)}{2\pi i z}$ và $-\frac{f(0)}{2\pi i z}$ cộng với các hàm bị chặn. Cả hai cung phần tư đường tròn đều được đi cùng chiều kim đồng hồ, nên $\int \frac{dz}{z} = -\frac{\pi i}{2}$ trên mỗi cung. Khi $\varepsilon \to 0$, cung dưới cho $-\frac14 f(0)$ trong @eq:eums-abel-plana-contour. Cung trên cho $-\big( +\frac14 f(0) \big)$. Tổng cộng ta được $-\frac12 f(0)$.

*Trục ảo.* Trên $L_-$ ta có $z = -iy$ và $dz = -i \, dy$, với $y$ đi từ $\varepsilon$ đến $Y$. Trên $L_+$ ta có $z = iy$ và $dz = i \, dy$, với $y$ đi từ $Y$ đến $\varepsilon$. Mẫu số là $e^{2\pi y} - 1$ trong cả hai trường hợp. Vậy các cạnh này đóng góp
$$ i \int_\varepsilon^Y \frac{f(iy) - f(-iy)}{e^{2\pi y} - 1} \, dy , $$
và khi $\varepsilon \to 0$ và $Y \to \infty$, đại lượng này tiến tới tích phân cuối trong @eq:eums-abel-plana.

*Các cạnh ngang.* Trên các cạnh này, mẫu số có giá trị tuyệt đối ít nhất bằng $e^{2\pi Y} - 1$, và $|f(z)| \le C (1 + Y)^{-1-\delta} e^{2\pi Y}$. Độ dài của mỗi cạnh là $N + \frac12$. Vậy với $N$ cố định, các tích phân tiến tới 0 khi $Y \to \infty$.

*Cạnh phải.* Với $z = N + \frac12 \pm iy$, trong đó $y \ge 0$, mẫu số là $-e^{2\pi y} - 1$. Theo @eq:eums-abel-plana-growth, thương có giá trị tuyệt đối không vượt quá $C (1 + |z|)^{-1-\delta}$, và $|z| \ge \frac12 (N + y)$. Vậy hai phần của cạnh này đóng góp không quá
$$ 2C \int_0^\infty \Big( 1 + \frac{N + y}{2} \Big)^{-1-\delta} dy = \frac{4C}{\delta} \Big( 1 + \frac N2 \Big)^{-\delta} . $$ {#eq:eums-abel-plana-right}
Đại lượng này tiến tới 0 khi $N \to \infty$. Trong @eq:eums-abel-plana-contour, trước hết ta cho $\varepsilon \to 0$, rồi $Y \to \infty$, rồi $N \to \infty$, và ta cộng $f(0)$ vào cả hai vế.
:::

Điều kiện $\delta > 0$ được dùng hai lần: cho sự hội tụ của tổng và của các tích phân, và cho cạnh phải của hình chữ nhật. @exr:eums-abel-plana-sharp cho thấy với $\delta = 0$, công thức có thể sai ngay cả khi tổng và các tích phân hội tụ. Hàm ở đó có độ tăng lớn nhất mà @eq:eums-abel-plana-growth cho phép theo phương thẳng đứng, và cạnh phải của hình chữ nhật giữ lại một phần đóng góp với mọi $N$.

::: example ex:eums-abel-plana-zeta (Tổng nghịch đảo của tất cả các số chính phương)
Đặt $f(z) = \frac{1}{(1 + z)^2}$. Với $\operatorname{Re} z \ge 0$, ta có $|1 + z|^2 \ge 1 + |z|^2 \ge \frac12 (1 + |z|)^2$, nên @eq:eums-abel-plana-growth đúng với $C = 2$ và $\delta = 1$. Vế trái là $\zeta(2)$, tích phân thứ nhất bằng 1, và
$$ i \big( f(iy) - f(-iy) \big) = i \, \frac{(1 - iy)^2 - (1 + iy)^2}{(1 + y^2)^2} = \frac{4y}{(1 + y^2)^2} . $$
Vậy
$$ \zeta(2) = \frac32 + \int_0^\infty \frac{4y}{(1 + y^2)^2 (e^{2\pi y} - 1)} \, dy . $$
Tính tích phân bằng phương pháp số cho giá trị $0.1449340668$, và tổng là $\frac{\pi^2}{6} = 1.6449340668$.
:::

Cùng phép tính đó với $f(z) = (1 + z)^{-s}$ và $\operatorname{Re} s > 1$ cho một công thức của Hermite:
$$ \zeta(s) = \frac12 + \frac{1}{s - 1} + 2 \int_0^\infty \frac{\sin(s \arctan y)}{(1 + y^2)^{s/2} (e^{2\pi y} - 1)} \, dy . $$ {#eq:eums-hermite}
Tích phân hội tụ với mọi số phức $s$. Như trong chứng minh của @thm:eums-zeta, tích phân này là một hàm nguyên của $s$, vì nó là một tổng các tích phân trên các khoảng đơn vị. Vậy công thức đúng với mọi $s \ne 1$. Đây là cách dựng thứ ba của thác triển, và nó cho ngay toàn mặt phẳng. Với $s = 0$, hàm dưới dấu tích phân bằng 0, và $\zeta(0) = \frac12 - 1 = -\frac12$.

## Các số hạng hiệu chỉnh trở lại như thế nào

Chuỗi Taylor của $f$ tại 0 cho
$$ i \big( f(iy) - f(-iy) \big) = -2 \sum_{j=1}^{\infty} \frac{(-1)^{j-1} f^{(2j-1)}(0)}{(2j - 1)!} \, y^{2j-1} $$
với $y$ nhỏ. Khai triển $\frac{1}{e^{2\pi y} - 1} = \sum_{k \ge 1} e^{-2\pi k y}$ cùng với @thm:fub-tonelli và @eq:eums-bernoulli-size cho
$$ \int_0^\infty \frac{y^{2j-1}}{e^{2\pi y} - 1} \, dy = \frac{(2j - 1)!}{(2\pi)^{2j}} \, \zeta(2j) = \frac{(-1)^{j-1} B_{2j}}{4j} , \qquad j \ge 1 . $$ {#eq:eums-bose-integral}
Nếu ta lấy tích phân từng số hạng của chuỗi Taylor, kết quả là $-\sum_j \frac{B_{2j}}{(2j)!} f^{(2j-1)}(0)$. Đây là các số hạng hiệu chỉnh của @eq:eums-tail tại điểm 0. Nói chung bước này không được phép, vì chuỗi Taylor chỉ hội tụ với $y$ nhỏ, và do đó chuỗi các số hạng hiệu chỉnh có thể phân kỳ. Tích phân trong công thức Abel-Plana không gặp vấn đề này. Nó là giá trị chính xác mà các số hạng hiệu chỉnh cố gắng đạt tới.

::: check chk:eums-abel-plana
1. Dùng @thm:eums-abel-plana cho $f(z) = e^{-cz}$ với $c > 0$ để viết $\frac{1}{1 - e^{-c}} - \frac1c - \frac12$ thành một tích phân.
2. Vì sao không thể dùng định lý cho $f(z) = \frac{1}{1 + z}$?
3. Tìm $\int_0^\infty \frac{y}{e^{2\pi y} - 1} \, dy$.
:::
