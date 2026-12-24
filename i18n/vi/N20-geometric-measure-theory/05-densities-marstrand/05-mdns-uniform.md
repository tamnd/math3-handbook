---
title: "Những độ đo nào là đều?"
source: content/N20-geometric-measure-theory/05-densities-marstrand/05-mdns-uniform.md
source_hash: "e3b49292"
translator: agent
reviewed_by: ""
---

Với một số nguyên $m$, các độ đo $\mathcal{H}^m \llcorner W$ trên các mặt phẳng affine $W$ có số chiều $m$ là $m$-đều. Ta gọi chúng và các bội của chúng là các độ đo *phẳng*. Với $m = 1$ và $m = 2$ không có độ đo nào khác, trong mọi $\mathbb{R}^n$ [@preiss1987]. Ta chứng minh trường hợp $m = 1$ trong mặt phẳng ở @exr:mdns-plane-lines. Với $m = 3$ câu trả lời thay đổi. Kowalski và Preiss đã tìm ra một độ đo đều trên một mặt nón [@kowalskipreiss1987].

## Nón ánh sáng

Viết các điểm của $\mathbb{R}^4$ dưới dạng $(x', x_4)$ với $x' \in \mathbb{R}^3$, và đặt
$$ K = \{ (x', x_4) : x_4^2 = x_1^2 + x_2^2 + x_3^2 \} , \qquad \nu = \mathcal{H}^3 \llcorner K . $$ {#eq:mdns-cone}
Nón ánh sáng $K$ gồm hai tầng $x_4 = |x'|$ và $x_4 = -|x'|$, chỉ gặp nhau tại $0$.

::: example ex:mdns-vertex (Một hình cầu quanh đỉnh)
Mỗi tầng là đồ thị của một hàm $u$ trên $\mathbb{R}^3$ với $|Du| = 1$ ở ngoài $0$. Theo công thức cho các đồ thị trong @prop:arco-surfaces, độ đo $\nu$ của một phần của một tầng bằng $\sqrt2$ lần thể tích hình chiếu của phần đó lên $\mathbb{R}^3$. Một điểm của $K$ có khoảng cách $\sqrt2 \, |x'|$ đến $0$. Vậy phần của một tầng trong $\overline{B}(0, r)$ nằm trên hình cầu $|x'| \le r/\sqrt2$, và
$$ \nu(\overline{B}(0, r)) = 2 \cdot \sqrt2 \cdot \frac{4\pi}{3} \Big( \frac{r}{\sqrt2} \Big)^3 = \frac{4\pi}{3} \, r^3 = \omega_3 r^3 . $$
Mật độ của $\nu$ tại đỉnh là $1$.
:::

Cùng khối lượng này xuất hiện tại mọi điểm khác và với mọi bán kính.

::: proposition prop:mdns-light-cone (Nón ánh sáng là đều)
Với mọi $a \in K$ và mọi $r > 0$ ta có $\nu(\overline{B}(a, r)) = \frac{4\pi}{3} r^3$. Vậy $\nu$ là $3$-đều, và nó không phẳng.
:::

::: proof
Với $a = 0$, đây là @ex:mdns-vertex. Cho $a = (a', a_4) \ne 0$. Mặt nón và công thức thay đổi theo tỉ lệ như nhau, và phép đối xứng $x_4 \mapsto -x_4$ biến $K$ thành chính nó. Vậy ta có thể giả sử $|a'| = 1$ và $a_4 = 1$. Với $x' \ne 0$, đặt $\varrho = |x'|$ và $x' \cdot a' = \varrho \cos \beta$, và đặt $v = 1 - \cos \beta \in [0, 2]$. Trong tọa độ cực, phần tử thể tích của $\mathbb{R}^3$, sau khi lấy tích phân theo góc quanh trục $a'$, là $2\pi \varrho^2 \, d\varrho \, dv$.

Bình phương khoảng cách từ $a$ đến điểm $(x', \varrho)$ của tầng trên là
$$ \varrho^2 - 2 \varrho \cos \beta + 1 + (\varrho - 1)^2 = 2 (\varrho - 1)^2 + 2 \varrho v , $$
và đến điểm $(x', -\varrho)$ của tầng dưới là $2(\varrho - 1)^2 + 2\varrho v + 4\varrho$. Đặt $A = r/\sqrt2$ và $D = 2A^2 - 2(\varrho - 1)^2$. Với $D < 0$, không điểm nào có giá trị $\varrho$ này nằm trong hình cầu. Với $D \ge 0$, tầng trên nằm trong hình cầu khi $v \le \frac{D}{2\varrho}$, và tầng dưới khi $v \le \frac{D}{2\varrho} - 2$. Vì $v$ chạy trên $[0, 2]$, hai độ dài theo $v$ có tổng là $\min(4, \frac{D}{2\varrho})$: tầng thứ hai bắt đầu khi tầng thứ nhất đã đủ. Giá trị $4$ đạt được khi $D \ge 8 \varrho$, tức là khi $A \ge \varrho + 1$. Với nhân tử $\sqrt2$ ta được
$$ \nu(\overline{B}(a, r)) = 2 \sqrt2 \, \pi \int_{|\varrho - 1| \le A , \, \varrho > 0} \min \big( 4 \varrho^2, \ \varrho \, (A^2 - (\varrho - 1)^2) \big) \, d\varrho . $$ {#eq:mdns-cone-integral}

Cho $A \le 1$. Số hạng thứ hai là giá trị nhỏ nhất, và với $\varrho = 1 + t$, tích phân là $\int_{-A}^{A} (1 + t)(A^2 - t^2) \, dt = \frac43 A^3$.

Cho $A > 1$. Trên $(0, A - 1)$, giá trị nhỏ nhất là $4\varrho^2$, với tích phân $\frac43 (A - 1)^3$. Phần còn lại là $J(A) = \int_{A-2}^{A} (1 + t)(A^2 - t^2) \, dt$. Hàm dưới dấu tích phân bằng $0$ tại $t = A$, nên
$$ J'(A) = 2A \int_{A-2}^{A} (1 + t) \, dt - (A - 1) \big( A^2 - (A - 2)^2 \big) = 4A^2 - 4 (A - 1)^2 . $$
Cùng với $J(1) = \frac43$, điều này cho $J(A) = \frac43 A^3 - \frac43 (A - 1)^3$. Vậy tích phân trong @eq:mdns-cone-integral lại là $\frac43 A^3$. Trong cả hai trường hợp, độ đo là $2\sqrt2 \, \pi \cdot \frac43 A^3 = \frac{4\pi}{3} r^3$.

Giá của $\nu$ là $K$, và $K$ không nằm trong mặt phẳng affine nào có số chiều $3$. Vậy $\nu$ không phẳng.
:::

@fig:mdns-light-cone cho thấy một mặt cắt của mặt nón cùng với ba hình cầu. Các phép kiểm thử của chương trình trong @sec:mdns-computing kiểm tra công thức bằng tích phân số tại bốn bán kính.

::: figure fig:mdns-light-cone {fig=n20-mdns-light-cone width=0.95}
(a) Nón ánh sáng trong các tọa độ $|x'|$ và $x_4$, với một hình cầu tại đỉnh, một hình cầu nhỏ gặp một tầng và một hình cầu lớn hơn gặp cả hai tầng. (b) Phần khối lượng trên mỗi tầng, theo $r$, với một hình cầu quanh một điểm có $|a'| = 1$. Tổng luôn là $\frac{4\pi}{3} r^3$.
:::

Vì $tK = K$ với mọi $t > 0$, mỗi độ đo tiếp xúc của $\nu$ tại $0$ là một bội của $\nu$. Vậy mật độ có thể là $1$ tại mọi điểm mà vẫn có một điểm không có mặt phẳng tiếp xúc. Dù vậy, tập $K$ là $3$-khả trường, vì nó là hợp của hai đồ thị Lipschitz.

Xét tích của một độ đo $m$-đều với độ đo Lebesgue trên $\mathbb{R}^k$. Nó gán cho một hình cầu bán kính $r$ khối lượng $\int_{|t| \le r} c \, (r^2 - |t|^2)^{m/2} \, dt$, một bội của $r^{m+k}$. Vậy $K \times \mathbb{R}^k$ cũng mang một độ đo đều. Trong đối chiều một, đó là tất cả.

::: theorem thm:mdns-kowalski-preiss (Kowalski và Preiss)
Cho $n \ge 2$, và cho $\nu$ là một độ đo $(n-1)$-đều trên $\mathbb{R}^n$. Khi đó $\nu$ là phẳng, hoặc $n \ge 4$ và $\nu$ là một bội của $\mathcal{H}^{n-1}$ trên một bản sao đẳng cự của $K \times \mathbb{R}^{n-4}$.
:::

Ta phát biểu định lý này và hai định lý tiếp theo mà không chứng minh [@kowalskipreiss1987; @delellis2008], và không chứng minh nào về sau dùng đến chúng. Chúng không liệt kê các độ đo đều trong mọi đối chiều.

## Mật độ kéo theo tính khả trường

Cho $\mu$ có mật độ dương hữu hạn với số chiều $m$. Theo @prop:mdns-uniform, các độ đo tiếp xúc tại hầu hết mọi điểm là $m$-đều. Với $m \ge 3$, chúng không nhất thiết phẳng. Và nếu chúng là các mặt phẳng thì các mặt phẳng này có thể xoay khi bán kính tiến tới $0$.

Định lý thứ nhất là của Besicovitch, cho các tập có độ dài hữu hạn trong mặt phẳng [@besicovitch1928a; @besicovitch1938]. Marstrand và Mattila đã mở rộng nó.

::: theorem thm:mdns-marstrand-mattila (Các tập chính quy là khả trường)
Cho $1 \le m \le n$, và cho $E \subset \mathbb{R}^n$ là một tập Borel với $\mathcal{H}^m(E) < \infty$. Giả sử $\Theta^m(\mathcal{H}^m \llcorner E, x) = 1$ với $\mathcal{H}^m$-hầu hết mọi $x \in E$. Khi đó $E$ là $m$-khả trường.
:::

Cùng với @thm:rcfb-tangent, một tập Borel có độ đo $\mathcal{H}^m$ dương hữu hạn là chính quy khi và chỉ khi nó là $m$-khả trường [@mattila1995].

::: theorem thm:mdns-preiss (Preiss)
Cho $1 \le m \le n$, và cho $\mu$ là một độ đo Radon trên $\mathbb{R}^n$. Giả sử $\Theta^m(\mu, x)$ tồn tại với $0 < \Theta^m(\mu, x) < \infty$ với $\mu$-hầu hết mọi $x$. Khi đó có một tập Borel $m$-khả trường $E$ sao cho $\mu(B) = \int_{B \cap E} \Theta^m(\mu, x) \, d\mathcal{H}^m(x)$ với mọi tập Borel $B$.
:::

Đây là **định lý Preiss** [@preiss1987]. Ở đây mật độ có thể thay đổi từ điểm này sang điểm khác. Chứng minh phải chỉ ra rằng các độ đo tiếp xúc tại hầu hết mọi điểm là phẳng, mặc dù có các độ đo đều khác.

::: check chk:mdns-uniform
1. Giá trị $\nu(\overline{B}(a, r))$ là gì với một điểm $a$ của nón ánh sáng, nếu ta chỉ tính tầng chứa $a$ và $r$ nhỏ?
2. Với những $r$ nào, hình cầu quanh một điểm có $|a'| = 1$ và $a_4 = 1$ gặp tầng dưới?
3. Tập nào cho thấy @thm:mdns-preiss sai nếu ta chỉ đòi hỏi cả hai mật độ dương và hữu hạn, mà không đòi hỏi chúng bằng nhau?
:::
