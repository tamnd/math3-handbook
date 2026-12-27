---
title: Phương pháp xuống thang vô hạn
source: content/T1-elementary-number-theory/09-diophantine/03-dio-descent.md
source_hash: "232c0039"
translator: agent
reviewed_by: ""
---

Fermat gọi phương pháp ưa thích của ông là **phương pháp xuống thang vô hạn**. Để chứng tỏ một phương trình không có nghiệm nguyên dương, ta chứng tỏ rằng mỗi nghiệm cho một nghiệm khác gắn với một số nguyên dương nhỏ hơn. Khi đó các nghiệm sẽ tạo thành một chuỗi không dứt gồm các số nguyên dương ngày càng nhỏ, như trong @fig:dio-descent, và không có chuỗi nào như vậy.

::: figure fig:dio-descent {fig=t1-dio-descent width=0.7}
Xuống thang qua một hình vẽ. Một nghiệm với $z_0$ cho một nghiệm với $z_1 < z_0$, nghiệm này cho $z_2 < z_1$, và cứ thế. Các bước không thể xuống dưới $z = 1$, nên nghiệm đầu tiên không thể tồn tại.
:::

::: proposition prop:dio-descent (Nguyên lý xuống thang)
Cho $S$ là một tập các nghiệm của một phương trình, và cho $h$ gán một số nguyên dương cho mỗi nghiệm trong $S$. Nếu với mọi nghiệm $s \in S$ có một nghiệm $s' \in S$ với $h(s') < h(s)$, thì $S$ rỗng.
:::

::: proof
Nếu $S$ khác rỗng, thì tập các giá trị $h(s)$ có một phần tử nhỏ nhất theo [[well-ordering-principle|nguyên lý sắp thứ tự tốt]], chẳng hạn $h(s_0)$. Nghiệm $s_0'$ sẽ có giá trị nhỏ hơn, mâu thuẫn.
:::

::: lean prop:dio-descent
:::

Một ví dụ đầu tiên: $\sqrt 2$ là số vô tỉ. Giả sử $\sqrt 2 = p/q$ với các số nguyên dương $p$ và $q$. Vì $1 < \sqrt 2 < 2$, ta có $q < p < 2q$. Một phép tính ngắn cho
$$
\sqrt 2 = \frac{2q - p}{p - q} ,
$$
và $0 < p - q < q$. Vậy mỗi cách biểu diễn có một cách biểu diễn khác với mẫu số nhỏ hơn, và @prop:dio-descent kết thúc vấn đề.

## Phương trình $x^4 + y^4 = z^2$

::: theorem thm:dio-fermat-four (Fermat)
Phương trình $x^4 + y^4 = z^2$ không có nghiệm nguyên dương.
:::

::: proof
Giả sử $(x, y, z)$ là một nghiệm nguyên dương. Ta dựng một nghiệm với $z$ nhỏ hơn, và @prop:dio-descent hoàn tất chứng minh.

Nếu một số nguyên tố $p$ chia hết $x$ và $y$, thì $p^4$ chia hết $z^2$, nên $p^2$ chia hết $z$, và $(x/p, y/p, z/p^2)$ là một nghiệm với $z$ nhỏ hơn. Vậy ta có thể giả sử $\gcd(x, y) = 1$. Khi đó $(x^2, y^2, z)$ là một bộ ba Pythagore nguyên thủy. Đổi chỗ $x$ và $y$ nếu cần, $y$ chẵn, và theo @thm:dio-pythagorean
$$
x^2 = m^2 - n^2, \qquad y^2 = 2mn, \qquad z = m^2 + n^2
$$
với $m > n > 0$ nguyên tố cùng nhau và khác tính chẵn lẻ. Nếu $m$ chẵn và $n$ lẻ, thì $x^2 = m^2 - n^2 \equiv -1 \pmod 4$, điều này không thể xảy ra. Vậy $m$ lẻ và $n$ chẵn.

Bây giờ $x^2 + n^2 = m^2$ với $\gcd(m, n) = 1$, nên $(x, n, m)$ là một bộ ba nguyên thủy với $n$ chẵn. Lại theo @thm:dio-pythagorean, $n = 2rs$ và $m = r^2 + s^2$ với $r > s > 0$ nguyên tố cùng nhau. Khi đó
$$
y^2 = 2mn = 4 rs (r^2 + s^2) .
$$
Ba nhân tử $r$, $s$ và $r^2 + s^2$ đôi một nguyên tố cùng nhau, và tích của chúng là số chính phương $(y/2)^2$. Vậy mỗi nhân tử là một số chính phương: $r = u^2$, $s = v^2$ và $r^2 + s^2 = w^2$ với các số nguyên dương $u, v, w$. Điều này cho $u^4 + v^4 = w^2$, một nghiệm mới. Độ lớn của nó là $w \leq w^2 = m \leq m^2 < m^2 + n^2 = z$.
:::

::: lean thm:dio-fermat-four
:::

Vì $x^4 + y^4 = z^4 = (z^2)^2$ sẽ là một nghiệm của $x^4 + y^4 = Z^2$, ta được trường hợp $n = 4$ của định lý lớn Fermat (@sec:dio-flt).

::: proposition prop:dio-flt4 (Định lý lớn Fermat với $n = 4$)
Phương trình $x^4 + y^4 = z^4$ không có nghiệm nguyên dương. Điều tương tự đúng với $x^n + y^n = z^n$ mỗi khi $4$ chia hết $n$.
:::

::: proof
Khẳng định thứ nhất suy ra từ @thm:dio-fermat-four với $Z = z^2$. Nếu $n = 4k$, thì một nghiệm của $x^n + y^n = z^n$ cho nghiệm $(x^k, y^k, z^k)$ của phương trình thứ nhất.
:::

::: lean prop:dio-flt4
:::

## Định lý tam giác vuông của Fermat

Một số nguyên dương $n$ là một **số đồng dư** nếu nó là diện tích của một tam giác vuông có ba cạnh hữu tỉ. Tam giác $3, 4, 5$ cho thấy 6 là số đồng dư. Co một tam giác theo tỉ số $1/k$ chia diện tích cho $k^2$, nên $n$ và $nk^2$ cùng là số đồng dư hoặc cùng không. @fig:dio-right-triangle cho thấy 5 và 7 cũng là số đồng dư, với những tam giác ít hiển nhiên hơn.

::: figure fig:dio-right-triangle {fig=t1-dio-right-triangle width=0.95}
Các tam giác vuông có cạnh hữu tỉ và diện tích 6, 5 và 7, vẽ theo cùng một tỉ lệ. Các cạnh góc vuông của tam giác thứ hai là $3/2$ và $20/3$, và của tam giác thứ ba là $24/5$ và $35/12$.
:::

1 có là số đồng dư không? Fermat chứng minh rằng không, trong một ghi chú trên cuốn Diophantus của ông. Đó là chứng minh hoàn chỉnh duy nhất bằng phương pháp xuống thang mà ông để lại [@weil1984]. Chứng minh cần một kết quả đi kèm với @thm:dio-fermat-four.

::: lemma lem:dio-four-minus
Phương trình $x^4 - y^4 = z^2$ không có nghiệm nguyên dương.
:::

::: proof
Cho $(x, y, z)$ là một nghiệm nguyên dương. Như trước, ta có thể giả sử $\gcd(x, y) = 1$, và khi đó $(z, y^2, x^2)$ là một bộ ba nguyên thủy: $z^2 + (y^2)^2 = (x^2)^2$. Ta tìm một nghiệm với $x$ nhỏ hơn.

Nếu $y$ lẻ, thì theo @thm:dio-pythagorean $y^2 = m^2 - n^2$ và $x^2 = m^2 + n^2$ với $m > n > 0$ nào đó. Nhân lại, $m^4 - n^4 = (xy)^2$. Đây là một nghiệm với $m < x$.

Nếu $y$ chẵn, thì $y^2 = 2mn$ và $x^2 = m^2 + n^2$, với $m$ và $n$ nguyên tố cùng nhau và khác tính chẵn lẻ. Vì $2mn$ là một số chính phương, số lẻ trong hai số $m, n$ là một số chính phương $P^2$ và số chẵn là hai lần một số chính phương. Bây giờ $(m, n, x)$ là một bộ ba nguyên thủy, nên cạnh góc vuông chẵn của nó là $2pq$ và cạnh góc vuông lẻ là $p^2 - q^2$, với $p$ và $q$ nguyên tố cùng nhau. Cạnh góc vuông chẵn là hai lần một số chính phương, nên $pq$ là số chính phương và $p = P_1^2$, $q = Q_1^2$. Cạnh góc vuông lẻ cho $P^2 = P_1^4 - Q_1^4$, một nghiệm với $P_1 \leq p < p^2 + q^2 = x$.
:::

::: theorem thm:dio-right-triangle (Định lý tam giác vuông của Fermat)
Không có tam giác vuông nào có cạnh hữu tỉ mà diện tích bằng bình phương của một số hữu tỉ. Nói riêng, không có số chính phương nào là số đồng dư.
:::

::: proof
Giả sử một tam giác vuông có cạnh hữu tỉ có diện tích $r^2$ với $r$ hữu tỉ. Nhân các cạnh với một mẫu số chung, rồi chia cho ước chung lớn nhất của chúng, sẽ nhân diện tích với bình phương của một số hữu tỉ. Vậy ta có thể giả sử các cạnh tạo thành một bộ ba nguyên thủy $(a, b, c)$ với $ab/2$ là số chính phương. Theo @thm:dio-pythagorean,
$$
\frac{ab}{2} = mn(m - n)(m + n) .
$$
Bốn nhân tử đôi một nguyên tố cùng nhau: $m$ và $n$ nguyên tố cùng nhau và khác tính chẵn lẻ, nên $m \pm n$ lẻ, và một ước chung của $m + n$ và $m - n$ chia hết $2m$ và $2n$. Tích của chúng là một số chính phương, nên mỗi nhân tử là một số chính phương: $m = X^2$, $n = Y^2$ và $m^2 - n^2 = (m + n)(m - n) = W^2$. Khi đó $X^4 - Y^4 = W^2$ với các số nguyên dương, điều mà @lem:dio-four-minus loại trừ.
:::

Quyết định những số nguyên nào là số đồng dư là một bài toán khó. Nó gắn với các điểm hữu tỉ của đường cong $y^2 = x^3 - n^2 x$, một chủ đề của T4.

::: check chk:dio-descent
1. Kiểm tra đẳng thức $\sqrt 2 = (2q - p)/(p - q)$ với $p/q = \sqrt 2$.
2. Kiểm tra rằng tam giác có các cạnh góc vuông $24/5$ và $35/12$ có cạnh huyền $337/60$ và diện tích 7.
3. Vì sao @prop:dio-flt4 đưa định lý lớn Fermat về các số mũ $n = 4$ và $n$ là số nguyên tố lẻ?
:::
