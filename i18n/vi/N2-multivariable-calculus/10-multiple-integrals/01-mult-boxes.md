---
title: Tích phân trên một hộp
source: content/N2-multivariable-calculus/10-multiple-integrals/01-mult-boxes.md
source_hash: "7af52aa9"
translator: agent
reviewed_by: ""
---

Trong N1 ta đã lấy tích phân trên một khoảng đóng $[a, b]$. Trong $\mathbb{R}^n$, các tập đơn giản nhất đóng cùng vai trò là các hộp: tích của các khoảng đóng. Một hộp trong $\mathbb{R}^2$ là một hình chữ nhật có các cạnh song song với các trục, và một hộp trong $\mathbb{R}^3$ là một hình hộp chữ nhật như một viên gạch.

::: definition def:box (Hộp)
Một **hộp** trong $\mathbb{R}^n$ là một tập
$$ Q = [a_1, b_1] \times [a_2, b_2] \times \dots \times [a_n, b_n] = \{ \mathbf{x} \in \mathbb{R}^n : a_i \le x_i \le b_i \text{ với } i = 1, \dots, n \} , $$
với $a_i < b_i$ cho mỗi $i$. Thể tích của nó là tích các độ dài cạnh của nó,
$$ v(Q) = (b_1 - a_1)(b_2 - a_2) \cdots (b_n - a_n) . $$
:::

::: lean def:box
:::

Trong $\mathbb{R}^2$ thể tích là diện tích, và trong $\mathbb{R}^1$ một hộp là một khoảng đóng và thể tích của nó là độ dài của nó. Một hộp là đóng và bị chặn, nên nó compact theo @thm:heine-borel.

## Phân hoạch của một hộp

Để cắt một hộp thành các hộp nhỏ hơn, ta cắt mỗi cạnh thành các khoảng, như trong @def:ri-partition.

::: definition def:box-partition (Phân hoạch của một hộp) {lean="none: thư viện này dùng tích phân Lebesgue của Mathlib và chưa có phân hoạch của một hộp"}
Cho $Q = [a_1, b_1] \times \dots \times [a_n, b_n]$ là một hộp. Một **phân hoạch của hộp** $Q$ là một bộ $P = (P_1, \dots, P_n)$, trong đó mỗi $P_i$ là một phân hoạch của khoảng $[a_i, b_i]$. Nếu $P_i$ cắt $[a_i, b_i]$ thành các khoảng $I_{i,1}, \dots, I_{i,k_i}$, thì các hộp con của $P$ là các hộp
$$ R = I_{1,j_1} \times I_{2,j_2} \times \dots \times I_{n,j_n} , $$
mỗi hộp ứng với một cách chọn các chỉ số $j_1, \dots, j_n$. Một phân hoạch $P'$ của $Q$ là mịn hơn $P$ nếu mỗi $P'_i$ chứa mọi điểm của $P_i$.
:::

Một phân hoạch có $k_1 k_2 \cdots k_n$ hộp con. @fig:mult-box-partition vẽ một phân hoạch của một hình chữ nhật với 4 khoảng trên một cạnh và 3 khoảng trên cạnh kia, nên có 12 hộp con. Hai hộp con gặp nhau nhiều nhất là dọc theo một mặt, và chúng cùng nhau lấp đầy $Q$.

::: figure fig:mult-box-partition {fig=n2-box-partition width=0.55}
Một phân hoạch của hộp $Q = [0, 3] \times [0, 2]$. Cạnh $[0, 3]$ được cắt tại $0.8$, $1.5$ và $2.3$, và cạnh $[0, 2]$ tại $0.7$ và $1.2$. Có $4 \cdot 3 = 12$ hộp con, và hộp con $[0.8, 1.5] \times [1.2, 2]$ được tô bóng.
:::

::: lemma lem:mult-volume-sum (Các thể tích cộng lại) {lean="none: phát biểu dùng phân hoạch của một hộp, mà thư viện này chưa định nghĩa"}
Cho $P$ là một phân hoạch của hộp $Q$. Khi đó tổng thể tích các hộp con của $P$ bằng $v(Q)$.
:::

::: proof
Cho $P_i$ cắt $[a_i, b_i]$ thành $k_i$ khoảng, và viết $h_{i,j}$ cho độ dài của khoảng thứ $j$. Tổng các độ dài này bằng $b_i - a_i$. Khai triển tích của $n$ tổng này:
$$ v(Q) = \prod_{i=1}^n (b_i - a_i) = \prod_{i=1}^n \sum_{j=1}^{k_i} h_{i,j} = \sum_{j_1, \dots, j_n} h_{1,j_1} \cdots h_{n,j_n} . $$
Mỗi số hạng của tổng cuối là thể tích của một hộp con, và mỗi hộp con xuất hiện đúng một lần.
:::

Hai phân hoạch $P$ và $P'$ của $Q$ có một phân hoạch mịn chung: trên mỗi cạnh lấy tất cả các điểm của $P_i$ và của $P'_i$ gộp lại.

## Tổng dưới và tổng trên

Cho $f \colon Q \to \mathbb{R}$ bị chặn. Với mỗi hộp con $R$ của một phân hoạch $P$, đặt
$$ m_R(f) = \inf \{ f(\mathbf{x}) : \mathbf{x} \in R \} , \qquad M_R(f) = \sup \{ f(\mathbf{x}) : \mathbf{x} \in R \} . $$
Tổng dưới và tổng trên của $f$ ứng với $P$ là
$$ L(f, P) = \sum_R m_R(f) \, v(R) , \qquad U(f, P) = \sum_R M_R(f) \, v(R) , $$ {#eq:mult-sums}
với một số hạng cho mỗi hộp con $R$ của $P$. Khi $f \ge 0$ và $n = 2$, số hạng $m_R(f) \, v(R)$ là thể tích của một cột có đáy $R$ nằm dưới đồ thị của $f$, như trong @fig:mult-riemann-boxes ở đầu chương. Vậy tổng dưới là thể tích của một khối gồm các cột nằm dưới đồ thị, và tổng trên là thể tích của một khối gồm các cột chứa miền nằm dưới đồ thị.

::: lemma lem:mult-refinement (Làm mịn) {lean="none: phát biểu dùng tổng dưới và tổng trên ứng với các phân hoạch của một hộp, mà thư viện này chưa định nghĩa"}
Cho $f \colon Q \to \mathbb{R}$ bị chặn.

1. Nếu $P'$ mịn hơn $P$, thì $L(f, P) \le L(f, P')$ và $U(f, P') \le U(f, P)$.
2. Với hai phân hoạch bất kỳ $P$ và $P'$ của $Q$, $L(f, P) \le U(f, P')$.
:::

::: proof
1. Mỗi hộp con $R$ của $P$ bị $P'$ cắt thành các hộp con $R'$, và chúng lập thành một phân hoạch của $R$. Theo @lem:mult-volume-sum, tổng thể tích của chúng bằng $v(R)$. Trên mỗi $R'$, cận dưới đúng của $f$ không nhỏ hơn cận dưới đúng trên tập lớn hơn $R$, nên
$$ m_R(f) \, v(R) = \sum_{R' \subseteq R} m_R(f) \, v(R') \le \sum_{R' \subseteq R} m_{R'}(f) \, v(R') . $$
Cộng theo mọi $R$ để được $L(f, P) \le L(f, P')$. Chứng minh cho tổng trên cũng vậy, với bất đẳng thức theo chiều ngược lại.
2. Cho $P''$ là một phân hoạch mịn chung của $P$ và $P'$. Với một phân hoạch, $L(f, P'') \le U(f, P'')$, vì $m_R(f) \le M_R(f)$ trên mỗi hộp con. Cùng với phần 1,
$$ L(f, P) \le L(f, P'') \le U(f, P'') \le U(f, P') . $$
:::

## Tích phân

Vậy mỗi tổng dưới không vượt quá mỗi tổng trên. Định nghĩa tích phân bây giờ diễn ra như trong N1.

::: definition def:riemann-integral-box (Tích phân trên một hộp) {lean="none: thư viện này dùng tích phân Lebesgue của Mathlib và chưa có tích phân dưới và tích phân trên"}
Cho $Q$ là một hộp trong $\mathbb{R}^n$ và $f \colon Q \to \mathbb{R}$ bị chặn. Tích phân dưới của $f$ là cận trên đúng của $L(f, P)$ trên mọi phân hoạch $P$ của $Q$, và tích phân trên là cận dưới đúng của $U(f, P)$. Nếu chúng bằng nhau, $f$ khả tích trên $Q$, và giá trị chung của chúng là tích phân của $f$ trên $Q$,
$$ \int_Q f = \int_Q f(\mathbf{x}) \, d\mathbf{x} . $$
Với $n = 2$ ta cũng viết $\iint_Q f(x, y) \, dA$ và gọi nó là một **tích phân kép**. Với $n = 3$ ta viết $\iiint_Q f(x, y, z) \, dV$ và gọi nó là một **tích phân bội ba**. Tất cả chúng đều là các **tích phân bội**.
:::

Theo @lem:mult-refinement, tích phân dưới không vượt quá tích phân trên. Tiêu chuẩn của N1 (@thm:riemann-criterion) vẫn đúng với cùng chứng minh.

::: proposition prop:mult-riemann-criterion (Tiêu chuẩn Riemann trên một hộp) {lean="none: phát biểu dùng tổng dưới và tổng trên ứng với các phân hoạch của một hộp, mà thư viện này chưa định nghĩa"}
Một hàm bị chặn $f \colon Q \to \mathbb{R}$ khả tích khi và chỉ khi với mỗi $\varepsilon > 0$ có một phân hoạch $P$ của $Q$ với $U(f, P) - L(f, P) < \varepsilon$. Khi đó $L(f, P) \le \int_Q f \le U(f, P)$ với mỗi phân hoạch $P$.
:::

::: proof
Nếu $f$ khả tích với tích phân $I$, chọn $P'$ với $L(f, P') > I - \varepsilon/2$ và $P''$ với $U(f, P'') < I + \varepsilon/2$. Phân hoạch mịn chung $P$ của chúng có $U(f, P) - L(f, P) < \varepsilon$ theo @lem:mult-refinement. Ngược lại, với mỗi phân hoạch $P$, tích phân dưới và tích phân trên nằm giữa $L(f, P)$ và $U(f, P)$, nên chúng khác nhau ít hơn mọi $\varepsilon > 0$, và chúng bằng nhau.
:::

::: example ex:mult-xy (Hàm $xy$ trên hình vuông đơn vị)
Cho $f(x, y) = xy$ trên $Q = [0, 1] \times [0, 1]$, và cho $P$ cắt cả hai cạnh thành $n$ phần bằng nhau. Hộp con $R_{ij} = [\frac{i-1}{n}, \frac{i}{n}] \times [\frac{j-1}{n}, \frac{j}{n}]$ có thể tích $1/n^2$. Vì $f$ tăng theo $x$ và theo $y$, giá trị nhỏ nhất của nó trên $R_{ij}$ là $(i - 1)(j - 1)/n^2$ và giá trị lớn nhất là $ij/n^2$. Tổng kép tách thành một tích:
$$ L(f, P) = \frac{1}{n^4} \sum_{i=1}^n \sum_{j=1}^n (i - 1)(j - 1) = \frac{1}{n^4} \Big( \sum_{i=1}^n (i - 1) \Big)^2 = \Big( \frac{n - 1}{2n} \Big)^2 . $$
Tương tự, $U(f, P) = \big(\frac{n + 1}{2n}\big)^2$. Hiệu là $U - L = \frac{(n+1)^2 - (n-1)^2}{4n^2} = \frac1n$, nên $f$ khả tích theo @prop:mult-riemann-criterion. Cả hai tổng đều dần tới $\frac14$, nên $\iint_Q xy \, dA = \frac14$.
:::

Như trong N1 (@def:riemann-sum), một tổng Riemann chọn một điểm $\mathbf{t}_R$ trong mỗi hộp con và lập $\sum_R f(\mathbf{t}_R) \, v(R)$. Nó nằm giữa $L(f, P)$ và $U(f, P)$, nên với một hàm khả tích, nó gần tích phân khi $U(f, P) - L(f, P)$ nhỏ.

::: check chk:mult-boxes
1. Cho $f(x, y) = x + y$ trên $Q = [0, 1] \times [0, 2]$, và cắt mỗi cạnh thành hai khoảng bằng nhau. Tính $L(f, P)$ và $U(f, P)$.
2. Chứng minh rằng một hàm hằng $c$ khả tích trên mỗi hộp $Q$, với $\int_Q c = c \, v(Q)$.
:::
