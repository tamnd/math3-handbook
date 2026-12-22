---
title: Số Euler của hoán vị
source: content/D2-combinatorics/03-permutation-statistics/04-pst-eulerian.md
source_hash: "a5ecc2f6"
translator: agent
reviewed_by: ""
---

Số điểm giảm không có cùng phân phối với số nghịch thế. Các số của nó tạo thành một tam giác mới, mà Euler gặp năm 1755 khi ông tính tổng chuỗi $\sum_k k^n x^k$. Mục này đếm các hoán vị theo số điểm giảm, chứng minh hệ thức truy hồi của tam giác, và chứng minh hai đẳng thức của Worpitzky và của Euler bằng một phép đếm các từ.

## Tam giác

::: definition def:pst-eulerian-number (Số Euler của hoán vị)
Với $1 \le k \le n$, **số Euler của hoán vị** $A(n, k)$ là số hoán vị $w \in S_n$ với $\operatorname{des}(w) = k - 1$. [Đa thức Euler]{.idx} là $A_n(x) = \sum_{k=1}^{n} A(n, k) \, x^k$.
:::

::: lean def:pst-eulerian-number
:::

Vậy $A_n(x) = \sum_{w \in S_n} x^{\operatorname{des}(w) + 1}$, tức đa thức sinh của $\operatorname{des} + 1$. Việc dịch đi một làm các đẳng thức bên dưới gọn hơn. Ta theo Knuth [@knuth1998, Section 5.1.3]; các sách khác đếm theo $\operatorname{des}(w) = k$ và dịch chỉ số. Với $n = 3$, hoán vị $123$ không có điểm giảm nào, $132$, $213$, $231$ và $312$ có một, và $321$ có hai. Vậy $A(3, 1) = 1$, $A(3, 2) = 4$, $A(3, 3) = 1$.

::: proposition prop:pst-eulerian-recurrence (Hệ thức truy hồi của số Euler) {lean="none: insertion bijection on descents, long"}
$A(1, 1) = 1$, và với $n \ge 2$ và $1 \le k \le n$,
$$ A(n, k) = k \, A(n - 1, k) + (n - k + 1) \, A(n - 1, k - 1) , $$ {#eq:pst-eulerian-rec}
với $A(n - 1, 0) = A(n - 1, n) = 0$. Hơn nữa $A(n, k) = A(n, n + 1 - k)$.
:::

::: proof
Chèn $n$ vào $v \in S_{n-1}$, như trong chứng minh của @thm:pst-macmahon. Bốn loại khe thay đổi $\operatorname{des}$ như sau. Khe ở cuối và $\operatorname{des}(v)$ khe sau một điểm giảm giữ nguyên số điểm giảm: tại một điểm giảm $v_i > v_{i+1}$, kết quả $v_i < n > v_{i+1}$ đổi một điểm giảm lấy một điểm giảm khác. Khe ở đầu và các khe sau một điểm tăng thêm một điểm giảm. Vậy một $v$ có $k - 1$ điểm giảm cho $k$ hoán vị có $k - 1$ điểm giảm. Một $v$ có $k - 2$ điểm giảm thì có $n - 2 - (k - 2) = n - k$ điểm tăng, nên nó cho $n - k + 1$ hoán vị có $k - 1$ điểm giảm. Đó là @eq:pst-eulerian-rec.

Về tính đối xứng, phép [lấy bù]{.idx} $w \mapsto (n + 1 - w_1) \cdots (n + 1 - w_n)$ biến mỗi điểm giảm thành một điểm tăng và mỗi điểm tăng thành một điểm giảm. Vậy nó là một song ánh từ các hoán vị có $k - 1$ điểm giảm đến các hoán vị có $n - k$ điểm giảm.
:::

@fig:pst-eulerian-triangle cho thấy tam giác đến $n = 7$, bên cạnh tam giác Pascal cùng hình dạng. Các hàng của cả hai đều đối xứng. Các hàng của tam giác Pascal có tổng $2^{n-1}$ và các hàng của tam giác Euler có tổng $n!$. Quy tắc Pascal cộng hai số ở trên. Quy tắc Euler gán cho chúng trọng số $k$ và $n - k + 1$, tức số khe của mỗi loại.

::: figure fig:pst-eulerian-triangle {fig=d2-pst-eulerian-triangle width=1.0}
Trái: tam giác Pascal, $\binom{n-1}{k-1}$ ở hàng $n$. Phải: tam giác Euler, $A(n, k)$ ở hàng $n$. Các ô được tô màu minh họa @eq:pst-eulerian-rec với $n = 5$, $k = 3$: $66 = 3 \cdot 11 + 3 \cdot 11$.
:::

## Đẳng thức Worpitzky

::: theorem thm:pst-worpitzky (Đẳng thức Worpitzky) {lean="none: rests on the Eulerian recurrence or barred permutations"}
Với mỗi $n \ge 1$, như các đa thức theo $x$,
$$ x^n = \sum_{k=1}^{n} A(n, k) \binom{x + k - 1}{n} . $$ {#eq:pst-worpitzky}
:::

::: proof
Cả hai vế là đa thức theo $x$ có bậc không quá $n$, nên chỉ cần chứng minh đẳng thức với các số nguyên dương $x$. Khi đó $x^n$ đếm các từ $f = f(1) f(2) \cdots f(n)$ với các chữ trong $[x]$. Ta phân loại các từ này theo một hoán vị.

Với một từ $f$, gọi $w(f)$ là danh sách các vị trí $1, \dots, n$ theo thứ tự các chữ của chúng, các chữ bằng nhau xếp theo thứ tự tăng của vị trí. Vậy $f(w_1) \le f(w_2) \le \dots \le f(w_n)$. Nếu $w_i > w_{i+1}$ là một điểm giảm, các chữ $f(w_i)$ và $f(w_{i+1})$ không thể bằng nhau, vì các chữ bằng nhau giữ vị trí của chúng theo thứ tự. Vậy
$$ f(w_1) \le f(w_2) \le \dots \le f(w_n), \quad \text{với } f(w_i) < f(w_{i+1}) \text{ tại mỗi điểm giảm } i \text{ của } w . $$ {#eq:pst-compatible}
Ngược lại, với mỗi hoán vị $w$, mỗi dãy $a_1 \le \dots \le a_n$ trong $[x]$ với $a_i < a_{i+1}$ tại các điểm giảm của $w$ cho một từ, $f(w_i) = a_i$, và $w(f) = w$ với từ này.

Cố định $w$ có $d$ điểm giảm. Trừ khỏi $a_i$ số điểm giảm của $w$ đứng trước vị trí $i$. Phép này biến các dãy của @eq:pst-compatible thành các dãy $1 \le b_1 \le \dots \le b_n \le x - d$, và ngược lại. Theo @thm:stars-and-bars có $\binom{x - d + n - 1}{n}$ dãy như vậy, tức các đa tập cỡ $n$ lấy từ $[x - d]$, và hệ số nhị thức này bằng 0 khi $x \le d$. Vậy
$$ x^n = \sum_{w \in S_n} \binom{x - \operatorname{des}(w) + n - 1}{n} = \sum_{k=1}^{n} A(n, k) \binom{x + n - k}{n} . $$
Thay $k$ bằng $n + 1 - k$ và dùng $A(n, n + 1 - k) = A(n, k)$ từ @prop:pst-eulerian-recurrence.
:::

@fig:pst-worpitzky minh họa phép đếm. Với $n = 2$ và $x = 4$, 16 từ chia thành 10 từ với $f(1) \le f(2)$ và 6 từ với $f(1) > f(2)$, và $16 = \binom{5}{2} + \binom{4}{2}$. Với $n = 3$ và $x = 3$, $27 = 1 \cdot \binom{5}{3} + 4 \cdot \binom{4}{3} + 1 \cdot \binom{3}{3}$. Về mặt hình học, khối lập phương $[0, 1]^n$ chia thành $n!$ đơn hình $t_{w_1} \le \dots \le t_{w_n}$, mỗi đơn hình ứng với một thứ tự của các tọa độ. Đẳng thức Worpitzky đếm các điểm nguyên của khối lập phương $[x]^n$ theo từng đơn hình, sau khi bỏ các mặt ứng với các điểm giảm.

::: figure fig:pst-worpitzky {fig=d2-pst-worpitzky width=1.0}
Các từ $f \colon [n] \to [x]$ vẽ thành các điểm, tô màu theo số điểm giảm của hoán vị $w(f)$ của chúng: chấm đặc cho 0, chấm rỗng cho 1, chấm lớn cho 2. Trái, $n = 2$, $x = 4$: $10 + 6 = 16$. Phải, $n = 3$, $x = 3$: $10 + 16 + 1 = 27$.
:::

## Chuỗi Euler

::: theorem thm:pst-eulerian-gf (Chuỗi các lũy thừa) {lean="none: rests on Worpitzky"}
Với mỗi $n \ge 1$, như các chuỗi lũy thừa hình thức,
$$ \sum_{m \ge 0} m^n x^m = \frac{A_n(x)}{(1 - x)^{n+1}} . $$ {#eq:pst-eulerian-gf}
:::

::: proof
Theo @eq:pst-worpitzky với $x = m$,
$$ \sum_{m \ge 0} m^n x^m = \sum_{k=1}^{n} A(n, k) \sum_{m \ge 0} \binom{m + k - 1}{n} x^m . $$
Đặt $j = m + k - 1$. Vì $\binom{j}{n} = 0$ với $j < n$ và $k - 1 < n$, tổng bên trong bằng $x^{1-k} \sum_{j \ge n} \binom{j}{n} x^j$. Theo @prop:gf-negative-powers, $\sum_{j \ge n} \binom{j}{n} x^j = x^n / (1 - x)^{n+1}$. Vậy tổng bên trong bằng $x^{n+1-k} / (1 - x)^{n+1}$, và
$$ \sum_{m \ge 0} m^n x^m = \frac{1}{(1 - x)^{n+1}} \sum_{k=1}^{n} A(n, k) \, x^{n+1-k} . $$
Theo tính đối xứng $A(n, k) = A(n, n + 1 - k)$, tổng cuối cùng là $A_n(x)$.
:::

Với $n = 1$ đây là $\sum_m m x^m = x/(1 - x)^2$, và với $n = 2$ là $\sum_m m^2 x^m = (x + x^2)/(1 - x)^3$. Euler tìm ra các tử số ở dạng này [@euler1755]. Phép thử `TestEulerian` kiểm tra @eq:pst-eulerian-rec so với phép đếm điểm giảm với $n \le 9$, và kiểm tra @eq:pst-worpitzky cùng @eq:pst-eulerian-gf với $n \le 12$ bằng các đa thức của `examples/D2/poly`.

::: check chk:pst-eulerian
1. Tính hàng 5 của tam giác Euler từ hàng 4, $1, 11, 11, 1$, theo @eq:pst-eulerian-rec.
2. Kiểm tra @eq:pst-worpitzky với $n = 3$ và $x = 2$.
:::
