---
title: Ví dụ
source: content/A4-rings/01-rings-ideals/02-rng-examples.md
source_hash: "cfd404f1"
translator: agent
reviewed_by: ""
---

Các vành số trong @sec:rng-rings là giao hoán, và tích của các số khác không trong chúng là khác không. Phần lớn các vành không gọn gàng như vậy. Mục này thu thập các ví dụ mà phần còn lại của tập sách dùng đến: ma trận, đa thức, hàm số, các vành số nguyên đại số, các quaternion và các tập con của một tập.

## Vành ma trận

Cho $R$ là một vành giao hoán và cho $n \geq 1$. Tập $M_n(R)$ các ma trận $n \times n$ với phần tử trong $R$ là một vành với tổng và [[matrix-product|tích]] ma trận thông thường,
$$ (A + B)_{ij} = A_{ij} + B_{ij}, \qquad (AB)_{ij} = \sum_{k=1}^{n} A_{ik} B_{kj} . $$
Phần tử không là ma trận không, và phần tử đơn vị là $I_n$. A1 đã chứng minh các luật kết hợp và phân phối cho ma trận thực (@prop:product-rules), và các chứng minh chỉ dùng các tiên đề vành của các phần tử. Vì vậy chúng đúng trên mọi vành giao hoán $R$, như $\mathbb{Z}$ hay $\mathbb{Z}/n$.

Với $n \geq 2$, vành $M_n(R)$ không giao hoán khi $1 \neq 0$ trong $R$. Cho $E_{ij}$ là ma trận có $1$ ở vị trí $(i, j)$ và $0$ ở mọi chỗ khác. Khi đó
$$ E_{ij} E_{kl} = \begin{cases} E_{il} & \text{nếu } j = k, \\ 0 & \text{nếu } j \neq k . \end{cases} $$ {#eq:rng-matrix-units}
Vậy $E_{12} E_{21} = E_{11}$ nhưng $E_{21} E_{12} = E_{22}$. Quy tắc này cũng cho các tích của những ma trận khác không mà bằng không, chẳng hạn $E_{12} E_{12} = 0$.

## Vành đa thức

Cho $R$ là một vành giao hoán. Một đa thức với hệ số trong $R$ là một biểu thức $a_0 + a_1 x + \dots + a_m x^m$ với mỗi $a_i$ thuộc $R$. Hai đa thức bằng nhau khi chúng có cùng các hệ số. Tập $R[x]$ các đa thức này là một vành giao hoán với phép cộng và phép nhân thông thường,
$$ \Big( \sum_i a_i x^i \Big) \Big( \sum_j b_j x^j \Big) = \sum_k c_k x^k, \qquad c_k = \sum_{i + j = k} a_i b_j . $$ {#eq:rng-poly-product}
A2 đã dùng $F[x]$ với $F$ là một trường. Ở đây các hệ số có thể nằm trong một vành giao hoán bất kỳ, và những điều mới xảy ra. Trong $(\mathbb{Z}/4)[x]$,
$$ (2x + 1)^2 = 4x^2 + 4x + 1 = 1 , $$
nên một đa thức bậc 1 có bình phương bậc 0, và $2x + 1$ có nghịch đảo. Chương 5 nghiên cứu chi tiết các vành đa thức. Trong chương này, ta chỉ cần định nghĩa và quy tắc @eq:rng-poly-product.

## Vành hàm số

Cho $X$ là một tập và cho $R$ là một vành. Các hàm $f : X \to R$ tạo thành một vành $R^X$ với các phép toán theo từng điểm
$$ (f + g)(x) = f(x) + g(x), \qquad (fg)(x) = f(x)g(x) . $$
Phần tử không là hàm hằng $0$, và phần tử đơn vị là hàm hằng $1$. Mỗi tiên đề đúng vì nó đúng tại mỗi điểm $x$. Vành $\mathbb{R}^{\mathbb{R}}$ của mọi hàm số thực là một ví dụ. Các hàm liên tục trên $[0, 1]$ tạo thành một vành $C[0, 1]$, vì tổng và tích của các hàm liên tục là liên tục.

Vành $C[0, 1]$ có các tích của những hàm khác không mà bằng không. Cho $f(x) = \max(0, \tfrac12 - x)$ và $g(x) = \max(0, x - \tfrac12)$. Khi đó $f$ và $g$ liên tục và khác không, và tại mỗi điểm một trong hai hàm bằng $0$. Vậy $fg = 0$.

## Số nguyên Gauss và các vành số khác

Các số nguyên Gauss là các số phức $a + bi$ với $a$ và $b$ thuộc $\mathbb{Z}$. Chúng tạo thành vành $\mathbb{Z}[i]$. Tổng của hai số nguyên Gauss là một số nguyên Gauss, và tích cũng vậy:
$$ (a + bi)(c + di) = (ac - bd) + (ad + bc)i . $$
Các tiên đề vành đúng vì chúng đúng trong $\mathbb{C}$. Trên mặt phẳng, $\mathbb{Z}[i]$ là lưới các điểm có tọa độ nguyên, như trong @fig:rng-gaussian-lattice. Phép nhân với $i$ gửi $a + bi$ tới $-b + ai$, đó là một phép quay một phần tư vòng quanh $0$, nên nó ánh xạ lưới lên chính nó.

::: figure fig:rng-gaussian-lattice {fig=a4-rng-gaussian-lattice width=0.6}
Các số nguyên Gauss như lưới các điểm nguyên của mặt phẳng. Bốn điểm được khoanh tròn là $1, i, -1, -i$. Điểm $z = 2 + i$ đi tới $iz = -1 + 2i$ qua một phép quay một phần tư vòng, và các điểm $z, iz, -z, -iz$ là các đỉnh của một hình vuông tâm $0$.
:::

Tương tự, $\mathbb{Z}[\sqrt{2}] = \{a + b\sqrt{2} : a, b \in \mathbb{Z}\}$ là một vành nằm trong $\mathbb{R}$, vì
$$ (a + b\sqrt{2})(c + d\sqrt{2}) = (ac + 2bd) + (ad + bc)\sqrt{2} . $$
Chương 3 nghiên cứu các vành $\mathbb{Z}[\sqrt{d}]$ này và các phần tử khả nghịch của chúng. Một sự kiện đã thấy được ngay: $(1 + \sqrt{2})(-1 + \sqrt{2}) = 1$, nên $1 + \sqrt{2}$ có nghịch đảo trong $\mathbb{Z}[\sqrt{2}]$.

## Các quaternion

A3 đã dùng tám quaternion $\pm 1, \pm i, \pm j, \pm k$ như một nhóm (@def:cos-quaternion). Vành của Hamilton chứa mọi tổ hợp thực của chúng. Các quaternion là các biểu thức
$$ q = a + bi + cj + dk, \qquad a, b, c, d \in \mathbb{R} , $$
cộng theo từng số hạng và nhân theo các luật phân phối và các quy tắc
$$ i^2 = j^2 = k^2 = ijk = -1, \qquad ij = k = -ji, \quad jk = i = -kj, \quad ki = j = -ik , $$ {#eq:rng-hamilton-rules}
trong đó các số thực giao hoán với $i$, $j$ và $k$. Ta viết $\mathbb{H}$ cho tập này.

Tính kết hợp không rõ ràng từ các quy tắc. A3 đã giải quyết nó cho $Q_8$ bằng các ma trận phức $2 \times 2$, và cũng các ma trận đó giải quyết nó ở đây. Gửi $a + bi + cj + dk$ tới
$$ \begin{bmatrix} a + bi & c + di \\ -c + di & a - bi \end{bmatrix} = \begin{bmatrix} z & w \\ -\bar w & \bar z \end{bmatrix}, \qquad z = a + bi, \quad w = c + di . $$
Ảnh của $i$, $j$ và $k$ là các ma trận $\mathbf{i}$, $\mathbf{j}$ và $\mathbf{k}$ của A3, chúng thỏa mãn @eq:rng-hamilton-rules. Tổng và tích của hai ma trận có dạng này lại có dạng này. Vậy $\mathbb{H}$ là một bản sao của một tập các ma trận phức đóng với phép cộng và phép nhân, và các luật kết hợp và phân phối đúng ở đó. Do đó $\mathbb{H}$ là một vành, và nó không giao hoán.

Với $q = a + bi + cj + dk$, liên hợp là $\bar q = a - bi - cj - dk$. Một phép tính ngắn với @eq:rng-hamilton-rules cho
$$ q \bar q = \bar q q = a^2 + b^2 + c^2 + d^2 . $$ {#eq:rng-quaternion-norm}
Đây là định thức của ma trận của $q$, tức là $|z|^2 + |w|^2$. Nó là một số thực, và nó bằng $0$ chỉ khi $q = 0$. Vậy mỗi $q \neq 0$ có nghịch đảo $q^{-1} = \bar q / (a^2 + b^2 + c^2 + d^2)$. @exr:rng-quaternions-division yêu cầu các chi tiết.

## Vành các tập con của một tập

Cho $S$ là một tập, và cho $\mathcal{P}(S)$ là [[power-set|tập lũy thừa]] của nó. Với các tập con $A$ và $B$, đặt
$$ A + B = (A \setminus B) \cup (B \setminus A), \qquad AB = A \cap B . $$
Tổng là hiệu đối xứng: các phần tử nằm trong đúng một trong hai tập $A$ và $B$. Với các phép toán này, $\mathcal{P}(S)$ là một vành giao hoán. Phần tử không của nó là $\emptyset$, phần tử đơn vị là $S$, và $-A = A$, vì $A + A = \emptyset$. Mọi phần tử thỏa mãn $A^2 = A$. @fig:rng-subset-ring vẽ vành này cho một tập có ba phần tử.

::: figure fig:rng-subset-ring {fig=a4-rng-subset-ring width=0.95}
Vành các tập con của $S = \{1, 2, 3\}$. Bên trái: tám tập con, từ $\emptyset$ ở dưới cùng tới $S$ ở trên cùng, với một đoạn thẳng nối mỗi tập con với mỗi tập con có thêm một phần tử. Ở giữa: hai tập con $A$ và $B$; tổng $A + B$ của chúng là phần được tô, nằm trong đúng một trong hai tập. Bên phải: tích $AB = A \cap B$ của chúng, được tô.
:::

Các tiên đề dễ kiểm tra hơn qua các [[indicator-function|hàm chỉ thị]]. Gửi $A$ tới hàm chỉ thị $\chi_A : S \to \mathbb{Z}/2$ của nó, với $\chi_A(s) = 1$ khi $s \in A$. Khi đó $\chi_{A + B} = \chi_A + \chi_B$ và $\chi_{AB} = \chi_A \chi_B$, tính modulo $2$ tại mỗi điểm. Vậy $\mathcal{P}(S)$ là một bản sao của vành hàm $(\mathbb{Z}/2)^S$, và các tiên đề đúng ở đó.

## Tích của các vành

Với các vành $R$ và $S$, tích $R \times S$ là tập các cặp $(r, s)$ với các phép toán ở từng vị trí:
$$ (r, s) + (r', s') = (r + r', s + s'), \qquad (r, s)(r', s') = (rr', ss') . $$
Phần tử không của nó là $(0, 0)$, và phần tử đơn vị là $(1, 1)$. Trong $\mathbb{Z} \times \mathbb{Z}$, các phần tử khác không $(1, 0)$ và $(0, 1)$ có tích $(0, 0)$. Chương 7 chỉ ra rằng $\mathbb{Z}/6$ và $\mathbb{Z}/2 \times \mathbb{Z}/3$ là cùng một vành dưới một dạng mới, nhờ định lý phần dư Trung Hoa.

::: check chk:rng-examples
1. Tính $(1 + 2i)(3 - i)$ trong $\mathbb{Z}[i]$ và $(1 + \sqrt{2})^2$ trong $\mathbb{Z}[\sqrt{2}]$.
2. Tính $(1 + i)(1 + j)$ và $(1 + j)(1 + i)$ trong $\mathbb{H}$.
3. Trong $\mathcal{P}(\{1, 2, 3\})$, tìm $\{1, 2\} + \{2, 3\}$ và $\{1, 2\}\{2, 3\}$. Tập $X$ nào thỏa mãn $\{1, 2\} + X = \{3\}$?
4. Tìm hai ma trận khác không $A$ và $B$ trong $M_2(\mathbb{Z})$ với $AB = 0$ và $BA \neq 0$.
:::
