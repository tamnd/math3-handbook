---
title: "Ứng dụng"
source: content/F5-computability/12-kolmogorov-complexity/06-kolm-uses.md
source_hash: "49fcee69"
translator: agent
reviewed_by: ""
---

Một chứng minh có thể chọn một xâu không nén được và chỉ ra rằng một đối tượng dựng từ xâu đó sẽ cho một mô tả ngắn của nó. Đây là *phương pháp không nén được* [@li2019].

## Vô hạn số nguyên tố

::: proposition prop:kolm-primes (Có vô hạn số nguyên tố)
Có vô hạn số nguyên tố.
:::

::: proof
Giả sử $p_1, \dots, p_k$ là tất cả các số nguyên tố. Mỗi $n \ge 1$ có dạng $p_1^{e_1} \cdots p_k^{e_k}$ với $e_i \le \log_2 n$, vì $p_i \ge 2$. Gọi $M$ là máy biết $k$ và các $p_i$, đọc $\hat{e}_1 \cdots \hat{e}_k$ và in ra $\mathrm{str}(p_1^{e_1} \cdots p_k^{e_k})$. Mỗi $\hat{e}_i$ có độ dài nhiều nhất là $2 \log_2(\log_2 n + 1) + 1$. Giờ cho $x$ là một xâu không nén được độ dài $m \ge 1$ và $n = \mathrm{num}(x)$, nên $1 \le n < 2^{m + 1}$. Theo @thm:kolm-invariance, $m \le C(x) \le k(2 \log_2(m + 2) + 1) + c_M$, và điều này sai với $m$ lớn.
:::

::: lean prop:kolm-primes
:::

## Xâu đối xứng trên một băng

Máy Pal của Chương 2 tốn $\frac{(n + 1)(n + 2)}{2} + 1$ bước trên một xâu đối xứng độ dài $n$ (@prop:turm-palindromes). Một máy có hai băng chỉ cần $O(n)$ bước. Hennie chứng minh rằng một băng tốn cỡ $n^2$ bước [@hennie1965], và ta theo chứng minh bằng một xâu không nén được trong [@li2019].

Đánh số các ô bằng các số nguyên, với đầu vào nằm ở các ô $0, \dots, m - 1$. Biên $b$ nằm giữa ô $b - 1$ và ô $b$. *Dãy lần qua* của một lần chạy tại biên $b$ là danh sách các trạng thái mà máy đi vào khi đầu đọc của nó đi qua $b$, theo thứ tự. Mỗi bước đều di chuyển đầu đọc, nên mỗi bước đi qua đúng một biên, và số bước bằng tổng độ dài của mọi dãy lần qua. `Crossings` tính các dãy này.

Giả sử hai lần chạy có cùng dãy lần qua tại $b$. Trên đầu vào gồm phần bên trái của đầu vào thứ nhất ghép với phần bên phải của đầu vào thứ hai, máy chạy giống lần chạy thứ nhất ở bên trái $b$ và giống lần chạy thứ hai ở bên phải $b$. Đây là bước *cắt và dán*.

::: theorem thm:kolm-palindromes (Xâu đối xứng cần thời gian bậc hai trên một băng) {lean="none: chứng minh dùng các dãy lần qua của máy một băng, và chứng minh này dài"}
Cho $M$ là một máy Turing một băng (@def:turm-machine) với tập trạng thái $Q$, giống như Pal, dừng trên mọi từ trên $\{ 0, 1 \}$ với $1$ dưới đầu đọc nếu từ đó là xâu đối xứng và $0$ nếu không. Cho $k \ge 1$ với $2^k \ge |Q|$. Có một hằng số $c$ sao cho với mọi $n \ge 1$, một xâu đối xứng nào đó độ dài $4n$ khiến $M$ tốn ít nhất
$$ \frac{(2n + 1) \bigl( n - 2 \log_2(n + 1) - 2 \log_2(3n + 1) - c \bigr)}{k} $$
bước.
:::

::: proof
Với một xâu $x$ độ dài $n$, đặt $w_x = x \, 0^{2n} \, x^R$, trong đó $x^R$ là $x$ viết ngược, và gọi $S_b(x)$ là dãy lần qua của $M$ trên $w_x$ tại $b$. Nếu $n \le b \le 3n$ và $y \ne x$ thì $S_b(y) \ne S_b(x)$. Nếu không, cắt và dán tại $b$ cho một lần chạy trên $x \, 0^{2n} \, y^R$ kết thúc như một trong hai lần chạy kia kết thúc, với $1$ dưới đầu đọc. Nhưng từ này không phải là xâu đối xứng.

Vậy $x$ là xâu duy nhất độ dài $n$ có $S_b(x) = S$, với $S = S_b(x)$. Một máy $M_1$ biết $M$ có thể đọc $\hat{n}$, $\hat{b}$ và các mã $k$ bit của các trạng thái của $S$. Nó chạy $M$ trên $w_y$ với mọi $y$ độ dài $n$ và in ra $y$ có $S_b(y) = S$. Với $c_1$ là hằng số của @thm:kolm-invariance cho $M_1$,
$$ C(x) \le 2 \log_2(n + 1) + 2 \log_2(3n + 1) + 2 + k |S_b(x)| + c_1 . $$
Giờ lấy $x$ không nén được, và $b$ trong $n, \dots, 3n$ với $S_b(x)$ ngắn nhất. Lần chạy trên $w_x$ đi qua mỗi biên trong $2n + 1$ biên này ít nhất $|S_b(x)|$ lần. Với $C(x) \ge n$ và $c = c_1 + 2$, ta được cận cần tìm.
:::

Cận này có cỡ $n^2$, giống thời gian chạy của Pal, nên Pal là tối ưu trên một băng, sai khác một hằng số nhân. @fig:kolm-crossing cho thấy các dãy lần qua của Pal trên $w_{011}$.

::: figure fig:kolm-crossing {fig=f5-kolm-crossing width=1.0}
Bên trái: lần chạy của Pal trên $w_{011} = 011000000110$, mỗi hàng ứng với một trong $92$ bước của nó, cùng đường đi của đầu đọc. Bên phải: độ dài của dãy lần qua tại mỗi biên $0, \dots, 12$, lấy từ `Crossings`. Biên giữa $6$ bị đi qua $15$ lần, và dãy ngắn nhất trong vùng từ $3$ tới $9$ có $7$ trạng thái.
:::

## Nén trong thực tế

Nếu một bộ giải nén biến các byte $z$ thành $x$ thì $C(x) \le 8 |z| + c$, trong đó $c$ phụ thuộc vào bộ giải nén và vào $U$. Với các xâu độ dài $8192$, `compress/flate` cho $14$ byte với mẫu lặp, và $1034$ byte với mỗi loại còn lại, các chữ số của $\pi$ và các lần tung đồng xu. Với hầu hết các xâu, con số này gần với $C$, theo @thm:kolm-incompressible. Với $\pi$ thì nó còn rất xa: máy $p \mapsto \mathrm{PiBits}(\mathrm{num}(p))$ cho $C \le \log_2(n + 1) + c$ với $n$ bit đầu tiên. Một bộ nén chỉ tìm được những mẫu đã được cài sẵn vào nó.

Chương 13 biến bài toán dừng thành một câu hỏi về các phương trình đa thức. Chương 14 đo các phép tính bằng thời gian của chúng, và cận cho các xâu đối xứng chỉ ra ở đó rằng một băng có thể làm chi phí tăng lên bình phương. Lý thuyết về các dãy ngẫu nhiên bắt đầu từ $K$ và $\Omega$ là chủ đề của F21.

::: check chk:kolm-uses
1. Trong chứng minh của @prop:kolm-primes, vì sao chỉ cần các số mũ $e_i$ ngắn là đủ?
2. Trong chứng minh của @thm:kolm-palindromes, vì sao $b$ phải nằm giữa $n$ và $3n$?
3. Một bộ nén có bao giờ chứng minh được một cận dưới cho $C(x)$ không?
:::
