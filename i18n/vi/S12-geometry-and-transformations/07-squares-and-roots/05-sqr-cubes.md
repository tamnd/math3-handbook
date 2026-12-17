---
title: Lập phương và căn bậc ba
source: content/S12-geometry-and-transformations/07-squares-and-roots/05-sqr-cubes.md
source_hash: "da1497a8"
translator: agent
reviewed_by: ""
---

Một hình lập phương có cạnh $s$ có thể tích $s \cdot s \cdot s = s^3$. Đây là lập phương của $s$, lũy thừa của $s$ với số mũ 3. @fig:sqr-cubes vẽ các hình lập phương có cạnh từ 1 đến 4, xếp bằng các hình lập phương đơn vị. Một hình lập phương cạnh 3 gồm 3 lớp, mỗi lớp 3 hàng, mỗi hàng 3 hình lập phương đơn vị, nên thể tích của nó là $3^3 = 27$.

::: figure fig:sqr-cubes {fig=s12-sqr-cubes width=0.85}
Các hình lập phương có cạnh 1, 2, 3 và 4 chứa 1, 8, 27 và 64 hình lập phương đơn vị.
:::

Lập phương của các số tự nhiên là $0, 1, 8, 27, 64, 125, 216, 343, 512, 729$ và $1000$. Chúng tăng nhanh hơn các bình phương. Khi cạnh gấp đôi, diện tích một mặt được nhân với 4, nhưng thể tích được nhân với $2^3 = 8$.

## Lập phương của số âm

Một số âm có lập phương âm. Chẳng hạn, $(-2)^3 = (-2) \cdot (-2) \cdot (-2) = 4 \cdot (-2) = -8$. Hai thừa số đầu cho một số dương, và thừa số thứ ba lại làm nó thành âm. Vậy bình phương và lập phương hoạt động khác nhau. Các số 2 và $-2$ có cùng bình phương, nhưng chúng có lập phương khác nhau: 8 và $-8$.

::: proposition prop:sqr-cube-order (Lập phương giữ nguyên thứ tự)
Cho $x < y$ là hai số bất kỳ. Khi đó $x^3 < y^3$.
:::

::: proof
Có ba trường hợp.

Nếu $0 \le x < y$ thì $x^2 < y^2$ theo @prop:sqr-order. Nhân $x \le y$ với $x^2 \ge 0$, và nhân $x^2 < y^2$ với $y > 0$. Ta được $x^3 = x^2 \cdot x \le x^2 \cdot y < y^2 \cdot y = y^3$.

Nếu $x < 0 \le y$ thì $x^3$ âm còn $y^3$ bằng 0 hoặc dương, nên $x^3 < y^3$.

Nếu $x < y < 0$ thì $0 < -y < -x$. Theo trường hợp thứ nhất, $(-y)^3 < (-x)^3$, tức là $-y^3 < -x^3$. Lấy số đối của cả hai vế, bất đẳng thức đổi chiều: $x^3 < y^3$.
:::

## Căn bậc ba

::: definition def:sqr-cube-root (Căn bậc ba)
**Căn bậc ba** của một số $a$ là số có lập phương bằng $a$. Ta viết nó là $\sqrt[3]{a}$. Vậy $\left(\sqrt[3]{a}\right)^3 = a$.
:::

Với căn bậc ba, $a$ có thể âm, và căn không có điều kiện nào về dấu. Vậy $\sqrt[3]{64} = 4$, $\sqrt[3]{-27} = -3$, $\sqrt[3]{0.001} = 0.1$ và $\sqrt[3]{\frac{8}{125}} = \frac{2}{5}$. Một lần nữa định nghĩa nói “số”, và một lần nữa đây là một khẳng định.

::: theorem thm:sqr-one-cube-root (Một căn bậc ba)
Với mỗi số $a$, có đúng một số $x$ thỏa mãn $x^3 = a$.
:::

::: proof
Có nhiều nhất một số như vậy: theo @prop:sqr-cube-order, hai số khác nhau có lập phương khác nhau. Có ít nhất một số như vậy. Với $a \ge 0$, hãy lấy cạnh của một hình lập phương có thể tích $a$. Với $a < 0$, hãy lấy cạnh $e$ của một hình lập phương có thể tích $-a$. Khi đó $(-e)^3 = -e^3 = -(-a) = a$.
:::

@fig:sqr-cube-graph vẽ đồ thị của $y = x^3$. Nó đi lên từ trái sang phải không có chỗ hở, và nó xuống dưới 0 ở bên trái. Vậy mỗi đường thẳng nằm ngang gặp nó đúng một lần. Đường thẳng $y = 8$ gặp nó tại $x = 2$, và đường thẳng $y = -8$ tại $x = -2$. Hãy so sánh với @fig:sqr-equation, ở đó một đường thẳng nằm dưới 0 không gặp đồ thị của $y = x^2$.

::: figure fig:sqr-cube-graph {fig=s12-sqr-cube-graph width=0.55}
Đường cong $y = x^3$ gặp đường thẳng $y = 8$ một lần, tại $x = 2$, và gặp đường thẳng $y = -8$ một lần, tại $x = -2$. Vậy $\sqrt[3]{8} = 2$ và $\sqrt[3]{-8} = -2$.
:::

Một căn bậc ba không phải số tự nhiên thì nằm giữa hai số tự nhiên, giống như căn bậc hai. Vì $4^3 = 64 < 100 < 125 = 5^3$, căn $\sqrt[3]{100}$ nằm giữa 4 và 5. Kẹp tiếp cho thêm chữ số: $4.6^3 = 97.336$ và $4.7^3 = 103.823$, nên $4.6 < \sqrt[3]{100} < 4.7$.

::: example ex:sqr-tank (Cạnh của một bể nước hình lập phương)
Một bể nước hình lập phương chứa được $27\,000$ lít. Một mét khối là 1000 lít, nên bể chứa được $27\ \text{m}^3$. Cạnh của bể là $\sqrt[3]{27} = 3$ m.
:::

::: example ex:sqr-double-cube (Gấp đôi thể tích)
Một hình lập phương có cạnh 1 m và thể tích $1\ \text{m}^3$. Một hình lập phương thứ hai phải có thể tích gấp đôi, $2\ \text{m}^3$. Cạnh của nó là $\sqrt[3]{2}$ m, chứ không phải 2 m. Một hình lập phương cạnh 2 m có thể tích gấp 8 lần. Vì $1.25^3 \approx 1.95$ và $1.26^3 \approx 2.0004$, cạnh dài khoảng $1.26$ m.
:::

::: pitfall pit:sqr-cube-third (Căn bậc ba không phải là một phần ba)
Căn bậc ba của 27 là 3, còn $27 \div 3 = 9$. Vậy căn bậc ba không phải là số đó chia cho 3. Điều tương tự đúng với căn bậc hai: $\sqrt{16} = 4$ không phải là $16 \div 2 = 8$. Hãy thử lại mỗi căn: lập phương của nó phải cho lại số ban đầu.
:::

::: check chk:sqr-cubes
1. Tính $5^3$, $(-4)^3$ và $0.2^3$.
2. Tìm $\sqrt[3]{125}$, $\sqrt[3]{-1}$ và $\sqrt[3]{\frac{1}{8}}$.
3. $\sqrt[3]{50}$ nằm giữa hai số tự nhiên nào?
4. Một hình lập phương có thể tích $216\ \text{cm}^3$. Mỗi cạnh dài bao nhiêu?
:::
