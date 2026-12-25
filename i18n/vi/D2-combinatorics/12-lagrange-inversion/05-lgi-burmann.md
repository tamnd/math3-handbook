---
title: Dạng Bürmann và các ứng dụng
source: content/D2-combinatorics/12-lagrange-inversion/05-lgi-burmann.md
source_hash: "60e023ce"
translator: agent
reviewed_by: ""
---

Các số đếm của mục trước là các hệ số của $T$ và của các lũy thừa của nó. Nhiều lớp được dựng từ cây bằng một phép dựng tiếp theo. Một ánh xạ là một tập các chu trình của các cây có gốc, và chuỗi của nó là $1/(1 - T)$ theo @eq:lbl-mappings. Một lớp như vậy có chuỗi $H(T)$ với một chuỗi đã biết $H$, và mục này tìm các hệ số của $H(T)$.

## Công thức Lagrange-Bürmann

::: theorem thm:lgi-burmann (Công thức Lagrange-Bürmann) {lean="none: rests on Lagrange inversion"}
Cho $\phi$ là một chuỗi lũy thừa hình thức với $\phi(0) \ne 0$, cho $T = x \, \phi(T)$ với $T(0) = 0$, và cho $H$ là một chuỗi lũy thừa hình thức.

1. Với $n \ge 1$,
$$ [x^n] \, H(T) = \frac{1}{n} [w^{n-1}] \, H'(w) \, \phi(w)^n . $$ {#eq:lgi-burmann}
2. Với $n \ge 0$,
$$ [x^n] \, \frac{H(T)}{1 - x \, \phi'(T)} = [w^n] \, H(w) \, \phi(w)^n . $$ {#eq:lgi-burmann-second}
:::

::: proof
1. Viết $H(w) = \sum_k h_k w^k$. Với $n \ge 1$, hằng số $h_0$ không đóng góp gì, và $T^k$ không có số hạng $x^n$ khi $k > n$. Vậy theo @eq:lgi-powers,
$$ [x^n] \, H(T) = \sum_{k=1}^{n} h_k \frac{k}{n} [w^{n-k}] \, \phi^n = \frac{1}{n} [w^{n-1}] \Bigl( \sum_{k \ge 1} k \, h_k w^{k-1} \Bigr) \phi^n , $$
và tổng trong ngoặc là $H'(w)$.

2. Cho $F(x) = \sum_m f_m x^m$ là vế trái. Mẫu số của nó có hệ số tự do 1, nên $F$ là một chuỗi lũy thừa. Đặt $x = \psi(w)$, trong đó $\psi = w/\phi$ như trong @sec:lgi-formula. Khi đó $T(\psi(w)) = w$, và
$$ F(\psi(w)) = \frac{H(w)}{1 - \psi(w) \, \phi'(w)} . $$
Quy tắc đạo hàm của thương cho $\psi' = (\phi - w\phi')/\phi^2 = (1 - \psi \phi')/\phi$, nên mẫu số là $\phi \, \psi'$. Nhân với $\psi'/\psi^{n+1}$:
$$ \sum_m f_m \, \psi^{m-n-1} \psi' = \frac{H(w)}{\phi(w) \, \psi(w)^{n+1}} = \frac{H(w) \, \phi(w)^n}{w^{n+1}} . $$
Theo @prop:lgi-residue, thặng dư của vế trái là $f_n$, như trong chứng minh bằng thặng dư. Thặng dư của vế phải là $[w^n] \, H(w) \, \phi(w)^n$.
:::

Dạng thứ nhất là **công thức Lagrange-Bürmann**, theo tên H. H. Bürmann, người tìm ra nó trong thập niên 1790. Dạng thứ hai thường trông đơn giản hơn. Lấy đạo hàm $T = x \, \phi(T)$ cho $T'(1 - x \, \phi'(T)) = \phi(T) = T/x$, nên thừa số $1/(1 - x \, \phi'(T))$ bằng $x T'/T$.

::: example ex:lgi-raney-numbers (Dãy các cây m-phân)
Cho $B = 1 + T$ với $T = x \, (1 + T)^m$, chuỗi của các cây $m$-phân theo số nút trong, như trong @sec:lgi-plane-trees. Các dãy gồm $k$ cây như vậy có chuỗi $B^k = H(T)$ với $H(w) = (1 + w)^k$. Theo @eq:lgi-burmann, với $n \ge 1$,
$$ [x^n] \, B^k = \frac{k}{n} [w^{n-1}] \, (1 + w)^{mn + k - 1} = \frac{k}{n} \binom{mn + k - 1}{n - 1} = \frac{k}{mn + k} \binom{mn + k}{n} . $$
Với $m = 3$ và $k = 2$, số cặp cây tam phân có tổng cộng $n = 1, 2, 3$ nút trong là $2, 7, 30$. Với $k = 1$, công thức lại cho $C^{(m)}_n$.
:::

## Ánh xạ và đẳng thức Abel

::: corollary cor:lgi-mappings (Ánh xạ) {lean="none: rests on Lagrange-Bürmann"}
Cho $T = x \, e^T$. Khi đó
$$ \frac{1}{1 - T} = \sum_{n \ge 0} n^n \frac{x^n}{n!} , \qquad e^{bT} = \sum_{n \ge 0} b \, (b + n)^{n-1} \frac{x^n}{n!} , \qquad \frac{e^{bT}}{1 - T} = \sum_{n \ge 0} (b + n)^n \frac{x^n}{n!} $$
với mỗi số $b$, trong đó số hạng $n = 0$ của tổng thứ hai bằng 1.
:::

::: proof
Ở đây $\phi(w) = e^w$ và $x \, \phi'(T) = x \, e^T = T$. Vậy @eq:lgi-burmann-second với $H(w) = e^{bw}$ cho $[x^n] \, e^{bT}/(1 - T) = [w^n] \, e^{(b + n) w} = (b + n)^n/n!$. Trường hợp $b = 0$ là chuỗi thứ nhất. Với chuỗi thứ hai, @eq:lgi-burmann với $H'(w) = b \, e^{bw}$ cho $[x^n] \, e^{bT} = \frac{1}{n} \cdot \frac{b \, (b + n)^{n-1}}{(n - 1)!}$ với $n \ge 1$.
:::

Chuỗi thứ nhất nói rằng có $n^n$ ánh xạ của $[n]$. Điều này không có gì bất ngờ, nhưng nó kiểm chứng phép phân tích của Chương 8 thành các chu trình của các cây có gốc: cấu trúc mà @eq:lbl-mappings mô tả có đúng số đối tượng. Chuỗi thứ hai với $b = 1$ là $e^T = T/x$, và nó cho $(n + 1)^{n-1}$ rừng có gốc của Chương 8. Cùng phương pháp đó đếm các ánh xạ liên thông.

::: example ex:lgi-connected-mappings (Ánh xạ liên thông)
Một ánh xạ liên thông là một chu trình các cây có gốc, nên chuỗi của nó là $C = \log \frac{1}{1 - T}$. Với $H(w) = -\log(1 - w)$ và $H'(w) = 1/(1 - w)$, @eq:lgi-burmann cho
$$ n! \, [x^n] \, C = (n - 1)! \, [w^{n-1}] \, \frac{e^{nw}}{1 - w} = (n - 1)! \sum_{j=0}^{n-1} \frac{n^j}{j!} . $$
Với $n = 1, 2, 3, 4$, giá trị này là $1, 3, 17, 142$.
:::

::: theorem thm:lgi-abel (Đẳng thức Abel) {lean="none: rests on Lagrange-Bürmann"}
Với mọi số $a, b$ và $n \ge 0$,
$$ \sum_{k=0}^{n} \binom{n}{k} \, a \, (a + k)^{k-1} \, (b + n - k)^{n-k} = (a + b + n)^n , $$ {#eq:lgi-abel}
trong đó số hạng $k = 0$ là $(b + n)^n$.
:::

::: proof
Theo @cor:lgi-mappings, $e^{aT}$ và $e^{bT}/(1 - T)$ có các hệ số $a \, (a + k)^{k-1}$ và $(b + m)^m$ nhân với $x^k/k!$ và $x^m/m!$. Tích của chúng là $e^{(a + b) T}/(1 - T)$, với các hệ số $(a + b + n)^n$. Tích của hai chuỗi mũ nhân các hệ số bằng tích chập nhị thức của Chương 8, và đây chính là @eq:lgi-abel.
:::

Với $n = 2$, vế trái là $(b + 2)^2 + 2a \, (b + 1) + a \, (a + 2)$, tức là $(a + b + 2)^2$. Với $a = 1$ và $b = 0$, vế trái đếm các cặp gồm một rừng có gốc trên một tập $K \subseteq [n]$ và một ánh xạ của các nhãn còn lại. Vế phải đếm các ánh xạ từ $[n]$ vào $[n + 1]$: các điểm có đường đi dưới ánh xạ đến được $n + 1$ tạo thành rừng, với các gốc được ánh xạ đến $n + 1$. Thay $a, b$ bằng $a/z, b/z$ và nhân với $z^n$. Điều này cho $\sum_k \binom{n}{k} a \, (a + kz)^{k-1} \bigl(b + (n - k) z\bigr)^{n-k} = (a + b + nz)^n$, và với $z = 0$ nó là định lý nhị thức.

## Hàm W Lambert

Chuỗi $T$ của các cây có gốc được gán nhãn là nghịch đảo hợp của $w \, e^{-w}$. Nghịch đảo của $w \, e^{w}$ là cùng chuỗi đó với hai dấu được đổi.

::: proposition prop:lgi-lambert (Hàm W Lambert) {lean="none: rests on Lagrange inversion"}
Chuỗi
$$ W(x) = -T(-x) = \sum_{n \ge 1} (-n)^{n-1} \frac{x^n}{n!} = x - x^2 + \frac{3}{2} x^3 - \frac{8}{3} x^4 + \dots $$ {#eq:lgi-lambert}
là nghịch đảo hợp của $w \, e^w$: nó thỏa mãn $W(x) \, e^{W(x)} = x$.
:::

::: proof
Từ $T(y) = y \, e^{T(y)}$ với $y = -x$, ta được $-W(x) = -x \, e^{-W(x)}$, tức là $W e^W = x$. Hệ số của $x^n$ trong $-T(-x)$ là $-(-1)^n n^{n-1}/n! = (-n)^{n-1}/n!$.
:::

Hàm $W$ với $W(x) \, e^{W(x)} = x$ là **hàm W Lambert**. Các hệ số của nó có giá trị tuyệt đối $n^{n-1}/n!$, và theo công thức Stirling của Chương 11, chúng xấp xỉ $e^n/(\sqrt{2\pi} \, n^{3/2})$. Vậy chuỗi hội tụ với $\lvert x \rvert \le 1/e$, và $T(1/e) = 1$, vì $T = 1$ là nghiệm của $T = e^{-1} e^{T}$. Thừa số $n^{-3/2}$ là dấu hiệu của một điểm kỳ dị căn bậc hai tại $x = 1/e$, nơi $\psi(w) = w \, e^{-w}$ có đạo hàm bằng 0. Như một hàm thực, $w \mapsto w \, e^w$ giảm trên $(-\infty, -1]$ và tăng trên $[-1, \infty)$, với giá trị nhỏ nhất $-1/e$. Vậy $W$ có hai nhánh thực trên $[-1/e, 0)$, và chuỗi cho nhánh trên, như @fig:lgi-lambert cho thấy.

::: figure fig:lgi-lambert {fig=d2-lgi-lambert width=0.9}
Hai nhánh thực của $W$: đường cong $x = w \, e^w$ với $w \ge -1$ vẽ bằng màu thứ nhất, và với $w \le -1$ vẽ bằng màu thứ hai. Chúng gặp nhau tại $(-1/e, -1)$. Đường nét đứt và đường chấm chấm là tổng của chuỗi @eq:lgi-lambert đến $x^4$ và đến $x^{12}$. Giữa hai đường xám $x = \pm 1/e$, chúng bám theo nhánh trên, và bên ngoài thì chúng rẽ đi.
:::

Hàm $W$ giải được nhiều phương trình dưới dạng đóng. Chẳng hạn, $y \log y = x$ với $y > 1$ có nghiệm $y = e^{W(x)} = x/W(x)$. Phương trình $2^y = 3y$ trở thành $u \, e^u = -(\log 2)/3$ với $u = -y \log 2$, và hai nghiệm thực của nó đến từ hai nhánh của $W$.

::: check chk:lgi-burmann
1. Tìm $[x^3] \, e^{2T}$ cho $T = x \, e^T$ theo hai cách: bằng @cor:lgi-mappings, và từ $T = x + x^2 + \frac{3}{2} x^3 + \dots$.
2. Kiểm tra @eq:lgi-abel với $n = 1$.
3. Tìm ba số hạng đầu của nghịch đảo của $w \, e^{2w}$.
:::
