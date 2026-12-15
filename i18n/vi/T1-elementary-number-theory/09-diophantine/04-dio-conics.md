---
title: Điểm hữu tỉ trên đường cônic
source: content/T1-elementary-number-theory/09-diophantine/04-dio-conics.md
source_hash: "934a0493"
translator: agent
reviewed_by: ""
---

Một đường cong $C$ cho bởi $f(x, y) = 0$, trong đó $f$ có hệ số hữu tỉ, có một **điểm hữu tỉ** $(x, y)$ nếu cả hai tọa độ đều hữu tỉ và $f(x, y) = 0$. Ta viết $C(\mathbb{Q})$ cho tập các điểm hữu tỉ. Một đường cônic là một đường cong bậc 2. Phương pháp của @prop:dio-rational-circle dùng được cho mọi đường cônic.

::: proposition prop:dio-conic-line (Một đường thẳng qua một điểm)
Cho $C$ là một đường cônic $f(x, y) = 0$ có hệ số hữu tỉ và không là hợp của hai đường thẳng, và cho $P \in C(\mathbb{Q})$. Khi đó mỗi đường thẳng qua $P$ có hệ số góc hữu tỉ, và đường thẳng đứng, cắt $C$ tại nhiều nhất một điểm nữa, và điểm đó hữu tỉ. Mọi điểm của $C(\mathbb{Q})$ khác $P$ đều có được theo cách này.
:::

::: proof
Đặt $P = (x_0, y_0)$ và lấy đường thẳng $x = x_0 + s$, $y = y_0 + ts$ với $t$ hữu tỉ. Vì $f(x_0, y_0) = 0$, đa thức $g(s) = f(x_0 + s, y_0 + ts)$ không có hệ số tự do. Nó có bậc nhiều nhất là 2, nên $g(s) = s\bigl(A(t)s + B(t)\bigr)$ với $A(t)$ và $B(t)$ hữu tỉ. Nếu $A(t) \neq 0$, điểm thứ hai có $s = -B(t)/A(t)$, là số hữu tỉ. Nếu $A(t) = 0$, thì không có điểm thứ hai, hoặc đường thẳng nằm trên $C$, điều mà giả thiết loại trừ. Đường thẳng đứng được xử lý theo cùng cách. Ngược lại, đường thẳng qua $P$ và một điểm hữu tỉ $Q$ có hệ số góc hữu tỉ hoặc là đường thẳng đứng.
:::

Vậy một đường cônic có một điểm hữu tỉ thì có vô hạn điểm hữu tỉ, cho bởi các hàm hữu tỉ của một tham số $t$. Chẳng hạn, $x^2 - 2y^2 = 1$ có điểm $(-1, 0)$, và các đường thẳng qua điểm đó cho mọi điểm hữu tỉ của nó (@exr:dio-rational-slope).

## Khi nào có một điểm đầu tiên?

Khử mẫu biến một điểm hữu tỉ của $x^2 + y^2 = 3$ thành một nghiệm nguyên của $x^2 + y^2 = 3z^2$ với $z \neq 0$. Theo cùng cách, sau một phép đổi biến, mọi đường cônic dẫn đến một phương trình $ax^2 + by^2 + cz^2 = 0$. Chia bớt các thừa số chính phương và các thừa số chung, ta có thể lấy $a$, $b$, $c$ không có ước chính phương và đôi một nguyên tố cùng nhau. Legendre tìm ra các điều kiện chính xác để có một nghiệm khác $(0, 0, 0)$. Ông chứng minh chúng trong một bản luận văn cho năm 1785 và nêu lại trong cuốn Essai năm 1798 [@legendre1798; @weil1984].

::: theorem thm:dio-legendre (Định lý Legendre)
Cho $a$, $b$, $c$ là các số nguyên khác không, không có ước chính phương và đôi một nguyên tố cùng nhau. Khi đó $ax^2 + by^2 + cz^2 = 0$ có một nghiệm nguyên không đồng thời bằng không khi và chỉ khi

1. $a$, $b$, $c$ không cùng dấu, và
2. $-bc$ là một số chính phương modulo $|a|$, $-ca$ là một số chính phương modulo $|b|$, và $-ab$ là một số chính phương modulo $|c|$.
:::

::: proof
Ta chứng minh các điều kiện là cần. Nếu $a, b, c$ cùng dấu, vế trái chỉ bằng không tại $(0, 0, 0)$. Bây giờ cho $(x, y, z)$ là một nghiệm không đồng thời bằng không, và chia cho ước chung lớn nhất để $\gcd(x, y, z) = 1$. Cho $p$ là một số nguyên tố chia hết $a$. Khi đó $by^2 + cz^2 \equiv 0 \pmod p$. Nếu $p \mid z$, thì $p \mid by^2$, và $p \nmid b$, nên $p \mid y$. Khi đó $p^2$ chia hết $by^2 + cz^2 = -ax^2$. Vì $a$ không có ước chính phương, $p \mid x$, trái với $\gcd(x, y, z) = 1$. Vậy $p \nmid z$, và với $w \equiv byz^{-1} \pmod p$ ta được
$$
w^2 \equiv b^2 y^2 z^{-2} \equiv b \cdot (-c) \pmod p .
$$
Vậy $-bc$ là một số chính phương modulo mỗi thừa số nguyên tố của $a$. Vì $a$ không có ước chính phương, định lý phần dư Trung Hoa làm cho nó là một số chính phương modulo $|a|$. Hai điều kiện còn lại suy ra theo tính đối xứng. Ta không chứng minh rằng các điều kiện là đủ. [@irelandrosen1990] có một chứng minh.
:::

Các điều kiện nói rằng phương trình có một nghiệm khác không trên tập số thực và modulo mọi lũy thừa của mọi số nguyên tố. @fig:dio-conic-local kiểm tra sáu phương trình.

::: figure fig:dio-conic-local {fig=t1-dio-conic-local width=0.95}
Các điều kiện của @thm:dio-legendre cho sáu phương trình. Một điều kiện không thỏa được tô màu. Khi cả bốn điều kiện đều thỏa, một phép tìm kiếm tìm được một nghiệm nhỏ, như định lý hứa hẹn.
:::

Chẳng hạn, $x^2 + y^2 - 3z^2 = 0$ không thỏa điều kiện về $-ab = -1$ modulo 3, vì $-1$ không là số chính phương modulo 3. Vậy $x^2 + y^2 = 3z^2$ chỉ có nghiệm $(0, 0, 0)$, và đường tròn $x^2 + y^2 = 3$ không có điểm hữu tỉ nào. Phương trình $x^2 + y^2 = 5z^2$ thỏa các điều kiện, vì $-1 \equiv 2^2 \pmod 5$, và quả thật $1 + 4 = 5$.

Khẳng định rằng một nghiệm trên tập số thực và modulo mọi lũy thừa nguyên tố kéo theo một nghiệm hữu tỉ là nguyên lý Hasse cho đường cônic. Nó đúng cho các dạng toàn phương với số biến bất kỳ, và nó sai cho một số đường cong bậc 3.

::: check chk:dio-conics
1. Dùng điểm $(1, 1)$ của $x^2 + y^2 = 2$ và đường thẳng có hệ số góc $t$ qua điểm đó để tìm một điểm hữu tỉ khác.
2. Phương trình $x^2 + y^2 = 7z^2$ có nghiệm khác không hay không?
3. Vì sao $a$, $b$, $c$ không được cùng dấu?
:::
