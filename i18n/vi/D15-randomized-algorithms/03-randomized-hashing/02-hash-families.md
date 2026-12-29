---
title: "Các họ phổ quát và phổ quát mạnh"
source: content/D15-randomized-algorithms/03-randomized-hashing/02-hash-families.md
source_hash: "d15222e8"
translator: agent
reviewed_by: ""
---

D12, Chương 4, đã cho câu trả lời đầu tiên cho câu hỏi của @sec:hash-opening. Một họ $\mathcal{H}$ các hàm $U \to \{0, \dots, m - 1\}$ là phổ quát nếu hai khóa khác nhau cố định xung đột với xác suất nhiều nhất $\frac{1}{m}$, với $h$ được rút đều từ $\mathcal{H}$ (@def:dst-universal-family). Với một số nguyên tố $p$, $U = \{0, \dots, p - 1\}$ và $2 \le m < p$, các hàm
$$ h_{a,b}(x) = ((ax + b) \bmod p) \bmod m , \qquad 1 \le a \le p - 1,\ 0 \le b \le p - 1 , $$
tạo thành một họ phổ quát (@thm:dst-universal). Với nối chuỗi và một họ như vậy, mỗi thao tác tốn $O(1 + \alpha)$ bước theo kỳ vọng, với mọi tập khóa (@thm:dst-chaining).

Ô $h(x)$ chứa một danh sách các cặp (khóa, giá trị). Bảng phải lưu từng khóa, vì nhiều khóa có thể ở chung một ô và một phép tra cứu $x$ so sánh $x$ với các khóa trong danh sách của nó. Trước hết, các khóa phải được ánh xạ vào $\{0, \dots, p - 1\}$ bằng một đơn ánh. Chẳng hạn, một từ có nhiều nhất $6$ chữ cái là một số trong hệ cơ số $27$, nhỏ hơn $27^6 < 2^{31} - 1$, và $2^{31} - 1$ là số nguyên tố.

Có những ứng dụng cần nhiều hơn là ít xung đột: mỗi giá trị $h(x)$ phân phối đều trên các ô, và các giá trị của hai khóa độc lập. Mục này nghiên cứu các họ như vậy, và các đa thức mở rộng tính chất này cho $k$ khóa.

::: definition def:hash-strongly-universal (Họ phổ quát mạnh) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Cho $U$ và $R$ là các tập hữu hạn với $|U| \ge 2$ và $|R| = m$. Một họ hữu hạn $\mathcal{H}$ các hàm $U \to R$ là **phổ quát mạnh** nếu với $h$ được rút đều từ $\mathcal{H}$,
$$ \mathbb{P}\bigl(h(x) = c \text{ và } h(y) = d\bigr) = \frac{1}{m^2} \quad \text{với mọi } x \ne y \text{ trong } U \text{ và mọi } c, d \in R . $$
Tổng quát hơn, với $k \ge 1$, họ này là độc lập $k$-bộ nếu $\mathbb{P}(h(x_1) = c_1, \dots, h(x_k) = c_k) = m^{-k}$ với mọi $x_1, \dots, x_k$ đôi một khác nhau trong $U$ và mọi $c_1, \dots, c_k$ trong $R$.
:::

Lấy tổng theo $d$, ta thấy mỗi $h(x)$ phân phối đều trên $R$. Vậy họ là phổ quát mạnh đúng khi các giá trị $h(x)$, với $x \in U$, phân phối đều trên $R$ và độc lập từng đôi theo nghĩa của @def:drnd-k-wise. Lấy tổng theo $c = d$ cho $\mathbb{P}(h(x) = h(y)) = m \cdot \frac{1}{m^2} = \frac{1}{m}$, nên một họ phổ quát mạnh là phổ quát (@exr:hash-strong-weak). Wegman và Carter đưa ra khái niệm này [@wegman1981]. Họ tất cả các hàm $U \to R$ là phổ quát mạnh, và mệnh đề sau cho một họ nhỏ hơn nhiều.

::: proposition prop:hash-affine (Họ afin) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Cho $p$ là một số nguyên tố, và cho $\mathbb{F}_p = \{0, \dots, p - 1\}$ với phép cộng và phép nhân theo môđun $p$. Với $a, b \in \mathbb{F}_p$, đặt $g_{a,b}(x) = ax + b$ trong $\mathbb{F}_p$. Khi đó họ $\{g_{a,b} : a, b \in \mathbb{F}_p\}$ gồm $p^2$ hàm $\mathbb{F}_p \to \mathbb{F}_p$ là phổ quát mạnh.
:::

::: proof
Cố định $x \ne y$ trong $\mathbb{F}_p$, và xét ánh xạ $\Phi(a, b) = (ax + b, ay + b)$ từ $\mathbb{F}_p^2$ tới $\mathbb{F}_p^2$. Ta chứng minh rằng $\Phi$ là đơn ánh. Giả sử $\Phi(a, b) = \Phi(a', b')$. Lấy tọa độ thứ nhất trừ tọa độ thứ hai cho $ax - ay = a'x - a'y$, nên $(a - a')(x - y) = 0$. Vì $\mathbb{F}_p$ là một trường (@def:field) và $x - y \ne 0$, ta được $a = a'$, rồi $b = b'$ từ $ax + b = a'x + b'$.

Một đơn ánh từ một tập hữu hạn vào chính nó là một song ánh, nên $\Phi$ là một song ánh của $\mathbb{F}_p^2$. Vậy với mọi $c, d \in \mathbb{F}_p$, có đúng một cặp $(a, b)$ thỏa $g_{a,b}(x) = c$ và $g_{a,b}(y) = d$. Đó là $a = (c - d)(x - y)^{-1}$ và $b = c - ax$. Với $(a, b)$ phân phối đều trên $p^2$ cặp, biến cố này có xác suất $1/p^2$.
:::

Ở đây hệ số góc $a = 0$ được phép. Nếu không có nó thì $g(x) \ne g(y)$ với mọi $x \ne y$, và các giá trị của hai khóa không độc lập.

Điều gì bị mất khi ta lấy số dư theo môđun $m < p$, như trong $h_{a,b}$? Trong $p$ số $0, \dots, p - 1$, số dư $c$ theo môđun $m$ xuất hiện $n_c$ lần, trong đó $n_c$ là $\lfloor p/m \rfloor$ hoặc $\lceil p/m \rceil$. Cho $(a, b)$ phân phối đều trên $\mathbb{F}_p^2$. Theo chứng minh ở trên, $(g_{a,b}(x), g_{a,b}(y))$ phân phối đều trên $\mathbb{F}_p^2$, nên
$$ \mathbb{P}\bigl(h(x) = c \text{ và } h(y) = d\bigr) = \frac{n_c n_d}{p^2} , \qquad \mathbb{P}\bigl(h(x) = c\bigr) = \frac{n_c}{p} . $$
Với $2 \le m < p$, số nguyên tố $p$ không phải là bội của $m$, nên các số $n_c$ không bằng nhau hết. Vậy các giá trị sau khi lấy số dư thậm chí không phân phối đều, tuy mỗi $n_c/p$ cách $\frac{1}{m}$ không quá $\frac{1}{p}$. Xung đột cũng có thể xảy ra với xác suất lớn hơn $\frac{1}{m}$. Khi cho phép $a = 0$, ta có $\mathbb{P}(h(x) = h(y)) = \sum_c n_c^2/p^2$, và với $p = 5$ và $m = 2$ số này là $\frac{13}{25} > \frac{1}{2}$ (@exr:hash-zero-slope). Với $1 \le a \le p - 1$, xác suất xung đột lại nhiều nhất là $\frac{1}{m}$, theo @thm:dst-universal. Vậy phép lấy số dư giữ tính phổ quát, và đó là tất cả những gì phép nối chuỗi và @sec:hash-fks cần, nhưng làm mất tính đều chính xác và tính độc lập.

Hai khóa không phải lúc nào cũng đủ: @sec:hash-known nêu một phép phân tích dò tuyến tính cần năm khóa cùng một lúc. Với trường $\mathbb{F}_p$, mệnh đề sau là @thm:drnd-polynomial-space của D4, với cùng chứng minh. Các trường hữu hạn khác quan trọng trong thực tế: trường có $2^w$ phần tử làm việc trên các xâu $w$ bit.

::: proposition prop:hash-polynomial (Các đa thức cho tính độc lập k-bộ) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Cho $F$ là một trường hữu hạn có $q$ phần tử, và cho $1 \le k \le q$. Với $c = (c_0, \dots, c_{k-1}) \in F^k$, đặt
$$ h_c(x) = c_0 + c_1 x + \dots + c_{k-1} x^{k-1} . $$
Khi đó họ $\{h_c : c \in F^k\}$ gồm $q^k$ hàm $F \to F$ là độc lập $k$-bộ. Nói cách khác, với mọi $x_1, \dots, x_k \in F$ đôi một khác nhau và mọi $y_1, \dots, y_k \in F$, có đúng một $c \in F^k$ thỏa $h_c(x_i) = y_i$ với $i = 1, \dots, k$.
:::

::: proof
Cố định $x_1, \dots, x_k$ đôi một khác nhau; chúng tồn tại vì $k \le q$. Đặt $\Psi(c) = (h_c(x_1), \dots, h_c(x_k))$, một ánh xạ từ $F^k$ tới $F^k$. Giả sử $\Psi(c) = \Psi(c')$ với $c \ne c'$. Khi đó $h_c - h_{c'}$ là một đa thức khác không, bậc nhiều nhất $k - 1$, có $k$ nghiệm $x_1, \dots, x_k$. Một đa thức khác không bậc $d$ trên một trường có nhiều nhất $d$ nghiệm, bằng cách chia cho $x - r$ với mỗi nghiệm $r$, như trong chứng minh của @thm:drnd-polynomial-space. Đây là một mâu thuẫn, nên $\Psi$ là đơn ánh.

Tập $F^k$ hữu hạn, nên $\Psi$ là một song ánh. Vậy mỗi vectơ $(y_1, \dots, y_k)$ có đúng một nghịch ảnh $c$, và với $c$ phân phối đều trên $F^k$,
$$ \mathbb{P}\bigl(h_c(x_1) = y_1, \dots, h_c(x_k) = y_k\bigr) = q^{-k} . $$
Đây là tính độc lập $k$-bộ.
:::

Với $k = 2$, họ này là $\{c_0 + c_1 x\}$, tức là họ của @prop:hash-affine. Họ này không độc lập $(k + 1)$-bộ khi $k < q$: các giá trị tại $k$ điểm xác định đa thức, nên chúng xác định giá trị tại mọi điểm khác (@exr:hash-not-three).

Một hàm $U \to \{0, \dots, m - 1\}$ ngẫu nhiên đều tốn $u\log_2 m$ bit ngẫu nhiên, còn một đa thức bậc nhỏ hơn $k$ tốn $k\lceil \log_2 p \rceil$ bit. Với $u = p = 2^{31} - 1$, $m = 2^{20}$ và $k = 2$, hai số này là khoảng $4.3 \cdot 10^{10}$ và $62$. Các họ nhỏ chỉ cho tính độc lập của một số ít khóa cùng một lúc, nên mỗi phép phân tích phải nói nó xét bao nhiêu khóa cùng nhau.

::: pitfall pit:hash-key-map (Các khóa phải được ánh xạ bằng một đơn ánh)
Các bảo đảm đúng cho hai số khác nhau $x \ne y$ trong $\mathbb{F}_p$. Hai khóa được ánh xạ tới cùng một số, chẳng hạn các khóa $64$ bit lấy theo môđun $p = 2^{31} - 1$, xung đột dưới mọi hàm của họ. Hãy chọn $p$ lớn hơn số khóa có thể có.
:::

::: check chk:hash-families

1. Với $p = 7$, cặp $(a, b)$ nào cho $g_{a,b}(1) = 2$ và $g_{a,b}(3) = 6$?
2. Họ của @prop:hash-polynomial có bao nhiêu hàm với $q = 11$ và $k = 4$?
3. Vì sao họ $((ax + b) \bmod p) \bmod m$, với $a, b \in \mathbb{F}_p$, không phổ quát mạnh với $2 \le m < p$?
:::
