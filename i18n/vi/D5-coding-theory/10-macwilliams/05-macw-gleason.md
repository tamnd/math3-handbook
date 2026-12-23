---
title: "Mã tự đối ngẫu và định lý Gleason"
source: content/D5-coding-theory/10-macwilliams/05-macw-gleason.md
source_hash: "b4344384"
translator: agent
reviewed_by: ""
---

Trong mục này, $C$ là một mã nhị phân tự đối ngẫu độ dài $n$, và mọi trọng số của nó đều chia hết cho 4. Các ví dụ là $\mathcal{G}_{24}$, mã Hamming mở rộng $[8, 4, 4]$ với đa thức trọng số $x^8 + 14x^4y^4 + y^8$, và các mã thặng dư bậc hai mở rộng độ dài $p + 1$ với số nguyên tố $p \equiv 7 \pmod 8$ (@exr:cycc-qr-self-dual). Theo @thm:lcod-dual-dimension, $n$ chẵn và $|C| = 2^{n/2}$.

::: proposition prop:macw-invariant (Hai phép thế) {lean="none: the order 192 of the group of substitutions needs a list of its elements over the complex numbers; the proof is long"}
Đa thức trọng số $W_C(x, y)$ không đổi dưới các phép thế
$$ \sigma \colon (x, y) \mapsto \Bigl( \frac{x + y}{\sqrt 2}, \frac{x - y}{\sqrt 2} \Bigr) , \qquad \tau \colon (x, y) \mapsto (x, iy) , $$ {#eq:macw-substitutions}
trong đó $i^2 = -1$. Chúng sinh ra một nhóm $G$ gồm 192 phép thế tuyến tính.
:::

::: proof
Đồng nhất thức cho $W_C(x, y) = 2^{-n/2} W_C(x + y, x - y)$. Vì $W_C$ thuần nhất bậc $n$, đây chính là khẳng định cho $\sigma$. Với $\tau$, dùng $i^4 = 1$.

Để đếm số phần tử của $G$, ta xét tác động lên $z = x/y$. Hai phép thế biến $z$ thành $(z + 1)/(z - 1)$ và thành $-iz$. Cả hai ánh xạ này hoán vị sáu giá trị $0, \infty, 1, -1, i, -i$, và chúng hoán vị ba cặp $\{0, \infty\}$, $\{1, -1\}$, $\{i, -i\}$. Một ánh xạ $z \mapsto (az + b)/(cz + d)$ được xác định bởi ảnh của $\infty$, 0 và 1. Ảnh của $\infty$ có 6 cách chọn, khi đó ảnh của 0 là phần tử cùng cặp với nó, và còn 4 cách chọn cho ảnh của 1. Vậy có nhiều nhất 24 ánh xạ. Các ánh xạ này gộp cả sáu giá trị thành một quỹ đạo, và bốn lũy thừa của $z \mapsto -iz$ giữ cố định $\infty$. Theo @thm:pol-orbit-stabilizer, có ít nhất $6 \cdot 4 = 24$ ánh xạ.

Hai phần tử của $G$ cho cùng một ánh xạ khi và chỉ khi chúng sai khác nhau một thừa số vô hướng $c$. Định thức của $\sigma$ và $\tau$ là $-1$ và $i$. Vậy một phần tử vô hướng trong $G$ thỏa $(c^2)^4 = 1$, tức là $c^8 = 1$. Tích các ma trận của $\sigma, \tau, \sigma, \tau, \sigma, \tau$ là
$$ \left( \frac{1}{\sqrt 2} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ 0 & i \end{pmatrix} \right)^{3} = \zeta I , \qquad \zeta = \frac{1 + i}{\sqrt 2} = e^{2\pi i/8} . $$ {#eq:macw-zeta}
Vậy cả 8 phần tử vô hướng đều xuất hiện, và $|G| = 24 \cdot 8 = 192$.
:::

::: proposition prop:macw-doubly-even-length (Độ dài chia hết cho 8) {lean="none: rests on prop:macw-invariant"}
Một mã nhị phân tự đối ngẫu có mọi trọng số chia hết cho 4 thì có độ dài chia hết cho 8.
:::

::: proof
Theo @prop:macw-invariant và @eq:macw-zeta, ta có $W_C(x, y) = W_C(\zeta x, \zeta y) = \zeta^n W_C(x, y)$. Vì $W_C \ne 0$ nên $\zeta^n = 1$, và 8 chia hết $n$.
:::

Định lý tiếp theo mô tả các đa thức bất biến dưới $G$. Ta phát biểu nó mà không chứng minh.

::: theorem thm:macw-gleason (Định lý Gleason) {lean="none: the ring of the invariants of this group is not in Mathlib; the proof is long"}
Đặt $\varphi = x^8 + 14x^4y^4 + y^8$ và $\xi = x^4y^4(x^4 - y^4)^4$. Cho $C$ là một mã nhị phân tự đối ngẫu độ dài $n$ có mọi trọng số chia hết cho 4. Khi đó có duy nhất các số nguyên $c_0, \dots, c_m$ với $m = \lfloor n/24 \rfloor$, $c_0 = 1$ và
$$ W_C(x, y) = \sum_{j=0}^{m} c_j \, \varphi^{n/8 - 3j} \, \xi^j . $$ {#eq:macw-gleason}
:::

Đây là **định lý Gleason về đa thức trọng số** [@gleason1971]. Phần khó là sự tồn tại của các số $c_j$. Một chứng minh dùng công thức Molien để đếm các đa thức bất biến ở mỗi bậc, và thấy rằng các tích lũy thừa của $\varphi$ và $\xi$ là đủ [@rainssloane2002]. Phần còn lại thì ngắn: lũy thừa thấp nhất của $y$ trong $\varphi^{n/8-3j} \xi^j$ là $y^{4j}$, với hệ số 1. Vậy $A_0, A_4, \dots, A_{4m}$ lần lượt xác định $c_0, \dots, c_m$, và chúng là các số nguyên.

::: example ex:macw-golay (Mã Golay mở rộng)
Với $n = 24$, định lý cho $W = \varphi^3 + c_1 \xi$. Hệ số của $x^{20}y^4$ là $42 + c_1$, và $\mathcal{G}_{24}$ không có từ nào trọng số 4. Vậy $W = \varphi^3 - 42\xi$ (@fig:macw-golay). Với $y^8$, điều này cho $591 + 168 = 759$, và với $y^{12}$ nó cho $2828 - 252 = 2576$, như trong @prop:macw-golay-weights.
:::

::: figure fig:macw-golay {fig=d5-macw-golay width=1}
Các hệ số của $\varphi^3$, của $-42\xi$ và của tổng của chúng, tức là đa thức trọng số của $\mathcal{G}_{24}$. Chúng triệt tiêu nhau tại các trọng số 4 và 20. Ba đồ thị có thang đo khác nhau.
:::

## Khoảng cách tối thiểu

::: theorem thm:macw-mallows-sloane (Cận Mallows-Sloane) {lean="none: rests on thm:macw-gleason"}
Cho $C$ là một mã nhị phân tự đối ngẫu độ dài $n$ có mọi trọng số chia hết cho 4. Khoảng cách tối thiểu của nó thỏa
$$ d \le 4 \Bigl\lfloor \frac{n}{24} \Bigr\rfloor + 4 . $$ {#eq:macw-mallows}
:::

::: proof
Đặt $N = n/8 = 3m + v$ với $v \in \{0, 1, 2\}$, khi đó $m = \lfloor n/24 \rfloor$. Giả sử $d > 4m + 4$. Khi đó $d \ge 4m + 8$. Đặt $x = 1$ và $y^4 = z$, và đặt $f = 1 + 14z + z^2$ và $h = z(1 - z)^4/f^3$. Theo @thm:macw-gleason, $W_C = f^N \sum_{j \le m} c_j h^j$, và theo giả thiết, $W_C = 1 + O(z^{m+2})$. Ở đây $O(z^r)$ là một chuỗi lũy thừa không có số hạng nào thấp hơn $z^r$. Vậy $f^{-N} = \sum_{j \le m} c_j h^j + O(z^{m+2})$. Chuỗi $h$ bắt đầu bằng $z$, nên mọi chuỗi lũy thừa theo $z$ là một chuỗi lũy thừa theo $h$, và $O(z^{m+2})$ trở thành $O(h^{m+2})$. Vậy hệ số của $h^{m+1}$ trong $f^{-N}$ bằng 0.

Ta tính hệ số này. Ta có $z = h \, \phi(z)$ với $\phi(z) = f^3 (1 - z)^{-4}$. Áp dụng @thm:lgi-lagrange-powers cho mỗi lũy thừa của $z$ trong một chuỗi lũy thừa $F(z)$, ta được hệ số của $h^r$ trong $F$ là $\frac{1}{r} [z^{r-1}] F'(z) \phi(z)^r$ với $r \ge 1$. Lấy $F = f^{-N}$ và $r = m + 1$. Vì $f' = 14 + 2z$ và $-N - 1 + 3(m + 1) = 2 - v$, hệ số đó là
$$ -\frac{N}{m + 1} \, [z^m] \, (14 + 2z) \, f^{2-v} \, (1 - z)^{-4m-4} . $$ {#eq:macw-extremal-count}
Mọi hệ số của ba thừa số đều không âm, vì $2 - v \ge 0$. Tích của các số hạng tự do của hai thừa số đầu với hệ số của $z^m$ trong thừa số thứ ba là dương. Vậy số này âm, mâu thuẫn.
:::

Nếu $d = 4m + 4$, mã được gọi là cực trị. Cũng phép tính đó, với số hạng $A_{4m+4} z^{m+1}$ trong $W_C$, chỉ ra rằng khi đó $A_{4m+4}$ là số @eq:macw-extremal-count bỏ đi dấu. Với $n = 24$, số này là $\frac{3}{2} \cdot 506 = 759$. Mã thặng dư bậc hai mở rộng độ dài 48 có $d = 12$, nên nó là mã cực trị, với 17296 từ trọng số 12.

Mã cực trị tồn tại với mọi độ dài chia hết cho 8 cho tới 64 [@rainssloane2002]. Với $n = 72$, cận là 16 (@fig:macw-mallows). Người ta chưa biết có mã nào với $d = 16$ hay không, và một bản thảo tháng 12 năm 2026 vẫn coi đây là câu hỏi mở [@baekkim2026].

::: figure fig:macw-mallows {fig=d5-macw-mallows width=0.9}
Cận @eq:macw-mallows và khoảng cách tối thiểu lớn nhất đã biết, với các độ dài $8, 16, \dots, 72$. Hai số trùng nhau cho tới $n = 64$.
:::

::: check chk:macw-gleason
1. Mã $[8, 4, 4]$ có $W = \varphi$. Một mã tự đối ngẫu độ dài 16 có mọi trọng số chia hết cho 4 thì có đa thức trọng số nào?
2. Một mã nhị phân tự đối ngẫu độ dài 32 chỉ có các trọng số chia hết cho 4. Theo @thm:macw-mallows-sloane, $d$ có thể lớn đến đâu?
3. Mã $\{00, 11\}$ là tự đối ngẫu. Phép thế nào trong hai phép thế làm thay đổi đa thức trọng số của nó?
:::
