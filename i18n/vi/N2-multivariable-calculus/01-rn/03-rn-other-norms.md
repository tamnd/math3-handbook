---
title: Các chuẩn khác
source: content/N2-multivariable-calculus/01-rn/03-rn-other-norms.md
source_hash: "0fc24145"
translator: agent
reviewed_by: ""
---

Trong một thành phố có mạng lưới đường phố hình bàn cờ, một chiếc taxi đi từ góc phố $(0, 0)$ tới góc phố $(3, 4)$ chạy $3 + 4 = 7$ dãy nhà, dù nó đi theo lộ trình nào dọc các con phố. Một quân vua trên bàn cờ cần $\max(3, 4) = 4$ nước để đi sang ngang 3 ô và lên trên 4 ô, vì một nước đi chéo thay đổi cả hai tọa độ cùng lúc. Cả hai số đều đo $(3, 4)$ cách gốc tọa độ bao xa, và không số nào là khoảng cách Euclid 5. Cả ba cách đo đều có chung những tính chất làm cho một độ lớn của vectơ trở nên hữu ích.

::: definition def:rn-norm (Chuẩn)
Một **chuẩn** trên $\mathbb{R}^n$ là một hàm $\nu \colon \mathbb{R}^n \to \mathbb{R}$ sao cho với mọi $\mathbf{x}$ và $\mathbf{y}$ trong $\mathbb{R}^n$ và mọi số thực $c$:

1. $\nu(\mathbf{x}) \ge 0$, và $\nu(\mathbf{x}) = 0$ chỉ khi $\mathbf{x} = \mathbf{0}$;
2. $\nu(c\mathbf{x}) = |c| \, \nu(\mathbf{x})$;
3. $\nu(\mathbf{x} + \mathbf{y}) \le \nu(\mathbf{x}) + \nu(\mathbf{y})$.
:::

::: lean def:rn-norm
:::

Chuẩn Euclid là một chuẩn, theo @prop:length-rules và bất đẳng thức tam giác. Một chuẩn cho một khoảng cách $\nu(\mathbf{x} - \mathbf{y})$ với ba tính chất của @prop:rn-distance-rules, bằng cùng một chứng minh. Ta giữ ký hiệu $\lVert \mathbf{x} \rVert$ cho chuẩn Euclid, và viết các chuẩn khác với một chỉ số dưới hoặc với một chữ cái như $\nu$.

::: definition def:max-norm (Chuẩn max và chuẩn 1)
**Chuẩn max** và **chuẩn 1** của một vectơ $\mathbf{x}$ trong $\mathbb{R}^n$ là
$$ \lVert \mathbf{x} \rVert_\infty = \max\big( |x_1|, |x_2|, \dots, |x_n| \big) , \qquad \lVert \mathbf{x} \rVert_1 = |x_1| + |x_2| + \dots + |x_n| . $$
:::

::: lean def:max-norm
:::

Với $\mathbf{x} = (3, -4)$ ta được $\lVert \mathbf{x} \rVert_\infty = 4$, $\lVert \mathbf{x} \rVert = 5$ và $\lVert \mathbf{x} \rVert_1 = 7$. Chuẩn 1 là khoảng cách của chiếc taxi, và chuẩn max là khoảng cách của quân vua. Các tên gọi đến từ một họ chuẩn $\lVert \mathbf{x} \rVert_p = (|x_1|^p + \dots + |x_n|^p)^{1/p}$ với $p \ge 1$, họ này chứa chuẩn Euclid ứng với $p = 2$ và dần tới chuẩn max khi $p \to \infty$.

::: proposition prop:rn-max-one-norms (Chuẩn max và chuẩn 1 là các chuẩn)
Các hàm $\lVert \cdot \rVert_\infty$ và $\lVert \cdot \rVert_1$ là các chuẩn trên $\mathbb{R}^n$.
:::

::: proof
Cả hai đều là tổng hoặc giá trị lớn nhất của các số $|x_i| \ge 0$, và cả hai bằng 0 chỉ khi mọi $x_i$ bằng 0. Vì $|c x_i| = |c| \, |x_i|$, cả hai thỏa mãn quy tắc 2. Với quy tắc 3, bất đẳng thức tam giác của N1 cho $|x_i + y_i| \le |x_i| + |y_i|$ với mọi $i$. Cộng theo $i$ ta được $\lVert \mathbf{x} + \mathbf{y} \rVert_1 \le \lVert \mathbf{x} \rVert_1 + \lVert \mathbf{y} \rVert_1$. Với chuẩn max, $|x_i| + |y_i| \le \lVert \mathbf{x} \rVert_\infty + \lVert \mathbf{y} \rVert_\infty$ với mọi $i$, nên số $|x_i + y_i|$ lớn nhất không vượt quá $\lVert \mathbf{x} \rVert_\infty + \lVert \mathbf{y} \rVert_\infty$.
:::

::: lean prop:rn-max-one-norms
:::

[Hình cầu đơn vị]{.idx} của một chuẩn $\nu$ là tập $\{\mathbf{x} : \nu(\mathbf{x}) \le 1\}$. @fig:rn-unit-balls cho thấy ba hình cầu đơn vị trong mặt phẳng: một hình vuông dựng trên một đỉnh với chuẩn 1, một hình tròn với chuẩn Euclid và một hình vuông với chuẩn max. Trong $\mathbb{R}^3$ chúng là một hình bát diện, một khối cầu và một hình lập phương. Mỗi hình cầu đơn vị đối xứng qua gốc tọa độ, và khi chứa hai điểm thì nó chứa đoạn thẳng nối chúng; @exr:rn-minkowski chứng tỏ rằng các tính chất này đặc trưng cho hình cầu đơn vị của các chuẩn.

## So sánh các chuẩn

Ba chuẩn nhận các giá trị khác nhau, nhưng chúng không bao giờ cách xa nhau.

::: proposition prop:rn-norm-inequalities (Các bất đẳng thức giữa các chuẩn)
Với mỗi $\mathbf{x}$ trong $\mathbb{R}^n$,
$$ \lVert \mathbf{x} \rVert_\infty \le \lVert \mathbf{x} \rVert \le \lVert \mathbf{x} \rVert_1 \le \sqrt n \, \lVert \mathbf{x} \rVert \le n \lVert \mathbf{x} \rVert_\infty . $$ {#eq:rn-norm-inequalities}
:::

::: proof
Gọi $|x_j|$ là số lớn nhất trong các số $|x_i|$. Khi đó $\lVert \mathbf{x} \rVert_\infty^2 = x_j^2 \le x_1^2 + \dots + x_n^2 = \lVert \mathbf{x} \rVert^2$, đó là bất đẳng thức thứ nhất. Khai triển bình phương của một tổng cho $\lVert \mathbf{x} \rVert_1^2 = \sum_i x_i^2 + \sum_{i \ne k} |x_i| |x_k| \ge \lVert \mathbf{x} \rVert^2$, đó là bất đẳng thức thứ hai. Bất đẳng thức thứ ba là @eq:rn-cauchy-schwarz với $|x_i|$ thay cho $x_i$ và với $y_i = 1$ với mọi $i$. Bất đẳng thức thứ tư đúng vì mỗi $x_i^2 \le x_j^2$, nên $\lVert \mathbf{x} \rVert^2 \le n x_j^2$.
:::

::: lean prop:rn-norm-inequalities
:::

Không hằng số nào trong @eq:rn-norm-inequalities có thể làm nhỏ hơn. Với $\mathbf{x} = \mathbf{e}_1$ hai bất đẳng thức đầu là đẳng thức, và với $\mathbf{x} = (1, 1, \dots, 1)$ hai bất đẳng thức cuối là đẳng thức: $\lVert \mathbf{x} \rVert_1 = n$, $\lVert \mathbf{x} \rVert = \sqrt n$ và $\lVert \mathbf{x} \rVert_\infty = 1$. Các hằng số tăng theo $n$, nên trong số chiều cao các chuẩn có thể khác nhau một thừa số lớn. Tuy vậy, với mỗi $n$ cố định, mỗi chuẩn không vượt quá một bội cố định của mỗi chuẩn khác.

::: definition def:equivalent-norms (Các chuẩn tương đương)
Hai chuẩn $\nu$ và $\mu$ trên $\mathbb{R}^n$ là **các chuẩn tương đương** nếu có các số $c > 0$ và $C > 0$ sao cho
$$ c \, \mu(\mathbf{x}) \le \nu(\mathbf{x}) \le C \, \mu(\mathbf{x}) \quad \text{với mọi } \mathbf{x} \text{ trong } \mathbb{R}^n . $$
:::

::: lean def:equivalent-norms
:::

Theo ngôn ngữ hình cầu, bất đẳng thức $\nu(\mathbf{x}) \le C \mu(\mathbf{x})$ nói rằng hình cầu $\mu(\mathbf{x}) \le r/C$ nằm trong hình cầu $\nu(\mathbf{x}) \le r$. Vậy các chuẩn tương đương có các hình cầu lồng nhau, như trong @fig:rn-norm-equivalence: mỗi hình cầu của một chuẩn chứa một hình cầu của chuẩn kia có cùng tâm, và nằm trong một hình cầu khác như thế. Theo @prop:rn-norm-inequalities, chuẩn max, chuẩn Euclid và chuẩn 1 tương đương với nhau.

::: figure fig:rn-norm-equivalence {fig=n2-norm-equivalence width=0.55}
Hình tròn đơn vị Euclid nằm giữa hai hình cầu của chuẩn max: hình vuông $\lVert \mathbf{x} \rVert_\infty \le 1$ ở ngoài và hình vuông $\lVert \mathbf{x} \rVert_\infty \le 1/\sqrt 2$ ở trong. Đây là các bất đẳng thức $\lVert \mathbf{x} \rVert_\infty \le \lVert \mathbf{x} \rVert \le \sqrt 2 \, \lVert \mathbf{x} \rVert_\infty$ của mặt phẳng, được vẽ thành các hình cầu.
:::

::: theorem thm:norms-equivalent (Mọi chuẩn trên $\mathbb{R}^n$ đều tương đương)
Hai chuẩn bất kỳ trên $\mathbb{R}^n$ đều tương đương.
:::

::: proof
Quan hệ này đối xứng và bắc cầu: từ $c\mu \le \nu \le C\mu$ ta được $\mu \le \nu/c$ và $\nu/C \le \mu$, và hai chuỗi bất đẳng thức có thể nhân với nhau. Vậy chỉ cần so sánh một chuẩn $\nu$ với chuẩn Euclid. Cho $\mathbf{x} = \sum x_i \mathbf{e}_i$ như trong @eq:rn-standard-basis. Theo quy tắc 2 và 3 của chuẩn và theo @eq:rn-cauchy-schwarz,
$$ \nu(\mathbf{x}) \le \sum_{i=1}^{n} |x_i| \, \nu(\mathbf{e}_i) \le \lVert \mathbf{x} \rVert \, \Big( \sum_{i=1}^{n} \nu(\mathbf{e}_i)^2 \Big)^{1/2} = C \lVert \mathbf{x} \rVert . $$
Đây là cận trên, với $C > 0$.

Với cận dưới, ta lập luận bằng phản chứng. Giả sử không có $c > 0$ nào thỏa mãn $c \lVert \mathbf{x} \rVert \le \nu(\mathbf{x})$ với mọi $\mathbf{x}$. Khi đó với mỗi $k \ge 1$ có một vectơ $\mathbf{y}_k$ với $\nu(\mathbf{y}_k) < \lVert \mathbf{y}_k \rVert / k$. Khi đó $\mathbf{y}_k \ne \mathbf{0}$, và $\mathbf{x}_k = \mathbf{y}_k / \lVert \mathbf{y}_k \rVert$ thỏa mãn $\lVert \mathbf{x}_k \rVert = 1$ và $\nu(\mathbf{x}_k) < 1/k$.

Mỗi tọa độ của $\mathbf{x}_k$ nằm trong $[-1, 1]$ theo @eq:rn-coordinate-bound. Theo định lý Bolzano-Weierstrass (@thm:bolzano-weierstrass), các tọa độ thứ nhất có một dãy con hội tụ. Dọc theo dãy con đó, các tọa độ thứ hai có một dãy con hội tụ, và cứ thế. Sau $n$ bước ta có một dãy con $(\mathbf{x}_{k_j})$ mà mọi tọa độ đều hội tụ; gọi $\mathbf{a}$ là điểm có tọa độ là các giới hạn. Mỗi $|x_{k_j, i} - a_i|$ dần tới 0, nên $\lVert \mathbf{x}_{k_j} - \mathbf{a} \rVert \le \sqrt n \, \lVert \mathbf{x}_{k_j} - \mathbf{a} \rVert_\infty$ dần tới 0.

Theo bất đẳng thức tam giác đảo của @exr:rn-reverse-triangle, $\big| \lVert \mathbf{x}_{k_j} \rVert - \lVert \mathbf{a} \rVert \big| \le \lVert \mathbf{x}_{k_j} - \mathbf{a} \rVert$, nên $\lVert \mathbf{a} \rVert = 1$. Theo quy tắc 3 và cận trên,
$$ \nu(\mathbf{a}) \le \nu(\mathbf{x}_{k_j}) + \nu(\mathbf{a} - \mathbf{x}_{k_j}) < \frac{1}{k_j} + C \lVert \mathbf{a} - \mathbf{x}_{k_j} \rVert . $$
Vế phải dần tới 0, nên $\nu(\mathbf{a}) = 0$ và $\mathbf{a} = \mathbf{0}$ theo quy tắc 1. Điều này mâu thuẫn với $\lVert \mathbf{a} \rVert = 1$.
:::

::: lean thm:norms-equivalent
:::

Bước với các dãy con là định lý Bolzano-Weierstrass trong $\mathbb{R}^n$, mà Chương 2 chứng minh đầy đủ (@thm:bolzano-weierstrass-rn). @exr:rn-norms-compact cho một chứng minh thứ hai của cận dưới, bằng định lý giá trị cực trị của Chương 2.

Chương 2 định nghĩa giới hạn của một dãy điểm: $\mathbf{x}_k \to \mathbf{a}$ khi $\lVert \mathbf{x}_k - \mathbf{a} \rVert \to 0$. Nếu $\nu$ là một chuẩn khác thì $c \lVert \mathbf{x}_k - \mathbf{a} \rVert \le \nu(\mathbf{x}_k - \mathbf{a}) \le C \lVert \mathbf{x}_k - \mathbf{a} \rVert$, nên $\nu(\mathbf{x}_k - \mathbf{a}) \to 0$ đúng khi $\lVert \mathbf{x}_k - \mathbf{a} \rVert \to 0$. Mọi chuẩn cho cùng các dãy hội tụ với cùng các giới hạn, và do đó cùng các hàm liên tục. Với chuẩn max, $\mathbf{x}_k \to \mathbf{a}$ có nghĩa là mỗi tọa độ hội tụ. Trong mỗi chứng minh, ta có thể chọn chuẩn làm cho nó ngắn nhất.

::: remark rem:rn-infinite-dimension (Chuẩn trên các không gian hàm)
@thm:norms-equivalent cần số chiều hữu hạn. Trên các hàm liên tục trên $[0, 1]$, chuẩn đều $\lVert f \rVert_{[0, 1]} = \sup |f|$ của N1 (@def:uniform-norm) và tích phân $\int_0^1 |f|$ đều là các chuẩn. Với $f_k(x) = x^k$, chuẩn đều bằng 1, trong khi tích phân bằng $1/(k + 1)$. Vậy không có $c > 0$ nào cho $c \sup |f| \le \int_0^1 |f|$ với mọi $f$, và hai chuẩn này không tương đương. Dãy $(f_k)$ dần tới 0 theo chuẩn tích phân và không dần tới 0 theo chuẩn đều.
:::

::: check chk:rn-other-norms
1. Tính ba chuẩn của $(2, -1, 0, 2)$ và kiểm tra @eq:rn-norm-inequalities cho vectơ đó.
2. $\nu(x, y) = |x|$ có phải là một chuẩn trên $\mathbb{R}^2$ không? Quy tắc nào không thỏa mãn?
3. Tìm mọi $\mathbf{x}$ trong $\mathbb{R}^2$ với $\lVert \mathbf{x} \rVert_1 = \lVert \mathbf{x} \rVert_\infty$.
:::
