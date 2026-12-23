---
title: "Tính bất biến đa thức"
source: content/F5-computability/14-time/02-pnp-invariance.md
source_hash: "6ca24abc"
translator: agent
reviewed_by: ""
---

Thời gian đa thức là như nhau trên nhiều băng và trên các chương trình thanh ghi, nhưng không còn như vậy khi phép nhân chỉ tốn một bước.

::: definition def:pnp-time-class (Các lớp thời gian)
Một máy Turing *quyết định* $A \subseteq \{ 0, 1 \}^*$ nếu nó dừng trên mọi từ $w$, với $1$ dưới đầu đọc khi $w \in A$ và $0$ khi $w \notin A$. $\mathrm{TIME}(t)$ là lớp các tập được quyết định bởi một máy một băng $M$ với $t_M(n) = O(t(n))$, và
$$ \mathrm{P} = \bigcup_{k \ge 1} \mathrm{TIME}(n^k) . $$
:::

::: lean def:pnp-time-class
:::

## Nhiều băng

::: theorem thm:pnp-multitape (Nhiều băng tốn một bình phương) {lean="none: chứng minh dựng một phép mô phỏng nhiều băng trên một băng và đếm số bước của nó, và chứng minh này dài"}
Cho $M$ có $k$ băng và quyết định $A$, với $t = t_M(n) \ge n \ge 1$. Khi đó một máy một băng quyết định $A$ trong nhiều nhất $(t + 1)(4t + 2k + 5) + 2t + 3 + c\,t$ bước trên các từ độ dài $n$, với một hằng số $c$. Vậy $A \in \mathrm{TIME}(t^2)$, và P không thay đổi nếu các máy được phép có nhiều băng.
:::

::: proof
Lấy $M'$ của @thm:turm-multitape và thay $n \le t$ vào @eq:turm-square-bound. Bước dọn dẹp tốn nhiều nhất $c_0(n + t) \le 2c_0 t$ bước, nên $c = 2c_0$ là được. Vì $t \ge 1$, cận này nhiều nhất là $(4k + 23 + c) t^2$.
:::

Nói chung không thể bỏ bình phương đi: Pal2 tốn $3n + 4$ bước, và theo @thm:kolm-palindromes mọi máy một băng cho các xâu đối xứng đều cần thời gian cỡ $n^2$.

## Chương trình thanh ghi

::: theorem thm:pnp-register-cost (Chương trình thanh ghi và máy) {lean="none: thư viện này chưa có mô hình chi phí cho chương trình thanh ghi có phép tính số học"}
Đầu vào và đầu ra là các số trong hệ nhị phân, không có chữ số không ở đầu và với $0$ là từ rỗng, và $n$ là độ dài của đầu vào.

1. Với mọi chương trình thanh ghi $P$ có số học, tồn tại một máy $M$ có nhiều băng và một hằng số $c$ sao cho $M$ dừng đúng khi $P$ dừng, với cùng đầu ra. Nếu lần chạy của $P$ có chi phí lôgarit $C$, thì $M$ tốn nhiều nhất $c(n + C)^2$ bước.
2. Với mọi máy một băng $M$, tồn tại một chương trình thanh ghi $P$ không có $\mathrm{mul}$ và một hằng số $c$ sao cho $P$ dừng đúng khi $M$ dừng, với băng của $M$ được mã hóa trong các thanh ghi của nó. Nếu $M$ tốn $t$ bước, thì $P$ có chi phí đơn vị nhiều nhất $c(n + t + 1)$ và chi phí lôgarit nhiều nhất $c(n + t + 1)^2$.
:::

::: proof
1. $M$ giữ mỗi thanh ghi trên một băng riêng trong hệ nhị phân, chữ số thấp nhất trước, cùng với ba băng làm việc. Một lệnh bị tính chi phí $\lambda$ trước hết chép các toán hạng của nó sang các băng làm việc, để trường hợp $i = j$ không gây hại. Một lượt quét với một phép nhớ hoặc một phép mượn thực hiện $\mathrm{inc}$, $\mathrm{dec}$, $\mathrm{add}$, $\mathrm{sub}$ hoặc $\mathrm{half}$ trong nhiều nhất $c_0 \lambda$ bước. $\mathrm{mul}$ cộng một bản sao được dịch của $R_j$ cho mỗi chữ số của $R_k$, nhiều nhất $\lambda$ lượt quét. Đầu vào và đầu ra tốn $O(n + C + 1)$ bước, và $\sum \lambda^2 \le (\sum \lambda)^2 = C^2$.
2. Ta theo @thm:turm-regm-simulates với cơ số $d = 2^b \ge |\Gamma|$ và băng nằm trong các số $L$ và $R$ của @eq:turm-move-numbers. Nhân với $d$ là $b$ lệnh $\mathrm{add}(i, i, i)$, $\lfloor R / d \rfloor$ là $b$ lệnh $\mathrm{half}$, và $R \bmod d = R \mathbin{\dot -} d \lfloor R / d \rfloor$. Trước hết $P$ chuyển các chữ số của đầu vào vào $R$, bắt đầu từ chữ số thấp nhất, bằng $R := d R + i$ với chỉ số $i$ của mỗi chữ số, trong $O(n)$ lệnh. Sau đó mỗi bước của $M$ tốn nhiều nhất $c$ lệnh. Các ô không trống nằm trong nhiều nhất $n + t$ ô, nên mỗi lệnh bị tính chi phí nhiều nhất $1 + 3b(n + t + 2)$.
:::

Vậy theo cả hai phần và @thm:pnp-multitape, một tập thuộc P đúng khi có một chương trình thanh ghi quyết định nó với chi phí lôgarit bị chặn bởi một đa thức theo $n$.

## Chi phí đơn vị

Với chi phí đơn vị, $\mathrm{mul}$ phá vỡ điều này, vì phép bình phương nhân đôi độ dài của một số chỉ trong một bước. Chương trình Square là
$$ \mathrm{inc}(2), \ \mathrm{inc}(2), \ \mathrm{dec}(1, 6), \ \mathrm{mul}(2, 2, 2), \ \mathrm{dec}(3, 3), \ \mathrm{add}(0, 2, 3), \ \mathrm{halt} , $$
trong đó $R_3 = 0$ biến $\mathrm{dec}(3, 3)$ thành một phép nhảy tới dòng $3$.

::: proposition prop:pnp-unit-cost (Chi phí đơn vị không phải là đa thức) {lean="none: thư viện này chưa có mô hình chi phí cho chương trình thanh ghi có phép tính số học"}
Trên đầu vào $n$, Square có chi phí đơn vị $3n + 4$ và cho đầu ra $2^{2^n}$, với $2^n + 1$ chữ số nhị phân. Mọi máy Turing tính $n \mapsto 2^{2^n}$ trong hệ nhị phân đều tốn ít nhất $2^n + 1 - \ell(n)$ bước trên $n$.
:::

::: proof
Sau $r$ lượt qua các dòng $3$ tới $5$, mỗi lượt ba lệnh, ta có $R_1 = n - r$ và $R_2 = 2^{2^r}$. Sau đó $\mathrm{dec}(1, 6)$ nhảy và $\mathrm{add}$ chép $R_2$ sang $R_0$, nên chi phí đơn vị là $2 + 3n + 2$. Đầu ra có $2^n + 1$ ô không trống, và nhiều nhất $\ell(n)$ ô trong số đó đã chứa đầu vào. Mỗi bước viết một ô.
:::

Vì $\ell(n) \le 3n + 4$, không có đa thức nào theo chi phí đơn vị chặn được thời gian của một máy Turing, khác với chi phí lôgarit của @thm:pnp-register-cost.

Trên đầu vào $10$, `Run` cho Square chi phí đơn vị $34$ và chi phí lôgarit $4188$, với $1025$ chữ số đầu ra (@fig:pnp-unit-cost).

::: figure fig:pnp-unit-cost {fig=f5-pnp-unit-cost width=1.0}
Square trên các đầu vào $n = 0, \dots, 10$, trên thang lôgarit. Chi phí đơn vị $3n + 4$ tăng chậm, trong khi độ dài $2^n + 1$ của đầu ra và chi phí lôgarit tăng gấp đôi theo mỗi $n$.
:::

Theo **luận đề Cobham-Edmonds**, các bài toán giải được trong thực tế là các bài toán thuộc P [@cobham1965; @edmonds1965]. Giống như luận đề Church-Turing (@def:murec-church-turing), nó không thể được chứng minh.

::: check chk:pnp-invariance
1. Một máy có ba băng chạy trong thời gian $5n^2 + n$. @thm:pnp-multitape cho số mũ nào với một băng?
2. Vì sao chứng minh của @thm:pnp-register-cost chép các toán hạng trước?
3. Square cho đầu ra gì trên đầu vào $3$, và với chi phí đơn vị bao nhiêu?
:::
