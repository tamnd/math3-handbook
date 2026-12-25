---
title: Tập sắp thứ tự
source: content/D2-combinatorics/09-mobius-inversion/01-mob-posets.md
source_hash: "bbecaa10"
translator: agent
reviewed_by: ""
---

F1 định nghĩa một [[partial-order|thứ tự bộ phận]] trên một tập hợp là một quan hệ phản xạ, phản đối xứng và bắc cầu, và vẽ một tập sắp thứ tự hữu hạn bằng [[hasse-diagram|biểu đồ Hasse]] của nó. Mục này bổ sung các từ mà phần còn lại của chương cần: xích và phản xích, đoạn, hạng và tích.

Ta viết $s \le t$ cho thứ tự của một tập sắp thứ tự $P$, chỗ F1 viết $s \preceq t$, và viết $s < t$ khi $s \le t$ và $s \ne t$. Như trong F1, $t$ phủ $s$ khi $s < t$ và không có $u$ nào thỏa mãn $s < u < t$. Một phần tử nhỏ nhất của $P$, nếu có, được viết là $\hat{0}$, và một phần tử lớn nhất là $\hat{1}$.

## Xích và phản xích

::: definition def:mob-chain (Xích)
Một **xích** trong một tập sắp thứ tự $P$ là một tập con $C \subseteq P$ trong đó hai phần tử bất kỳ đều so sánh được: $s \le t$ hoặc $t \le s$. Một xích hữu hạn có $k + 1$ phần tử có độ dài $k$. Một xích là tối đại nếu không thể thêm phần tử nào khác của $P$ vào nó mà kết quả vẫn là một xích.
:::

::: lean def:mob-chain
:::

::: definition def:mob-antichain (Phản xích)
Một **phản xích** trong một tập sắp thứ tự $P$ là một tập con $A \subseteq P$ trong đó không có hai phần tử khác nhau nào so sánh được.
:::

::: lean def:mob-antichain
:::

Ta viết một xích hữu hạn dưới dạng $u_0 < u_1 < \dots < u_k$. Độ dài của nó đếm các bước, không đếm các phần tử. Một xích và một phản xích có nhiều nhất một phần tử chung, vì hai phần tử chung sẽ vừa so sánh được vừa không so sánh được. @fig:mob-chains cho thấy một xích và một phản xích trong các ước của 36.

::: figure fig:mob-chains {fig=d2-mob-chains width=0.6}
Các ước của 36 với quan hệ chia hết. Đường tô màu là xích tối đại $1 < 2 < 6 < 18 < 36$, có độ dài 4. Ba đĩa tô màu ở hàng giữa tạo thành phản xích $\{4, 6, 9\}$: không số nào trong ba số này chia hết số khác. Xích và phản xích gặp nhau tại 6.
:::

::: example ex:mob-chains-boolean (Xích và phản xích của các tập con)
Sắp các tập con của $[n]$ theo quan hệ bao hàm. Một xích tối đại là $\varnothing \subset \{a_1\} \subset \{a_1, a_2\} \subset \dots \subset [n]$, trong đó $a_1, \dots, a_n$ liệt kê $[n]$ theo một thứ tự nào đó. Vậy có $n!$ xích tối đại, mỗi xích có độ dài $n$. Với mỗi $k$, các tập con $k$ phần tử của $[n]$ tạo thành một phản xích cỡ $\binom{n}{k}$, vì hai tập khác nhau cùng cỡ không chứa nhau.
:::

Phản xích lớn nhất gồm các tập con của $[n]$ có cỡ $\binom{n}{\lfloor n/2 \rfloor}$. Đây là [định lý Sperner]{.idx}, mà một tập sau về tổ hợp cực trị sẽ chứng minh. Một tập sắp thứ tự cỡ $n$ là một xích khi phản xích lớn nhất của nó có cỡ 1, và là một phản xích khi xích dài nhất của nó có độ dài 0. @exr:mob-mirsky cho thấy xích và phản xích bù trừ cho nhau như thế nào.

## Đoạn

::: definition def:mob-interval (Đoạn)
Cho $P$ là một tập sắp thứ tự và $s \le t$ trong $P$. **Đoạn** $[s, t]$ là tập các $u \in P$ với $s \le u \le t$, với thứ tự của $P$.
:::

::: lean def:mob-interval
:::

::: definition def:mob-locally-finite (Tập sắp thứ tự hữu hạn địa phương)
Một tập sắp thứ tự là **hữu hạn địa phương** nếu mỗi đoạn của nó là một tập hữu hạn.
:::

::: lean def:mob-locally-finite
:::

Một đoạn chứa hai đầu mút của nó, và $[s, s] = \{s\}$. Mỗi đoạn $[s, t]$ là một tập sắp thứ tự với phần tử nhỏ nhất $s$ và phần tử lớn nhất $t$. Mọi tập sắp thứ tự hữu hạn đều hữu hạn địa phương, và ba tập sắp thứ tự vô hạn sau đây cũng vậy.

1. Các số $0, 1, 2, \dots$ với thứ tự thông thường. Đoạn $[s, t]$ là $\{s, s + 1, \dots, t\}$.
2. Các số nguyên dương sắp theo [[divides|tính chia hết]]. Đoạn $[a, b]$ là tập các bội của $a$ chia hết $b$.
3. Các tập con hữu hạn của $\{1, 2, 3, \dots\}$ sắp theo quan hệ bao hàm. Đoạn $[S, T]$ là tập các tập nằm giữa $S$ và $T$, và nó có $2^{\lvert T \rvert - \lvert S \rvert}$ phần tử.

Các số hữu tỉ với thứ tự thông thường không hữu hạn địa phương, vì $[0, 1]$ là vô hạn.

## Tập sắp thứ tự phân bậc

Các tập con của $[n]$ chia thành các tầng gồm các tập cỡ $k$, và mỗi bước của một xích tối đại đi lên một tầng. Nhiều tập sắp thứ tự trong chương này có các tầng như vậy.

::: definition def:mob-graded (Tập sắp thứ tự phân bậc) {lean="none: thư viện này chỉ có một hàm hạng tăng 1 theo mỗi quan hệ phủ, chưa có điều kiện về các dây chuyền cực đại"}
Một tập sắp thứ tự hữu hạn $P$ có phần tử nhỏ nhất $\hat{0}$ là **phân bậc** hạng $n$ nếu mỗi xích tối đại của $P$ có độ dài $n$. Hàm hạng $\rho$ của nó gán cho mỗi $t \in P$ độ dài của một xích tối đại của đoạn $[\hat{0}, t]$.
:::

Hàm hạng được định nghĩa tốt. Lấy $t \in P$, và cố định một xích tối đại $D$ gồm các phần tử $u \ge t$. Một xích tối đại của $[\hat{0}, t]$ nối tiếp bởi $D$ là một xích tối đại của $P$, nên độ dài của nó bằng $n$ trừ độ dài của $D$, như nhau với mọi xích của $[\hat{0}, t]$. Cùng lập luận đó cho $\rho(t) = \rho(s) + 1$ mỗi khi $t$ phủ $s$, và $\rho(\hat{0}) = 0$. Vậy bạn đọc hạng của một phần tử trên biểu đồ Hasse là số bước của nó phía trên $\hat{0}$, dọc theo bất kỳ đường đi lên nào.

Bốn tập sắp thứ tự của mục sau đều phân bậc. Các tập con của $[n]$ có hạng $\rho(S) = \lvert S \rvert$. Các ước của $n$ có hạng là số thừa số nguyên tố của $d$, tính cả bội, nên $\rho(12) = 3$. Các không gian con của $\mathbb{F}_p^n$ có hạng là số chiều của chúng, và một phân hoạch tập hợp của $[n]$ thành $k$ khối có hạng $n - k$.

## Tích

Cho $P$ và $Q$ là các tập sắp thứ tự. Tích $P \times Q$ của chúng là tập các cặp $(s, s')$ với $s \in P$ và $s' \in Q$, sắp theo $(s, s') \le (t, t')$ khi $s \le t$ trong $P$ và $s' \le t'$ trong $Q$. Đây là một thứ tự bộ phận, và đoạn $[(s, s'), (t, t')]$ là tích $[s, t] \times [s', t']$. Vậy tích của hai tập sắp thứ tự hữu hạn địa phương là hữu hạn địa phương. Tích của nhiều hơn hai tập sắp thứ tự được định nghĩa theo cùng cách.

Viết $C_k$ cho xích $\{0, 1, \dots, k\}$ với thứ tự thông thường. Tích $C_k \times C_m$ là một lưới gồm $(k + 1)(m + 1)$ điểm. Hai trong các dàn của mục sau là tích của các xích.

::: example ex:mob-divisors-product (Các ước như một tích các xích)
Cho $n = p_1^{a_1} \cdots p_r^{a_r}$ với các số nguyên tố $p_i$ khác nhau. Mỗi ước của $n$ là $d = p_1^{e_1} \cdots p_r^{e_r}$ với $0 \le e_i \le a_i$, và $d \mid d'$ khi và chỉ khi mỗi số mũ của $d$ không vượt quá số mũ tương ứng của $d'$. Vậy $d \mapsto (e_1, \dots, e_r)$ là một đẳng cấu từ các ước của $n$ lên $C_{a_1} \times \dots \times C_{a_r}$. Với $n = 36$ đây là lưới $C_2 \times C_2$ của @fig:mob-chains. Tương tự, một tập con $S$ của $[n]$ là vectơ gồm $n$ số không và số một đánh dấu các phần tử của nó, và các tập con của $[n]$ tạo thành tích của $n$ bản sao của $C_1$.
:::

::: check chk:mob-posets
1. Tìm độ dài của một xích tối đại trong các ước của 360, và số các xích như vậy.
2. Tìm một phản xích cỡ 3 trong các ước của 30, và chứng tỏ rằng không có phản xích nào cỡ 4.
3. Liệt kê đoạn $[2, 24]$ của các số nguyên dương sắp theo tính chia hết, và vẽ biểu đồ Hasse của nó.
:::
