---
title: "Các ước như những cầu thang"
source: content/D13-posets-lattices-matroids/05-birkhoff-representation/01-brk-opening.md
source_hash: "fe2bea14"
translator: agent
reviewed_by: ""
---

Viết $360 = 2^3 \cdot 3^2 \cdot 5$. Một ước của $360$ là một số $2^a 3^b 5^c$ với $0 \le a \le 3$, $0 \le b \le 2$ và $0 \le c \le 1$. Vậy $360$ có $4 \cdot 3 \cdot 2 = 24$ ước. Một ước chia hết một ước khác khi và chỉ khi mỗi số mũ trong ba số mũ của nó nhỏ hơn hoặc bằng số mũ tương ứng của ước kia. Vậy [[divisor-lattice|dàn ước]] $D_{360}$ là một hộp gồm $4 \times 3 \times 2$ điểm, như ở bên trái của @fig:brk-divisors.

Bây giờ hãy nhìn sáu lũy thừa nguyên tố $p^k$ với $k \ge 1$ chia hết $360$. Chúng lập thành ba chiếc thang:
$$ 2 < 4 < 8 , \qquad 3 < 9 , \qquad 5 . $$
Một ước $d$ được xác định bởi các lũy thừa nguyên tố chia hết nó. Với $d = 60 = 2^2 \cdot 3 \cdot 5$, đó là $2$, $4$, $3$ và $5$: hai bậc trên thang thứ nhất, một bậc trên thang thứ hai và một bậc trên thang thứ ba. Một tập $S$ gồm các lũy thừa nguyên tố đến từ một ước khi và chỉ khi nó đóng theo chiều đi xuống trên mỗi thang: nếu $4 \in S$, thì $2 \in S$. Khi đó $S$ đến từ bội chung nhỏ nhất của các phần tử của nó. Quan hệ chia hết trở thành quan hệ bao hàm, bội chung nhỏ nhất trở thành hợp, và ước chung lớn nhất trở thành giao. Chẳng hạn, $\operatorname{lcm}(60, 72) = 360$, và hợp của $\{2, 4, 3, 5\}$ và $\{2, 4, 8, 3, 9\}$ là tập gồm cả sáu lũy thừa nguyên tố.

::: figure fig:brk-divisors {fig=d13-brk-divisors width=0.95}
Bên trái: 24 ước của $360$, sắp theo quan hệ chia hết. Một đoạn thẳng đi lên từ $d$ tới $d'$ khi $d'/d$ là một số nguyên tố. Bên phải: sáu lũy thừa nguyên tố chia hết $360$, trên ba chiếc thang. Ước $60$ được đánh dấu ở bên trái. Các lũy thừa nguyên tố $2$, $4$, $3$, $5$ của nó được đánh dấu trong cả hai hình.
:::

Theo @sec:dml-decompositions, các lũy thừa nguyên tố $p^k$ với $k \ge 1$ chính là các phần tử bất khả quy đối với hội của một dàn ước. Vậy hình bên phải của @fig:brk-divisors là tập các phần tử bất khả quy đối với hội của $D_{360}$, với thứ tự chia hết. Trong hình đó không có quan hệ nào giữa hai thang khác nhau.

Trong các dàn phân phối khác, có những quy tắc ràng buộc các thang với nhau. Lấy hình vuông có thêm một phần tử mới ở trên cùng từ @fig:dml-five: các phần tử là $\hat{0} < a, b < s < \hat{1}$, với $a$ và $b$ không so sánh được. Các phần tử bất khả quy đối với hội của nó là $a$, $b$ và $\hat{1}$, vì $\hat{1}$ chỉ phủ $s$, và $s = a \vee b$. Ở đây $\hat{1}$ nằm trên cả $a$ lẫn $b$. Với năm phần tử của dàn, các tập gồm các phần tử bất khả quy đối với hội nằm dưới chúng là $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$ và $\{a, b, \hat{1}\}$. Đó chính là các tập con đóng theo chiều đi xuống. Chỉ có thể leo lên thang của $\hat{1}$ sau khi đã leo các thang của $a$ và $b$.

Vậy câu hỏi của chương này là: có phải mỗi dàn phân phối hữu hạn đều là một họ gồm các tập đóng theo chiều đi xuống trong một tập sắp thứ tự? Định lý Birkhoff ở @sec:brk-theorem trả lời là có. Tập sắp thứ tự đó là tập các phần tử bất khả quy đối với hội, và nó là duy nhất sai khác một phép đẳng cấu.

## Quy ước

Mọi tập sắp thứ tự và mọi dàn trong chương này đều hữu hạn. Một tập sắp thứ tự có thể rỗng, và một dàn có ít nhất một phần tử. Một xích có $k + 1$ phần tử có độ dài $k$, như ở Chương 9 của D2. Chiều cao $h(P)$ của Chương 1 đếm các phần tử, không đếm các bước. Ta viết $[m]$ cho xích $1 < 2 < \dots < m$, với $[0] = \varnothing$. Một tập sắp thứ tự có một phần tử được viết là $1$, và $2 + 1$ là một xích $a < b$ cùng với một phần tử thứ ba $c$ không so sánh được với cả hai phần tử kia, như trong @def:lnx-ordinal-sum.

::: check chk:brk-opening

1. Liệt kê các lũy thừa nguyên tố $p^k$ với $k \ge 1$ chia hết $600$. Những ước nào của $360$ chia hết cho $8$ và cho $9$?
2. Tập lũy thừa nguyên tố nào ứng với $\gcd(60, 72)$? Kiểm tra rằng nó là giao của hai tập ở trên.
3. Trong hình vuông có thêm một phần tử mới ở trên cùng, những tập con nào của $\{a, b, \hat{1}\}$ không đóng theo chiều đi xuống?
:::
