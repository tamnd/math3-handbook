---
title: "Xích đối xứng"
source: content/D7-extremal-combinatorics/06-set-systems/03-sset-symmetric-chains.md
source_hash: "a0faaa20"
translator: agent
reviewed_by: ""
---

Cận Sperner là kích thước của tầng ở giữa. Trong mục này ta xếp cả $2^n$ tập con vào các xích, với số xích bằng số thành viên của tầng ở giữa. Điều này chứng minh lại cận Sperner, vì một họ Sperner lấy không quá một tập từ mỗi xích. Nó còn cho nhiều hơn: có thể thay các xích bằng các lớp tập khác, và khi đó cùng phép đếm này giải được một bài toán về các tổng vectơ.

::: definition def:sset-symmetric-chain (Xích đối xứng)
Cho $n \ge 0$ và $0 \le r \le n/2$. Một *xích đối xứng* trong $\mathcal{P}([n])$ là một dãy các tập $A_r \subset A_{r+1} \subset \dots \subset A_{n-r}$, trong đó $\lvert A_i \rvert = i$ với mỗi $i$. Một **phân tích thành xích đối xứng** của $\mathcal{P}([n])$ là một phân hoạch của $\mathcal{P}([n])$ thành các xích đối xứng.
:::

Một xích đối xứng không bỏ qua kích thước nào, và nó bắt đầu ở dưới mức giữa bao xa thì kết thúc ở trên mức giữa bấy xa. Nếu $n$ chẵn, nó có thể chỉ gồm một tập có kích thước $n/2$. Vì $r \le \lfloor n/2 \rfloor \le n - r$, mỗi xích đối xứng chứa đúng một tập có kích thước $\lfloor n/2 \rfloor$. Vậy mỗi phân tích thành xích đối xứng có đúng $\binom{n}{\lfloor n/2 \rfloor}$ xích.

::: theorem thm:sset-symmetric-chains (De Bruijn, Tengbergen và Kruyswijk)
Với mỗi $n \ge 0$, họ $\mathcal{P}([n])$ có một phân tích thành xích đối xứng. Phân tích này có $\binom{n}{\lfloor n/2 \rfloor}$ xích.
:::

::: proof
Ta dùng quy nạp theo $n$. Với $n = 0$, một tập duy nhất $\emptyset$ là một xích đối xứng. Giả sử ta có một phân tích với $n$, và viết $x = n + 1$ cho phần tử mới. Từ mỗi xích $A_r \subset \dots \subset A_{n-r}$ ta lập hai dãy:
$$ A_r \subset A_{r+1} \subset \dots \subset A_{n-r} \subset A_{n-r} \cup \{x\} \quad \text{và} \quad A_r \cup \{x\} \subset \dots \subset A_{n-r-1} \cup \{x\} . $$ {#eq:sset-two-chains}
Nếu $r = n - r$ thì dãy thứ hai rỗng, và ta bỏ nó đi.

*Các dãy mới là xích đối xứng.* Các kích thước trong dãy thứ nhất chạy từ $r$ đến $n - r + 1 = (n+1) - r$. Các kích thước trong dãy thứ hai chạy từ $r + 1$ đến $n - r = (n + 1) - (r + 1)$. Trong cả hai dãy, hai tập liên tiếp khác nhau một phần tử.

*Chúng tạo thành một phân hoạch.* Một tập con của $[n+1]$ không chứa $x$ là một tập $A_i$ nào đó trong đúng một xích cũ. Nó xuất hiện một lần, trong dãy thứ nhất của xích này. Một tập con chứa $x$ có dạng $A_i \cup \{x\}$ với đúng một $A_i$. Nó xuất hiện trong dãy thứ nhất nếu $i = n - r$, và trong dãy thứ hai ở các trường hợp còn lại.

Số xích đã được tìm ra ngay trước định lý.
:::

::: example ex:sset-six-chains (Sáu xích với $n = 4$)
Với $n = 3$, cách dựng này cho ba xích
$$ \emptyset \subset 1 \subset 12 \subset 123, \quad 2 \subset 23, \quad 3 \subset 13 , $$
trong đó $12$ là cách viết gọn của $\{1, 2\}$. Mỗi xích cho hai xích với $n = 4$:
$$ \begin{aligned} & \emptyset \subset 1 \subset 12 \subset 123 \subset 1234, & & 4 \subset 14 \subset 124, \\ & 2 \subset 23 \subset 234, & & 24, \\ & 3 \subset 13 \subset 134, & & 34 . \end{aligned} $$
Tổng cộng có $5 + 3 + 3 + 3 + 1 + 1 = 16$ tập. @fig:sset-chains cho thấy sáu xích này. Mỗi xích đi qua một cặp.
:::

::: figure fig:sset-chains {fig=d7-sset-chains width=1}
Sáu xích đối xứng của $\mathcal{P}([4])$ trong @ex:sset-six-chains: bốn đường thẳng đứng đậm, và hai tập đơn lẻ $24$ và $34$. Các đường mảnh là các quan hệ bao hàm còn lại của @fig:sset-opening, và các cặp được đánh dấu. Trong mỗi tầng, các tập được xếp theo một thứ tự mới, sao cho không có hai xích nào cắt nhau. Một họ Sperner có không quá một thành viên trên mỗi xích, nên có không quá 6 thành viên.
:::

Có bao nhiêu xích ứng với mỗi độ dài? Trong một phân tích với $n$, mọi tập có kích thước $r \le n/2$ nằm trong một xích bắt đầu ở kích thước $r$ hoặc trước đó. Vậy có đúng
$$ \binom{n}{r} - \binom{n}{r-1} \quad \text{xích có } n + 1 - 2r \text{ thành viên} $$ {#eq:sset-chain-lengths}
với $0 \le r \le n/2$, trong đó $\binom{n}{-1} = 0$. Với $n = 4$, các số này là $1, 3, 2$ ứng với các độ dài $5, 3, 1$.

## Các tổng nằm gần nhau

Lấy $n$ số thực $x_1, \dots, x_n$ với $x_i \ge 1$. Chúng có $2^n$ tổng $\sum_{i \in S} x_i$, với một tổng cho mỗi $S \subseteq [n]$. Trong số các tổng này, có thể có bao nhiêu tổng nằm trong một khoảng mở có độ dài 1? J. E. Littlewood và A. C. Offord cần một cận như vậy cho công trình của họ về nghiệm của các đa thức ngẫu nhiên. P. Erdős thấy rằng định lý Sperner cho cận tốt nhất. Nếu $S \subset T$ là hai tập khác nhau thì hai tổng của chúng hơn kém nhau ít nhất 1, nên không cùng nằm trong khoảng này. Vậy các tập có tổng nằm trong khoảng này tạo thành một họ Sperner, và có không quá $\binom{n}{\lfloor n/2 \rfloor}$ tập như vậy.

::: example ex:sset-five-sums (Năm số)
Với năm số không nhỏ hơn 1, có 32 tổng, được đếm riêng cho mỗi tập. Một khoảng mở có độ dài 1 chứa không quá $\binom{5}{2} = 10$ tổng trong số đó. Các số $1, 1.1, 1.2, 1.3, 1.4$ đạt được cận này: mười tổng của hai số nằm từ $2.1$ đến $2.7$. Với các số $1, 1.3, 1.4, 1.7, 1.9$, khoảng tốt nhất có 8 tổng. @fig:sset-littlewood-offord cho thấy cả hai danh sách.
:::

::: figure fig:sset-littlewood-offord {fig=d7-sset-littlewood-offord width=1}
Cả 32 tổng của năm số trên trục số, với các tổng bằng nhau xếp chồng lên nhau. (a) Với $1, 1.1, 1.2, 1.3, 1.4$, khoảng mở từ $1.9$ đến $2.9$ chứa 10 tổng của hai số và không chứa tổng nào khác. (b) Với $1, 1.3, 1.4, 1.7, 1.9$, khoảng mở từ $4.05$ đến $5.05$ chứa 8 tổng: $4.1, 4.2, 4.3, 4.4, 4.6, 4.6, 4.9, 5$. Không có khoảng mở nào có độ dài 1 chứa nhiều hơn.
:::

Với các vectơ trong mặt phẳng, lập luận của Erdős không còn đúng. Nếu $S \subset T$, các vectơ thêm vào có thể triệt tiêu nhau, và hai tổng có thể bằng nhau. Nhưng cận này vẫn đúng trong mọi số chiều. Chứng minh của D. J. Kleitman thay các xích bằng các lớp trong đó hai tổng bất kỳ ở xa nhau, và lặp lại phép quy nạp trong @eq:sset-two-chains.

::: theorem thm:sset-littlewood-offord (Erdős; Kleitman)
Cho $d \ge 1$ và $n \ge 1$, và cho $v_1, \dots, v_n \in \mathbb{R}^d$ là các vectơ có độ dài $\lvert v_i \rvert \ge 1$. Với $S \subseteq [n]$, đặt $v_S = \sum_{i \in S} v_i$. Khi đó mỗi hình cầu mở có đường kính 1 chứa $v_S$ với không quá $\binom{n}{\lfloor n/2 \rfloor}$ tập $S$ trong số $2^n$ tập. Cận này là tốt nhất có thể.
:::

Kế hoạch: ta chia $\mathcal{P}([n])$ thành $\binom{n}{\lfloor n/2 \rfloor}$ lớp sao cho các tổng của hai tập khác nhau trong cùng một lớp có khoảng cách ít nhất là 1. Khi đó một hình cầu mở có đường kính 1 lấy không quá một tập từ mỗi lớp.

::: proof
Ta gọi một lớp $\{S_1, \dots, S_s\}$ gồm các tập con khác nhau của $[n]$ là *tách xa* nếu $\lvert v_{S_i} - v_{S_j} \rvert \ge 1$ với mọi $i \ne j$. Một lớp chỉ có một tập là tách xa.

*Phép quy nạp.* Ta khẳng định rằng với mỗi $n \ge 0$, họ $\mathcal{P}([n])$ có một phân hoạch thành các lớp tách xa. Ta cũng khẳng định rằng danh sách kích thước của các lớp này chính là danh sách độ dài của các xích trong @thm:sset-symmetric-chains. Với $n = 0$, có một lớp với một tập. Giả sử khẳng định đúng với $n$, và đặt $x = n + 1$ và $w = v_{n+1}$. Lấy một lớp có $s$ tập. Đánh số các tập của lớp này sao cho $S_s$ có tích vô hướng $\langle v_{S_i}, w \rangle$ lớn nhất trong các $i = 1, \dots, s$. Ta lập hai lớp
$$ \{ S_1, \dots, S_s, \; S_s \cup \{x\} \} \quad \text{và} \quad \{ S_1 \cup \{x\}, \dots, S_{s-1} \cup \{x\} \} . $$
Với $s = 1$, lớp thứ hai rỗng, và ta bỏ nó đi. Như trong chứng minh cho các xích, mỗi tập con của $[n+1]$ nằm trong đúng một lớp mới. Một lớp có kích thước $s$ cho các lớp có kích thước $s + 1$ và $s - 1$, đúng như một xích có độ dài $s$. Vậy hai danh sách kích thước vẫn bằng nhau.

*Các lớp mới là tách xa.* Trong lớp thứ hai, mọi tổng được cộng thêm cùng một vectơ $w$, nên các khoảng cách không đổi. Trong lớp thứ nhất, ta so sánh $S_s \cup \{x\}$ với $S_i$, trong đó $1 \le i \le s$:
$$ \langle v_{S_s} + w - v_{S_i}, \, w \rangle = \langle v_{S_s}, w \rangle - \langle v_{S_i}, w \rangle + \lvert w \rvert^2 \ge \lvert w \rvert^2 . $$
Theo bất đẳng thức Cauchy-Schwarz, vế trái không quá $\lvert v_{S_s} + w - v_{S_i} \rvert \cdot \lvert w \rvert$. Ta chia cho $\lvert w \rvert > 0$ và được $\lvert v_{S_s} + w - v_{S_i} \rvert \ge \lvert w \rvert \ge 1$.

*Cận.* Vậy $\mathcal{P}([n])$ được chia thành $\binom{n}{\lfloor n/2 \rfloor}$ lớp tách xa. Hai điểm trong một hình cầu mở có đường kính 1 có khoảng cách nhỏ hơn 1. Vậy hình cầu này chứa $v_S$ với không quá một tập $S$ trong mỗi lớp.

*Cận đạt được.* Cho mọi $v_i$ bằng cùng một vectơ đơn vị $u$, và đặt $m = \lfloor n/2 \rfloor$. Hình cầu mở có đường kính 1 với tâm $m u$ chứa $v_S$ với tất cả $\binom{n}{m}$ tập $S$ có $m$ phần tử.
:::

::: pitfall pit:sset-closed-ball (Hình cầu mở và hình cầu đóng)
Hình cầu phải là hình cầu mở. Cho mọi $v_i$ bằng cùng một vectơ đơn vị $u$, với $n = 2m + 1$. Hình cầu đóng có đường kính 1 và tâm $(m + \frac{1}{2}) u$ chứa các điểm $m u$ và $(m+1) u$. Vậy nó chứa $v_S$ với $\binom{n}{m} + \binom{n}{m+1}$ tập, gấp đôi cận của định lý.
:::

::: check chk:sset-symmetric-chains
1. Một phân tích với $n = 6$ có bao nhiêu xích đối xứng, và độ dài của chúng là bao nhiêu?
2. Vì sao @eq:sset-two-chains đặt $A_{n-r} \cup \{x\}$ ở cuối dãy thứ nhất, mà không đặt ở cuối dãy thứ hai?
3. Các số thực $x_1, \dots, x_n$ với $\lvert x_i \rvert \ge 1$ có thể âm. Với nhiều nhất bao nhiêu cách chọn dấu thì $\pm x_1 \pm \dots \pm x_n$ có thể nằm trong một khoảng mở có độ dài 2?
:::
