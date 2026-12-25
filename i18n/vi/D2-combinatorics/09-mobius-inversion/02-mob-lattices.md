---
title: Dàn
source: content/D2-combinatorics/09-mobius-inversion/02-mob-lattices.md
source_hash: "1870c4f1"
translator: agent
reviewed_by: ""
---

Trong các tập con của một tập hợp, hai tập $S$ và $T$ có một tập nhỏ nhất nằm trên cả hai, là hợp của chúng, và một tập lớn nhất nằm dưới cả hai, là giao của chúng. Trong các ước của $n$, bội chung nhỏ nhất và ước chung lớn nhất đóng các vai trò này. Mục này đặt tên cho các tập sắp thứ tự có tính chất đó và giới thiệu bốn dàn của chương.

## Infimum và supremum

::: definition def:mob-lattice (Dàn)
Một **dàn** là một tập sắp thứ tự $L$ trong đó hai phần tử $s, t$ bất kỳ có một [[least-upper-bound|cận trên nhỏ nhất]] $s \vee t$, gọi là supremum của chúng, và một [[greatest-lower-bound|cận dưới lớn nhất]] $s \wedge t$, gọi là infimum của chúng.
:::

::: lean def:mob-lattice
:::

Theo F1, cận trên nhỏ nhất là duy nhất khi nó tồn tại, nên $s \vee t$ và $s \wedge t$ được định nghĩa tốt. Bằng quy nạp, mỗi tập con hữu hạn khác rỗng của $L$ có một supremum và một infimum. Vậy một dàn hữu hạn có một phần tử nhỏ nhất $\hat{0}$, là infimum của mọi phần tử của nó, và một phần tử lớn nhất $\hat{1}$. Mỗi đoạn của một dàn lại là một dàn, với cùng các infimum và supremum.

Không phải tập sắp thứ tự nào có $\hat{0}$ và $\hat{1}$ cũng là một dàn. Lấy hai phần tử $a, b$ nằm trên $\hat{0}$, hai phần tử $c, d$ mà mỗi phần tử phủ cả $a$ lẫn $b$, và $\hat{1}$ nằm trên $c$ và $d$. Khi đó $a$ và $b$ có hai cận trên $c$ và $d$, không so sánh được với nhau, nên $a \vee b$ không tồn tại.

## Bốn dàn

Các tập con của một tập hợp $S$, sắp theo quan hệ bao hàm, tạo thành **dàn Boole** $B_S$, với $T \vee U = T \cup U$ và $T \wedge U = T \cap U$. Ta viết $B_n$ thay cho $B_{[n]}$. Nó có $2^n$ phần tử và hạng $n$. @fig:mob-boolean vẽ $B_4$.

::: figure fig:mob-boolean {fig=d2-mob-boolean width=0.75}
Dàn Boole $B_4$ của các tập con của $\{1, 2, 3, 4\}$, với tập rỗng ở đáy. Các hàng chứa các tập cỡ 0 đến 4, với $1, 4, 6, 4, 1$ phần tử. Đoạn $[\{1\}, \{1, 2, 3\}]$ được tô màu. Nó là một hình vuông, một bản sao của $B_2$.
:::

Các ước của một số nguyên dương $n$, sắp theo tính chia hết, tạo thành **dàn ước** $D_n$, với $a \vee b = \operatorname{lcm}(a, b)$ và $a \wedge b = \gcd(a, b)$. Theo @ex:mob-divisors-product, nó là một tích các xích, mỗi xích ứng với một thừa số nguyên tố của $n$. @fig:mob-divisor vẽ $D_{60}$, với $60 = 2^2 \cdot 3 \cdot 5$, như hình hộp $C_2 \times C_1 \times C_1$.

::: figure fig:mob-divisor {fig=d2-mob-divisor width=0.7}
Dàn ước $D_{60}$, vẽ thành một hình hộp. Các cạnh nhân với 2, với 3 và với 5 mỗi loại có màu riêng, và chúng chỉ theo ba hướng. 12 ước nằm ở các đỉnh của hai hình lập phương chồng lên nhau.
:::

Các không gian con của $\mathbb{F}_p^n$, sắp theo quan hệ bao hàm, tạo thành dàn $L_n(p)$, với $U \vee W = U + W$ và $U \wedge W = U \cap W$. Hàm hạng của nó là số chiều, và theo @thm:qan-subspace-count nó có $\binom{n}{k}_p$ phần tử hạng $k$. @fig:mob-subspace vẽ $L_3(2)$, với 7 đường thẳng và 7 mặt phẳng của mặt phẳng Fano ở Chương 4.

::: figure fig:mob-subspace {fig=d2-mob-subspace width=1.0}
Dàn $L_3(2)$ của các không gian con của $\mathbb{F}_2^3$. Mỗi đường thẳng được gọi tên theo vectơ khác không của nó, và mỗi mặt phẳng theo ba vectơ khác không mà nó chứa. Mặt phẳng $\{001, 010, 011\}$ và ba đường thẳng mà nó chứa được tô màu. Mỗi đường thẳng nằm trong 3 mặt phẳng, và mỗi mặt phẳng chứa 3 đường thẳng.
:::

Dàn thứ tư là dàn của @fig:mob-opening.

::: definition def:mob-partition-lattice (Dàn phân hoạch)
Cho $\sigma$ và $\tau$ là các phân hoạch tập hợp của $[n]$. Khi đó $\sigma$ mịn hơn $\tau$, viết là $\sigma \le \tau$, nếu mỗi khối của $\sigma$ nằm trong một khối của $\tau$. Các phân hoạch tập hợp của $[n]$ sắp theo quan hệ mịn hơn tạo thành **dàn phân hoạch** $\Pi_n$.
:::

::: lean def:mob-partition-lattice
:::

Quan hệ mịn hơn là một thứ tự bộ phận. Phần tử nhỏ nhất $\hat{0}$ của $\Pi_n$ là phân hoạch thành $n$ tập một phần tử, và phần tử lớn nhất $\hat{1}$ là phân hoạch có một khối. Infimum $\sigma \wedge \tau$ có các khối là các giao khác rỗng của một khối của $\sigma$ với một khối của $\tau$. Supremum $\sigma \vee \tau$ đặt $i$ và $j$ vào cùng một khối khi có một dãy $i = i_0, i_1, \dots, i_m = j$ mà hai phần tử kề nhau bất kỳ nằm trong cùng một khối của $\sigma$ hoặc của $\tau$. Vậy $\Pi_n$ là một dàn. Số phần tử của nó là [[bell-number|số Bell]] của D1, và nó phân bậc với hạng $n - k$ cho một phân hoạch thành $k$ khối. Có $S(n, k)$ phần tử hạng $n - k$.

Các đoạn của $\Pi_n$ là tích của các dàn phân hoạch nhỏ hơn, và sự kiện này dẫn dắt các phép tính của @sec:mob-computing.

::: proposition prop:mob-partition-intervals (Các đoạn của dàn phân hoạch) {lean="none: lattice isomorphisms of `Finpartition`, long"}
Cho $\sigma \le \tau$ trong $\Pi_n$, và giả sử các khối $T_1, \dots, T_m$ của $\tau$ chứa $c_1, \dots, c_m$ khối của $\sigma$. Khi đó $[\sigma, \tau]$ đẳng cấu với $\Pi_{c_1} \times \dots \times \Pi_{c_m}$. Đặc biệt $[\sigma, \hat{1}]$ đẳng cấu với $\Pi_k$, trong đó $k$ là số khối của $\sigma$.
:::

::: proof
Trước hết cho $\tau = \hat{1}$. Một phân hoạch $\pi \ge \sigma$ có mỗi khối là một hợp các khối của $\sigma$, nên nó là một phân hoạch tập hợp của tập gồm $k$ khối của $\sigma$. Ánh xạ này từ $[\sigma, \hat{1}]$ vào các phân hoạch của một tập $k$ phần tử là một song ánh, và nó giữ thứ tự mịn hơn theo cả hai chiều. Vậy $[\sigma, \hat{1}] \cong \Pi_k$.

Trong trường hợp tổng quát, một phân hoạch $\pi$ với $\sigma \le \pi \le \tau$ chia mỗi khối $T_j$ của $\tau$ thành các khối là hợp của các khối của $\sigma$. Vậy $\pi$ là một bộ các phân hoạch, với mỗi $j$ là một phân hoạch của $c_j$ khối của $\sigma$ nằm trong $T_j$, và mỗi bộ như vậy cho một $\pi$. Một lần nữa thứ tự được giữ theo cả hai chiều.
:::

## Dàn phân phối

Infimum và supremum của các tập hợp thỏa mãn luật $S \cap (T \cup U) = (S \cap T) \cup (S \cap U)$. Một dàn là [phân phối]{.idx} nếu $s \wedge (t \vee u) = (s \wedge t) \vee (s \wedge u)$ với mọi $s, t, u$. Các dàn Boole là phân phối, và các dàn ước cũng vậy, vì $\gcd(a, \operatorname{lcm}(b, c)) = \operatorname{lcm}(\gcd(a, b), \gcd(a, c))$ đúng với từng số nguyên tố. Hai dàn còn lại thì không. Trong $L_2(p)$ lấy ba đường thẳng khác nhau $U, W, Z$. Khi đó $U \cap (W + Z) = U$, nhưng $(U \cap W) + (U \cap Z) = \{\mathbf{0}\}$. Trong $\Pi_3$, ba phân hoạch có một cặp thất bại theo cùng cách. Một tập sau về tập sắp thứ tự và dàn nghiên cứu các dàn phân phối, và chứng tỏ rằng mỗi dàn phân phối hữu hạn là một dàn gồm các tập con đóng xuống dưới của một tập sắp thứ tự.

::: check chk:mob-lattices
1. Tính $12 \vee 18$ và $12 \wedge 18$ trong $D_{36}$, và tìm các phần tử của đoạn $[2, 36]$.
2. Trong $\Pi_4$, tính infimum và supremum của $\{1, 2\} \{3, 4\}$ và $\{1, 3\} \{2\} \{4\}$.
3. Cho $\sigma = \{1, 2\} \{3\} \{4, 5, 6\}$ trong $\Pi_6$. Có bao nhiêu phân hoạch $\tau \ge \sigma$?
:::
