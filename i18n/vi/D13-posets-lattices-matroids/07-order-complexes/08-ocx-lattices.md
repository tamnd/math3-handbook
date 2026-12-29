---
title: "Các nhãn cho dàn nửa môđula"
source: content/D13-posets-lattices-matroids/07-order-complexes/08-ocx-lattices.md
source_hash: "0a66b128"
translator: agent
reviewed_by: ""
---

Mọi dàn nửa môđula hữu hạn đều có một cách gán nhãn EL, và các nhãn đến từ các phần tử bất khả quy đối với hội của nó. Mục này chứng minh điều đó, rồi đọc ra hàm Möbius của các dàn phân phối và của $\Pi_4$.

Ta dùng các thuật ngữ của Chương 4. Một dàn là nửa môđula khi $x \wedge y \lessdot x$ kéo theo $y \lessdot x \vee y$ (@def:dml-semimodular), và một dàn nửa môđula hữu hạn là phân bậc (@thm:dml-semimodular). Theo @prop:dml-irreducible-join, một phần tử bất khả quy đối với hội $j$ phủ đúng một phần tử $j_*$, và mỗi $z < j$ thỏa mãn $z \le j_*$. Mỗi phần tử của một dàn hữu hạn là hội của các phần tử bất khả quy đối với hội nằm dưới nó.

Có một sự kiện đúng trong mọi dàn. Cho $x \lessdot y$ và cho $j$ là một phần tử bất kỳ. Khi đó
$$ x \vee j = y \quad\Longleftrightarrow\quad j \le y \text{ và } j \not\le x . $$ {#eq:ocx-cover-join}
Thật vậy, nếu $j \le y$ và $j \not\le x$ thì $x < x \vee j \le y$, nên $x \vee j = y$. Ngược lại, $x \vee j = y$ cho $j \le y$, và $j \not\le x$ vì $y \ne x$.

::: theorem thm:ocx-lattices (Các dàn nửa môđula có cách gán nhãn EL) {lean="none: Mathlib has `IsUpperModularLattice` and `SupIrred`, but not this theorem; planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Cho $L$ là một dàn nửa môđula hữu hạn có hạng $n \ge 1$. Liệt kê các phần tử bất khả quy đối với hội của nó thành $j_1, \dots, j_m$, sao cho $j_a < j_b$ kéo theo $a < b$. Với một quan hệ phủ $x \lessdot y$, đặt
$$ \lambda(x, y) = \min \{ a : x \vee j_a = y \} . $$
Khi đó $\lambda$ là một cách gán nhãn EL của $L$, và $\mu(\hat{0}, \hat{1}) = (-1)^n \cdot \#\{\text{các xích giảm của } L\}$.
:::

::: proof
Trước hết, $\lambda$ được xác định. Cho $x \lessdot y$. Phần tử $y$ là hội của các phần tử bất khả quy đối với hội nằm dưới nó, và $y \not\le x$, nên có một $j_a \le y$ với $j_a \not\le x$. Theo @eq:ocx-cover-join, $x \vee j_a = y$.

Cố định $x < y$, và dựng một xích $x = x_0 < x_1 < \dots$ trong $[x, y]$. Chừng nào $x_i \ne y$, cho $a_i$ là chỉ số $a$ nhỏ nhất với $j_a \le y$ và $j_a \not\le x_i$, và đặt $x_{i+1} = x_i \vee j_{a_i}$. Viết $j = j_{a_i}$.

Mỗi bước là một quan hệ phủ. Mỗi phần tử bất khả quy đối với hội $j_b < j$ có $b < a_i$ và $j_b \le y$, nên $j_b \le x_i$ theo cách chọn $a_i$. Phần tử $j_*$ là hội của các $j_b$ như vậy, nên $j_* \le x_i$. Ngoài ra $x_i \wedge j < j$, vì $j \not\le x_i$, nên $x_i \wedge j \le j_*$. Do đó $x_i \wedge j = j_* \lessdot j$, và tính nửa môđula cho $x_i \lessdot x_i \vee j = x_{i+1}$. Vậy xích này là một xích tối đại của $[x, y]$; nó kết thúc tại $y$, vì nó đi lên ở mỗi bước.

Các nhãn lần lượt là $a_0, a_1, \dots$. Theo @eq:ocx-cover-join, $\lambda(x_i, x_{i+1})$ là chỉ số $b$ nhỏ nhất với $j_b \le x_{i+1}$ và $j_b \not\le x_i$. Một chỉ số $b$ như vậy có $j_b \le y$, nên $b \ge a_i$, và $b = a_i$ thỏa mãn điều kiện. Các nhãn tăng ngặt. Các chỉ số $a < a_i$ với $j_a \le y$ có $j_a \le x_i \le x_{i+1}$, và $j_{a_i} \le x_{i+1}$, nên $a_{i+1} > a_i$.

Xích này đứng đầu một cách ngặt. Cho $c = (z_0, z_1, \dots)$ là một xích tối đại khác của $[x, y]$, và cho $p$ là chỉ số nhỏ nhất với $z_p \ne x_p$. Đặt $b = \lambda(z_{p-1}, z_p)$. Khi đó $j_b \le z_p \le y$ và $j_b \not\le z_{p-1} = x_{p-1}$, nên $b \ge a_{p-1}$. Nếu $b = a_{p-1}$ thì $z_p = x_{p-1} \vee j_b = x_p$, điều này sai. Vậy $b > a_{p-1}$, và hai từ khác nhau lần đầu tại vị trí $p$, nơi từ của $c$ lớn hơn.

Xích này là xích tăng duy nhất. Cho $c$ như trên, nhưng tăng, với các nhãn $b_1 < b_2 < \dots$, và đặt $a = a_{p-1}$. Khi đó $j_a \le y$ và $j_a \not\le z_{p-1}$. Cho $l$ là chỉ số nhỏ nhất với $j_a \le z_l$, nên $l \ge p$. Theo @eq:ocx-cover-join, $z_{l-1} \vee j_a = z_l$, nên $b_l \le a$. Nhưng $b_l \ge b_p > a$, điều này sai.

Vậy $\lambda$ là một cách gán nhãn EL. Công thức của $\mu$ là @thm:ocx-labelling.
:::

Các nhãn này lấy từ [@stanley2012, Example 3.14.5]. Ở đó Stanley phát biểu rằng chúng cho một cách gán nhãn R, tức là một cách gán nhãn đòi hỏi một xích tăng không ngặt duy nhất trong mỗi đoạn và không có điều kiện nào về thứ tự từ điển. [@wachs2007, Section 3.2.3] dùng cùng quy tắc đó với các nguyên tử của một dàn hình học, và Bài tập 3.2.14 của bà yêu cầu tìm một cách gán nhãn EL cho mọi dàn nửa môđula. Chứng minh trên dựng xích tăng bằng một lựa chọn tham lam. Theo định lý, $(-1)^{\rho(y) - \rho(x)} \mu(x, y)$ là số xích giảm của $[x, y]$, nên số này ít nhất bằng $0$. Đây là phần 1 của @thm:mfl-sign, theo một con đường thứ hai.

::: corollary cor:ocx-distributive (Các dàn phân phối) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Cho $L$ là một dàn phân phối hữu hạn có $m \ge 1$ phần tử bất khả quy đối với hội, được liệt kê như trong @thm:ocx-lattices. Với một quan hệ phủ $x \lessdot y$, nhãn $\lambda(x, y)$ là chỉ số của phần tử duy nhất của $\varphi(y) \setminus \varphi(x)$. Mỗi xích tối đại có các nhãn $1, \dots, m$, mỗi nhãn xuất hiện một lần. Ngoài ra $\mu(\hat{0}, \hat{1}) = (-1)^m$ nếu $\operatorname{Irr}(L)$ là một phản xích, và $\mu(\hat{0}, \hat{1}) = 0$ trong trường hợp ngược lại.
:::

::: proof
Một dàn phân phối là môđula, và một dàn môđula là nửa môđula (@sec:dml-distributive và @sec:dml-semimodular). Theo @thm:brk-birkhoff và @eq:brk-cover, $\varphi(y) = \varphi(x) \cup \{j_c\}$ với một chỉ số $c$ duy nhất. Theo @eq:ocx-cover-join, đẳng thức $x \vee j_a = y$ đúng khi và chỉ khi $j_a \in \varphi(y) \setminus \varphi(x)$, tức là khi $a = c$. Vậy $\lambda(x, y) = c$. Dọc theo một xích tối đại, các tập $\varphi$ lớn dần từ $\varnothing$ tới $\operatorname{Irr}(L)$, mỗi bước thêm một phần tử, nên mỗi nhãn xuất hiện một lần. Theo @prop:brk-maximal-chains, từ của một xích tối đại là danh sách các chỉ số của một mở rộng tuyến tính của $\operatorname{Irr}(L)$, và mọi mở rộng tuyến tính đều xuất hiện.

Một từ giảm có các chữ cái phân biệt là $m, m - 1, \dots, 1$. Từ này xuất hiện khi và chỉ khi $j_m, \dots, j_1$ là một mở rộng tuyến tính. Nếu $j_a < j_b$ thì $a < b$ theo cách chọn danh sách, và danh sách đảo ngược này đặt $j_b$ trước $j_a$. Vậy xích giảm tồn tại khi và chỉ khi $\operatorname{Irr}(L)$ là một phản xích, và khi đó nó là duy nhất. Hạng của $L$ là $m$ theo @cor:brk-length, và @thm:ocx-lattices cho các giá trị.
:::

Chẳng hạn, dàn ước $D_{12}$ có $\operatorname{Irr} = \{2, 4, 3\}$ với $2 < 4$, nên $\mu(1, 12) = 0$, như trong @sec:ocx-hall.

::: example ex:ocx-pi4 (Dàn phân hoạch $\Pi_4$)
Mỗi phân hoạch của $[4]$ khác $\hat{0}$ là hội của các nguyên tử $ij$ với $i$ và $j$ nằm trong cùng một khối. Vậy các phần tử bất khả quy đối với hội của $\Pi_4$ là sáu nguyên tử của nó, và ta liệt kê chúng thành
$$ 12,\ 13,\ 14,\ 23,\ 24,\ 34 , $$
với các chỉ số từ $1$ tới $6$. Chẳng hạn, $\lambda(12, 124) = 3$, vì $12 \vee 12 = 12$, $12 \vee 13 = 123$ và $12 \vee 14 = 124$. Xích tăng của $\Pi_4$ là $\hat{0} \lessdot 12 \lessdot 123 \lessdot \hat{1}$, với từ $(1, 2, 3)$. Trong $18$ xích tối đại, có đúng sáu xích giảm:

- $\hat{0} \lessdot 14 \lessdot 134 \lessdot \hat{1}$ với $(3, 2, 1)$, và $\hat{0} \lessdot 23 \lessdot 14|23 \lessdot \hat{1}$ với $(4, 3, 1)$;
- $\hat{0} \lessdot 24 \lessdot 13|24 \lessdot \hat{1}$ với $(5, 2, 1)$, và $\hat{0} \lessdot 24 \lessdot 234 \lessdot \hat{1}$ với $(5, 4, 1)$;
- $\hat{0} \lessdot 34 \lessdot 134 \lessdot \hat{1}$ với $(6, 2, 1)$, và $\hat{0} \lessdot 34 \lessdot 234 \lessdot \hat{1}$ với $(6, 4, 1)$.

Vậy $\mu(\hat{0}, \hat{1}) = (-1)^3 \cdot 6 = -6$, như @thm:mob-partition-lattice cho với $n = 4$. @fig:ocx-labels vẽ sáu xích này.
:::

::: figure fig:ocx-labels {fig=d13-ocx-labels width=0.55}
Hợp của sáu xích giảm của $\Pi_4$ với các nhãn của @ex:ocx-pi4. Mỗi quan hệ phủ mang nhãn của nó. Mỗi đường đi trong sáu đường đi từ $\hat{0}$ lên $\hat{1}$ là một xích giảm.
:::

Chương trình tính các nhãn này từ một danh sách các phần tử bất khả quy đối với hội. Nó kiểm tra @thm:ocx-lattices trên cả $33$ dàn nửa môđula có từ $2$ tới $7$ phần tử, và trên $\Pi_2, \dots, \Pi_4$; với $\Pi_2, \dots, \Pi_6$ nó tìm được lần lượt $1, 2, 6, 24, 120$ xích giảm.

```go file=examples/D13/ordercomplex/labels.go region=semimodular
// SemimodularLabels returns the labelling of a finite semimodular lattice l by the list irr of its join-irreducible
// elements in the order of a linear extension: the label of x < y is the least index a with x v irr[a] = y.
func SemimodularLabels(l *lattice.Lattice, irr []int) Labelling {
    return func(x, y int) int {
        for a, j := range irr {
            if l.Join(x, j) == y {
                return a + 1
            }
        }
        return 0
    }
}
```

::: check chk:ocx-lattices

1. Trong $\Pi_4$ với danh sách của @ex:ocx-pi4, tính $\lambda(\hat{0}, 24)$, $\lambda(24, 13|24)$ và $\lambda(13|24, \hat{1})$.
2. Trong $B_3$, các phần tử bất khả quy đối với hội là $\{1\}, \{2\}, \{3\}$. Chỉ ra rằng các nhãn của @thm:ocx-lattices chính là các nhãn của @ex:ocx-boolean-labels.
3. Dùng @cor:ocx-distributive, tìm $\mu(\hat{0}, \hat{1})$ cho xích $0 < 1 < 2$.
:::
