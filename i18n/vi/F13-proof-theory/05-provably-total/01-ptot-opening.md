---
title: "Một điều chắc chắn có thể tăng nhanh đến đâu?"
source: content/F13-proof-theory/05-provably-total/01-ptot-opening.md
source_hash: "a4312b5d"
translator: agent
reviewed_by: ""
---

Sau đây là bốn hàm từ $\mathbb{N}$ vào $\mathbb{N}$, mỗi hàm có một chương trình.

- Hàm *gấp đôi* $d(x) = 2x$. Chương trình bắt đầu với 0 rồi cộng 2, và nó làm việc này $x$ lần.
- Hàm *lũy thừa* $p(x) = 2^x$. Chương trình bắt đầu với 1 rồi gọi chương trình của $d$, và nó làm việc này $x$ lần.
- Hàm *tháp* $t(x)$, với $t(0) = 1$ và $t(x + 1) = 2^{t(x)}$. Chương trình bắt đầu với 1 rồi gọi chương trình của $p$, và nó làm việc này $x$ lần.
- *Hàm Ackermann* trên đường chéo, $a(x) = A(x, x)$. Chương trình của hàm này làm việc với một ngăn xếp, theo các đẳng thức của @def:prec-ackermann.

Các giá trị chỉ nhỏ ở lúc đầu. Năm giá trị đầu tiên của $t$ là $1, 2, 4, 16, 65\,536$, còn $t(5) = 2^{65\,536}$ có 19 729 chữ số. Bốn giá trị đầu tiên của $a$ là $1, 3, 7, 61$. Giá trị tiếp theo là $a(4) = A(4, 4) = t(7) - 3$, và không ai viết nó ra được (@fig:ptot-opening).

## Bốn lý do để dừng

Vì sao mỗi chương trình dừng với mỗi đầu vào? Với $d$, một phép quy nạp theo $x$ là đủ: nếu vòng lặp đã làm $x$ lượt thì nó làm thêm được một lượt nữa. Với $p$, cùng phép quy nạp ấy dùng được, nhưng bây giờ mỗi lượt gọi một chương trình khác. Vậy ta cần câu “chương trình của $d$ dừng với mỗi đầu vào” trước khi bắt đầu. Với $t$, ta cần câu như thế về $p$, và câu ấy đã được chứng minh nhờ câu về $d$. Chứng minh này đứng trên vai chứng minh kia.

Điều này dẫn tới đâu? Cho $f$ là một hàm có chương trình dừng với mỗi đầu vào. Khi đó “làm $f$ lặp đi lặp lại, $x$ lần” cũng dừng với mỗi đầu vào. Một vòng lặp dẫn từ $f$ tới một hàm mới, và một phép quy nạp dẫn từ câu về $f$ tới câu về hàm mới. Với $k$ vòng lặp lồng vào nhau, ta có $k$ phép quy nạp, phép này sau phép kia.

Với $a$ thì như vậy chưa đủ. Để tính $A(m, m)$, ta cần khoảng $m$ vòng lặp lồng vào nhau, và $m$ là đầu vào. Vậy ta phải chứng minh câu
$$ \text{với mỗi } n \text{, phép tính } A(m, n) \text{ dừng} $$
bằng một phép quy nạp theo $m$. Câu này bắt đầu bằng “với mỗi $n$”, và bước quy nạp dùng nó cho hết giá trị này đến giá trị khác của $n$. Chính công thức quy nạp nói về mọi đầu vào. Đó là một cách dùng quy nạp mạnh hơn trước.

Lý do càng mạnh thì hàm càng tăng nhanh. Đây là chủ đề của chương, và điều này đúng theo cả hai chiều. Với một hàm tăng đủ nhanh, ta cần một nguyên lý mạnh để chứng minh rằng chương trình của nó dừng. Và nếu một lý thuyết chỉ có các nguyên lý yếu thì các hàm mà nó xử lý được tăng chậm.

## Một dãy hàm

Để đo sự tăng trưởng, ta dùng một dãy hàm đơn giản ở chỗ của $d$, $p$ và $t$. Hàm đầu tiên cộng 1. Mỗi hàm lặp lại hàm đứng ngay trước nó, và số lần lặp phụ thuộc vào đầu vào:
$$ F_0(n) = n + 1 , \qquad F_{k + 1}(n) = \underbrace{F_k(F_k( \cdots F_k}_{n + 1 \text{ lần}}(n) \cdots )) . $$
Ta tính $F_1(n)$: bắt đầu với $n$ rồi cộng 1, và làm việc này $n + 1$ lần. Vậy $F_1(n) = 2n + 1$. Với $F_2(1)$, ta áp dụng $F_1$ hai lần, bắt đầu với 1: ta được $3$ rồi được $7$. Với $F_3(1)$, ta áp dụng $F_2$ hai lần, bắt đầu với 1. Ta được $7$ và sau đó
$$ F_3(1) = F_2(7) = 2047 . $$
Bạn sẽ tìm một công thức cho $F_2$ trong @exr:ptot-formulas. Giá trị tiếp theo $F_3(2)$ áp dụng $F_2$ ba lần, vào $2$, vào $23$ và vào $402\,653\,183$. Kết quả có $121\,210\,695$ chữ số. Trong một cuốn sách như cuốn này, nó sẽ chiếm hàng chục nghìn trang.

Dãy này có một hàm cho mỗi số tự nhiên. Không hàm nào trong dãy tăng nhanh bằng $a(x) = A(x, x)$ kể từ một đối số nào đó trở đi, như ta sẽ thấy trong @sec:ptot-fast. Nhưng ta có thể đi tiếp. Hàm
$$ F_\omega(n) = F_{n + 1}(n) $$
chạy dọc theo dãy, và nó tăng nhanh hơn mỗi $F_k$. Ta có thể lặp lại nó để được $F_{\omega + 1}$, rồi lặp lại hàm này. Trong Chương 3, ta đã dựng tên cho mọi số thứ tự dưới $\varepsilon_0$ và cho mỗi số thứ tự giới hạn một dãy cơ bản. Vậy dãy hàm có thể kéo dài đến $\varepsilon_0$, và thậm chí thêm một bước nữa.

Còn lại ba câu hỏi.

- Việc $\mathsf{PA}$ chứng minh rằng một hàm là toàn phần có nghĩa chính xác là gì? Một lý thuyết nói về các chương trình chứ không nói về các hàm. Đây là chủ đề của mục tiếp theo.
- Với những $\alpha$ nào thì $\mathsf{PA}$ chứng minh rằng $F_\alpha$ là toàn phần? Mục 5.5 chỉ ra rằng điều này đúng với mọi $\alpha < \varepsilon_0$.
- Có những hàm khác không, có thể là những hàm chậm hoặc lạ, mà $\mathsf{PA}$ chứng minh là toàn phần bằng một mẹo nào đó? Mục 5.7 nói rằng mỗi hàm như vậy có một chương trình với thời gian chạy ở dưới một $F_\alpha$ nào đó có $\alpha < \varepsilon_0$.

::: check chk:ptot-opening

1. Chứng minh rằng chương trình của hàm tháp $t$ dừng dùng câu nào về $p$?
2. Tính $F_1(3)$ và $F_2(2)$ từ định nghĩa, viết đủ mọi bước.
3. Vì sao không thể viết cho $a(x) = A(x, x)$ một chương trình có một số cố định các vòng lặp mà số lượt của mỗi vòng lặp được cố định trước khi vòng lặp ấy bắt đầu?
:::
