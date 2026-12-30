---
title: "Ước chung lớn nhất"
source: content/S17-functions-and-graphs/07-dividing-polynomials/05-pdiv-gcd.md
source_hash: "82dbc236"
translator: agent
reviewed_by: ""
---

Các đa thức
$$ p(x) = x^3 - 2x^2 - 5x + 6 \qquad \text{và} \qquad s(x) = x^3 - 6x^2 + 11x - 6 $$
có nghiệm chung không? Có một cách không cần phân tích thành nhân tử. Nếu một số $a$ là nghiệm của cả hai, thì nó cũng là nghiệm của hiệu của chúng:
$$ p(x) - s(x) = 4x^2 - 16x + 12 = 4\left(x^2 - 4x + 3\right) = 4(x - 1)(x - 3). $$
Vậy một nghiệm chung chỉ có thể là 1 hoặc 3. Thử lại cho thấy $p$ và $s$ bằng 0 tại cả hai số này, nên các nghiệm chung là 1 và 3.

Cùng ý tưởng đó tìm được ước chung lớn nhất của các số tự nhiên. Một ước chung của 91 và 35 cũng là ước của $91 - 2 \cdot 35 = 21$. Vậy ta có thể thay cặp 91, 35 bằng cặp nhỏ hơn 35, 21, và cứ thế tiếp tục. Trong mục này ta làm điều tương tự với các đa thức.

## Ước chung

Một đa thức $g \ne 0$ *là ước của* một đa thức $p$ nếu $p = g\,u$ với một đa thức $u$ nào đó, tức là nếu $p$ chia hết cho $g$. Một *ước chung* của $p$ và $s$ là một đa thức là ước của cả hai. Mỗi số $c \ne 0$ là ước của mọi đa thức, vì $p = c \cdot \frac{1}{c}p$. Và nếu $g$ là ước của $p$, thì $c\,g$ cũng vậy. Vì vậy ta chọn ra một trong các bội $c\,g$ này theo một quy tắc: hệ số cao nhất của nó bằng 1.

::: definition def:pdiv-gcd (Ước chung lớn nhất)
Cho $p$ và $s$ là các đa thức không đồng thời bằng 0. **Ước chung lớn nhất của hai đa thức** $p$ và $s$ là ước chung monic của $p$ và $s$ có bậc lớn nhất. Ta viết nó là $\gcd(p, s)$.
:::

“Lớn nhất” ở đây có nghĩa là “có bậc lớn nhất”. @thm:pdiv-euclid cho thấy chỉ có một đa thức có tính chất này.

Với cặp đa thức ở đầu mục, $x - 1$, $x - 3$ và $x^2 - 4x + 3$ là các ước chung monic, vì $p = \left(x^2 - 4x + 3\right)(x + 2)$ và $s = \left(x^2 - 4x + 3\right)(x - 2)$. Một ước chung bậc 3 sẽ phải là một số nhân với $p$ và một số nhân với $s$, mà $p$ không phải là một số nhân với $s$. Vậy $\gcd(p, s) = x^2 - 4x + 3$.

::: example ex:pdiv-not-gcd
Đa thức $2x^2 - 8x + 6$ là ước của $p$ và $s$, và nó có bậc lớn nhất là 2. Nhưng nó không phải là ước chung lớn nhất, vì nó không phải là đa thức monic.
:::

## Thuật toán Euclid

Bổ đề tiếp theo là bước của thuật toán. Nó đúng với mọi đa thức, kể cả khi $r$ không phải là dư.

::: lemma lem:pdiv-same-divisors (Phép chia giữ nguyên các ước chung)
Cho $p$, $s$, $q$ và $r$ là các đa thức với $p = s\,q + r$. Khi đó các ước chung của $p$ và $s$ cũng chính là các ước chung của $s$ và $r$.
:::

::: proof
Giả sử $g$ là ước của $p$ và $s$: $p = g\,u$ và $s = g\,v$. Khi đó $r = p - s\,q = g\,u - g\,v\,q = g\,(u - v\,q)$, nên $g$ là ước của $r$. Vậy $g$ là một ước chung của $s$ và $r$.

Bây giờ giả sử $g$ là ước của $s$ và $r$: $s = g\,v$ và $r = g\,w$. Khi đó $p = s\,q + r = g\,(v\,q + w)$, nên $g$ là ước của $p$. Vậy $g$ là một ước chung của $p$ và $s$.
:::

::: theorem thm:pdiv-euclid (Thuật toán Euclid)
Cho $p$ và $s$ là các đa thức với $s \ne 0$. Chia $p$ cho $s$ được dư $r_1$. Nếu $r_1 \ne 0$, chia $s$ cho $r_1$ được dư $r_2$. Nếu $r_2 \ne 0$, chia $r_1$ cho $r_2$ được dư $r_3$, và cứ thế tiếp tục.

1. Sau nhiều nhất (bậc của $s$) $+ 1$ phép chia, sẽ có một dư bằng 0.
2. Gọi $g$ là dư cuối cùng khác 0 (hoặc $g = s$ nếu $r_1 = 0$). Khi đó $g$ là ước của $p$ và $s$, và mọi ước chung của $p$ và $s$ đều là ước của $g$.
3. $\gcd(p, s)$ là $g$ chia cho hệ số cao nhất của nó, và đó là ước chung monic duy nhất có bậc lớn nhất.
:::

::: proof
1. Theo @thm:pdiv-division, bậc của $s$, $r_1$, $r_2$, ... giảm ít nhất 1 sau mỗi bước, chừng nào các dư còn khác 0. Một bậc thì lớn hơn hoặc bằng 0, nên sau nhiều nhất (bậc của $s$) $+ 1$ bước sẽ có một dư bằng 0.

2. Viết $r_{-1} = p$ và $r_0 = s$. Khi đó các phép chia là $r_{j-2} = r_{j-1}\,q_j + r_j$ với $j = 1, 2, \ldots$, và $g = r_k$ là dư cuối cùng khác 0, nên $r_{k-1} = g\,q_{k+1} + 0$. Theo @lem:pdiv-same-divisors, dùng một lần cho mỗi phép chia, các cặp
$$ (p, s), \ (s, r_1), \ (r_1, r_2), \ \ldots, \ (r_{k-1}, g) $$
đều có cùng các ước chung. Vì $r_{k-1} = g\,q_{k+1}$, một đa thức là ước của cả $r_{k-1}$ và $g$ khi và chỉ khi nó là ước của $g$. Vậy các ước chung của $p$ và $s$ là các đa thức là ước của $g$. Vì $g = g \cdot 1$, đa thức $g$ là một trong số đó.

3. Cho $h$ là một ước chung của $p$ và $s$. Theo phần 2, $g = h\,u$ với một đa thức $u$ nào đó, và $u \ne 0$ vì $g \ne 0$. Theo @prop:poly-degree-product, bậc của $g$ bằng bậc của $h$ cộng với bậc của $u$. Vậy bậc của $h$ không vượt quá bậc của $g$, và $g$ có bậc lớn nhất trong các ước chung. Nếu $h$ cũng có bậc lớn nhất này, thì $u$ là một số $c \ne 0$, và $h = \frac{1}{c}g$. Đa thức $h$ này là đa thức monic chỉ khi $c$ là hệ số cao nhất của $g$. Vậy có đúng một ước chung có bậc lớn nhất là đa thức monic.
:::

Ta có thể nhân một dư với một số khác 0 trước phép chia tiếp theo. Việc này giữ nguyên các ước chung và có thể khử các phân số.

::: example ex:pdiv-euclid-cubics
Với $p(x) = x^3 - 2x^2 - 5x + 6$ và $s(x) = x^3 - 6x^2 + 11x - 6$, phép chia thứ nhất là
$$ p = 1 \cdot s + \left(4x^2 - 16x + 12\right). $$
Phép chia thứ hai là $s$ chia cho $4x^2 - 16x + 12$:
$$ s = \left(\tfrac{1}{4}x - \tfrac{1}{2}\right)\left(4x^2 - 16x + 12\right) + 0. $$
Vậy $g = 4x^2 - 16x + 12$, và $\gcd(p, s) = x^2 - 4x + 3$. @fig:pdiv-euclid cho thấy các bậc giảm dần, bên cạnh cùng thuật toán đó cho 91 và 35.
:::

::: figure fig:pdiv-euclid {fig=s17-pdiv-euclid width=1}
Thuật toán Euclid. (a) Với 91 và 35, các số dư 21, 14, 7 và 0 nhỏ dần, và số dư cuối cùng khác 0 là $\gcd(91, 35) = 7$. (b) Với $p$ và $s$ của @ex:pdiv-euclid-cubics, các bậc 3, 3, 2 giảm dần, và dư tiếp theo bằng 0.
:::

::: example ex:pdiv-euclid-coprime
Cho $p(x) = x^3 + x + 1$ và $s(x) = x^2 + 1$. Khi đó $x^3 + x + 1 = \left(x^2 + 1\right)x + 1$, nên $r_1 = 1$. Tiếp theo, $x^2 + 1 = 1 \cdot \left(x^2 + 1\right) + 0$. Vậy $g = 1$ và $\gcd(p, s) = 1$. Hai đa thức này không có ước chung nào có bậc từ 1 trở lên.
:::

## Nghiệm chung

Bây giờ ta chứng minh điều mà phần đầu mục đã gợi ý.

::: proposition prop:pdiv-common-roots (Nghiệm chung)
Cho $p$ và $s$ là các đa thức, với $s \ne 0$. Một số $a$ là nghiệm của cả $p$ và $s$ khi và chỉ khi $a$ là nghiệm của $\gcd(p, s)$.
:::

::: proof
Gọi $g$ là dư cuối cùng khác 0 trong @thm:pdiv-euclid. Ước chung lớn nhất là $g$ chia cho một số, nên nó có cùng các nghiệm như $g$.

Cho $a$ là một nghiệm của $g$. Theo @thm:pdiv-euclid, $g$ là ước của $p$: $p = g\,u$. Theo @prop:poly-value-product, $p(a) = g(a)\,u(a) = 0 \cdot u(a) = 0$. Tương tự, $s(a) = 0$.

Bây giờ cho $a$ là một nghiệm của $p$ và của $s$. Phép chia thứ nhất cho $r_1 = p - s\,q_1$, nên $r_1(a) = p(a) - s(a)\,q_1(a) = 0$. Phép chia thứ hai cho $r_2 = s - r_1\,q_2$, nên $r_2(a) = 0$ nữa. Cứ như vậy, mỗi dư của thuật toán đều có giá trị 0 tại $a$, và dư cuối cùng khác 0, tức là $g$, cũng vậy.
:::

@fig:pdiv-gcd-roots cho thấy đồ thị của cặp đa thức ở đầu mục và đồ thị của ước chung lớn nhất của chúng. Trong @ex:pdiv-euclid-coprime ước chung lớn nhất là 1, không có nghiệm nào, nên $x^3 + x + 1$ và $x^2 + 1$ không có nghiệm chung.

::: figure fig:pdiv-gcd-roots {fig=s17-pdiv-gcd-roots width=0.8}
Đồ thị của $p(x) = x^3 - 2x^2 - 5x + 6$ và $s(x) = x^3 - 6x^2 + 11x - 6$, và đường nét đứt là đồ thị của ước chung lớn nhất $x^2 - 4x + 3$ của chúng. Các nghiệm chung được đánh dấu 1 và 3 là các nghiệm của ước chung lớn nhất.
:::

::: pitfall pit:pdiv-gcd-values
Ước chung lớn nhất của hai đa thức không phải là ước chung lớn nhất của các giá trị của chúng. Các đa thức $x^2 + 1$ và $x^2 + 3$ có ước chung lớn nhất là 1, vì $x^2 + 3 = 1 \cdot \left(x^2 + 1\right) + 2$ và số 2 là ước của $x^2 + 1$. Nhưng tại $x = 1$, các giá trị 2 và 4 của chúng có ước chung lớn nhất là 2.
:::

::: check chk:pdiv-gcd
1. Tìm $\gcd\left(x^2 - 1, \ x^2 + x - 2\right)$ bằng thuật toán Euclid.
2. Tìm các nghiệm chung của $x^2 - 5x + 6$ và $x^2 - 7x + 12$.
3. Đúng hay sai: nếu $\gcd(p, s) = 1$, thì $p$ và $s$ không có nghiệm chung.
4. $2x - 2$ có phải là ước chung lớn nhất của $x^2 - 1$ và $x^2 + x - 2$ không?
:::
