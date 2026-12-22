---
title: "Căn bậc hai của $-1$ modulo $5^n$"
source: content/A7-commutative-algebra/08-completion-artin-rees/01-acmp-opening.md
source_hash: "f6d13357"
translator: agent
reviewed_by: ""
---

Không số nguyên nào có bình phương bằng $-1$, nhưng modulo $5$ thì có hai số như vậy: $2^2 = 4 \equiv -1$ và $3^2 = 9 \equiv -1$. Còn modulo $25$ thì sao? Một nghiệm $x$ phải bằng $2$ hoặc $3$ modulo $5$. Đặt $x = 2 + 5s$. Khi đó
$$ x^2 + 1 = 5 + 20s + 25s^2 \equiv 5(1 + 4s) \pmod{25} , $$
nên $1 + 4s \equiv 0 \pmod 5$, và $s = 1$ cho $x = 7$. Theo cùng cách đó, $7 + 25s$ là nghiệm modulo $125$ với $s = 2$, và $57 + 125s$ là nghiệm modulo $625$ với $s = 1$. Ta được
$$ 2^2 + 1 = 5 , \qquad 7^2 + 1 = 2 \cdot 5^2 , \qquad 57^2 + 1 = 26 \cdot 5^3 , \qquad 182^2 + 1 = 53 \cdot 5^4 . $$ {#eq:acmp-four-squares}

Ở mỗi bước có đúng một cách chọn $s$ modulo $5$, vì phương trình theo $s$ là tuyến tính với hệ số $2x \not\equiv 0 \pmod 5$. Vậy lớp $2$ modulo $5$ mở đầu một đường đi qua cây các lớp thặng dư trong @fig:acmp-opening. Lớp $3$ mở đầu đường còn lại $3, 18, 68, 443, \dots$, gồm các số đối của đường thứ nhất.

## Một đối tượng thay cho một dãy

Các số nguyên $2, 7, 57, 182$ là các xấp xỉ của một nghiệm. Không số nguyên nào là nghiệm đúng, nhưng cả dãy các lớp thặng dư có thể đóng vai một nghiệm. Lấy mọi dãy
$$ (x_1, x_2, x_3, \dots) , \qquad x_n \in \mathbb{Z}/5^n , \qquad x_{n+1} \equiv x_n \pmod{5^n} , $$ {#eq:acmp-compatible}
rồi cộng và nhân chúng theo từng thành phần. Ta được vành $\mathbb{Z}_5$ các số nguyên 5-adic, tức giới hạn ngược của các vành $\mathbb{Z}/5^n$ mà A5 đã dùng cho các nhóm Galois (@def:igal-inverse-limit). Một số nguyên $a$ là dãy hằng gồm các lớp của nó. Dãy $i = (2, 7, 57, 182, \dots)$ thỏa mãn $i^2 = -1$ trong $\mathbb{Z}_5$.

Cách dựng này cũng dùng được cho đa thức. Trong $k[x]$ phần tử $1 - x$ không có nghịch đảo, nhưng
$$ (1 - x)(1 + x + x^2 + \dots + x^{n-1}) = 1 - x^n $$
bằng $1$ modulo $x^n$. Dãy tương thích của các tổng này là chuỗi lũy thừa $1 + x + x^2 + \cdots$ trong $k[[x]]$. Iđêan $(x)$ đóng vai trò của $(5)$.

Chương này làm điều đó cho một vành $A$ bất kỳ, một iđêan $I$ bất kỳ và một môđun $M$ bất kỳ. @sec:acmp-topology biến ý “gần nhau theo modulo một lũy thừa cao của $I$” thành một tôpô, và @sec:acmp-completion thêm vào các giới hạn còn thiếu. Với các vành Noether, cách dựng này có tính chất tốt. Bổ đề Artin-Rees của @sec:acmp-artin-rees cho thấy phép đầy đủ hóa bảo toàn các dãy khớp (@sec:acmp-exact), và cho biết những phần tử nào bị mất trên đường đi (@sec:acmp-krull-intersection). Đầy đủ hóa lại là một vành Noether (@sec:acmp-noetherian). @sec:acmp-hensel nâng nghiệm bằng phương pháp Newton, như ta vừa làm bằng tay ở đây. @fig:acmp-map cho thấy các kết quả phụ thuộc lẫn nhau ra sao.

::: figure fig:acmp-map {fig=a7-acmp-map width=0.85}
Các bước của chương. Bổ đề Artin-Rees, cho các môđun hữu hạn sinh trên một vành Noether, cho tính khớp và định lý giao Krull.
:::

::: check chk:acmp-opening
1. Tiếp tục đường đi: tìm $s$ sao cho $(182 + 625s)^2 + 1 \equiv 0 \pmod{5^5}$.
2. Chứng tỏ rằng $x^2 \equiv -1 \pmod 4$ vô nghiệm. Bước nâng nào hỏng khi $p = 2$?
3. Có phần tử nào của $\mathbb{Z}_5$ có bình phương bằng $5$ không? Hãy xét modulo $25$.
:::
