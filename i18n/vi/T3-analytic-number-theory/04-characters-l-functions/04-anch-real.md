---
title: "Đặc trưng thực"
source: content/T3-analytic-number-theory/04-characters-l-functions/04-anch-real.md
source_hash: "bebf9813"
translator: agent
reviewed_by: ""
---

Một **đặc trưng thực** là một đặc trưng chỉ nhận các giá trị $0$, $1$ và $-1$. Với mỗi số nguyên tố lẻ $p$, ký hiệu Legendre $\big( \frac np \big)$ là một đặc trưng như vậy. Các đặc trưng thực là trường hợp khó trong Chương 5 và Chương 8. Vì thế ta liệt kê tất cả các đặc trưng này.

## Các đặc trưng thành phần

Ta cần ba đặc trưng ứng với số nguyên tố $2$. Với $n$ lẻ, đặt
$$ \chi_{-4}(n) = (-1)^{\frac{n - 1}{2}} , \qquad \chi_8(n) = (-1)^{\frac{n^2 - 1}{8}} , \qquad \chi_{-8}(n) = \chi_{-4}(n) \, \chi_8(n) , $$
và lấy các giá trị tại $n$ chẵn bằng $0$. Tại $n = 1, 3, 5, 7$, các giá trị của $\chi_8$ là $1, -1, -1, 1$. Với mỗi số nguyên tố lẻ $p$, đặt $p^* = (-1)^{\frac{p - 1}{2}} p$ và $\chi_{p^*}(n) = \big( \frac np \big)$. Vậy $p^* \equiv 1 \pmod 4$. Chẳng hạn, $3^* = -3$ và $5^* = 5$.

::: definition def:anch-fundamental (Biệt thức cơ bản)
Các số $-4$, $8$, $-8$ và $p^*$ với $p$ nguyên tố lẻ là các biệt thức nguyên tố. Một biệt thức cơ bản là một tích $D = P_1 \cdots P_r$ với $r \ge 1$ của các biệt thức nguyên tố đôi một nguyên tố cùng nhau. Với $D$ như vậy, đặt $\chi_D = \chi_{P_1} \cdots \chi_{P_r}$, một đặc trưng modulo $|D|$.
:::

Số $D$ xác định các thừa số này: với mỗi số nguyên tố lẻ $p \mid D$, một thừa số là $p^*$, và thương của $D$ cho tất cả các thừa số đó là $1$, $-4$, $8$ hoặc $-8$. Vậy các biệt thức cơ bản là các số $D \equiv 1 \pmod 4$ không có ước chính phương với $D \neq 1$, và các số $D = 4m$ với $m$ không có ước chính phương và $m \equiv 2$ hoặc $3 \pmod 4$. Các số đầu tiên là $-3$, $-4$, $5$, $-7$, $8$, $-8$, $-11$, $12$, $13$ và $-15$. Chẳng hạn, $12 = (-3)(-4)$.

## Danh sách

::: theorem thm:anch-real-characters (Các đặc trưng thực nguyên thủy)
1. Các đặc trưng thực nguyên thủy có môđun lớn hơn $1$ là các đặc trưng $\chi_D$ của các biệt thức cơ bản $D$. Môđun của $\chi_D$ là $|D|$, và các $D$ khác nhau cho các đặc trưng khác nhau.
2. $\chi_D(-1)$ là dấu của $D$.
3. Với $n > 0$ lẻ, giá trị $\chi_D(n)$ là ký hiệu Jacobi $\big( \frac Dn \big)$. Tại số nguyên tố $2$,
$$ \chi_D(2) = \begin{cases} 1 & \text{nếu } D \equiv 1 \pmod 8 , \\ -1 & \text{nếu } D \equiv 5 \pmod 8 , \\ 0 & \text{nếu } D \text{ chẵn.} \end{cases} $$
:::

::: proof

*Bước 1: lũy thừa của số nguyên tố lẻ.* Gọi $g$ là một căn nguyên thủy modulo $p^k$. Một đặc trưng thực có $\chi(g) = \pm 1$, nên có hai đặc trưng thực. Một là $\chi_0$. Đặc trưng kia được cảm sinh bởi ký hiệu Legendre, vì $\big( \frac gp \big) = -1$. Nó chỉ nguyên thủy khi $k = 1$.

*Bước 2: lũy thừa của 2.* Modulo $2$ chỉ có $\chi_0$, với dẫn tử $1$. Modulo $4$, đặc trưng $\chi_{-4}$ là nguyên thủy. Giả sử $k \ge 3$. Một đặc trưng thực modulo $2^k$ có $\chi(5) = \pm 1$, nên $\chi(5^j) = 1$ với $j$ chẵn. Các số $n \equiv 1 \pmod 8$ là các số $5^j$ với $j$ chẵn, vì $5^j \equiv 5$ với $j$ lẻ, và $-5^j \equiv 7$ hoặc $3$. Vậy $\chi$ được cảm sinh từ môđun $8$, và nó chỉ có thể nguyên thủy khi $k = 3$. Modulo $8$, phép thử @eq:anch-induced-test với $d = 4$ hỏi xem $\chi(5) = 1$ hay không. Vậy chỉ có hai đặc trưng với $\chi(5) = -1$ là nguyên thủy. Đó là $\chi_8$ và $\chi_{-8}$.

*Bước 3: mọi môđun.* Cho $\chi$ là một đặc trưng modulo $q > 1$, và viết nó thành một tích có một thừa số cho mỗi lũy thừa nguyên tố của $q$ (@thm:anch-count). Theo @lem:anch-conductor-product, $\chi$ nguyên thủy khi và chỉ khi mọi thừa số đều nguyên thủy. Theo chứng minh của @thm:anch-count, các giá trị của mỗi thừa số là các giá trị của $\chi$, nên $\chi$ thực khi và chỉ khi mọi thừa số đều thực. Theo Bước 1 và Bước 2, khi đó các thừa số là $\chi_{P_1}, \dots, \chi_{P_r}$ với các biệt thức nguyên tố đôi một nguyên tố cùng nhau, và $\chi = \chi_D$ với $q = |D|$. Các $D$ khác nhau có thừa số khác nhau tại một số nguyên tố nào đó, và các thừa số là duy nhất.

*Bước 4: dấu.* Từ các công thức ta có $\chi_{-4}(-1) = -1$, $\chi_8(-1) = 1$ và $\chi_{-8}(-1) = -1$. Theo @prop:rcp-jacobi-rules, $\chi_{p^*}(-1) = \big( \frac{-1}{p} \big) = (-1)^{\frac{p - 1}{2}}$, và đây là dấu của $p^*$. Vậy phần 2 đúng với các biệt thức nguyên tố, và cả hai vế của nó đều nhân tính.

*Bước 5: ký hiệu.* Cho $n > 0$ lẻ. Cả hai vế của $\chi_D(n) = \big( \frac Dn \big)$ đều nhân tính theo $D$, nên ta có thể giả sử $D$ là một biệt thức nguyên tố. Ta có $\big( \frac{-4}{n} \big) = \big( \frac{-1}{n} \big) = \chi_{-4}(n)$ và $\big( \frac 8n \big) = \big( \frac 2n \big) = \chi_8(n)$, và tích của chúng là trường hợp $-8$. Giả sử $D = p^*$. Với $p \mid n$, cả hai vế bằng $0$, và với $p \nmid n$, dùng @thm:rcp-jacobi-reciprocity:
$$ \Big( \frac{p^*}{n} \Big) = \Big( \frac{-1}{n} \Big)^{\frac{p - 1}{2}} \Big( \frac pn \Big) = (-1)^{\frac{p - 1}{2} \cdot \frac{n - 1}{2}} \Big( \frac pn \Big) = \Big( \frac np \Big) . $$
Với số nguyên tố $2$ và $D$ lẻ, để ý rằng $\big( \frac 2p \big) = 1$ nếu $p \equiv \pm 1 \pmod 8$, tức là $p^* \equiv 1 \pmod 8$, và $\big( \frac 2p \big) = -1$ nếu $p^* \equiv 5 \pmod 8$. Vì $5 \cdot 5 \equiv 1$ modulo $8$, tích theo các $p \mid D$ bằng $1$ khi $D \equiv 1$ và bằng $-1$ khi $D \equiv 5$.
:::

Vậy với $n > 0$ lẻ, ký hiệu $\big( \frac Dn \big)$ chỉ phụ thuộc vào $n$ modulo $|D|$.

::: example ex:anch-minus-163 (Một đặc trưng có nhiều giá trị bằng nhau)
Lấy $D = -163$, một biệt thức nguyên tố. Ở đây $\chi_D(p) = -1$ với cả mười hai số nguyên tố $p \le 37$, và $\chi_D(41) = \chi_D(43) = 1$. Vậy với $n \le 40$, $\chi_D(n)$ bằng $1$ hoặc $-1$ tùy theo số các thừa số nguyên tố của $n$, kể cả bội, là chẵn hay lẻ.
:::

Trong T2, $\chi_D$ là đặc trưng của trường bậc hai có biệt thức $D$, và $\chi_D(p)$ cho biết số nguyên tố $p$ phân tích trong trường này như thế nào.

::: check chk:anch-real
1. $-20$ có phải là một biệt thức cơ bản không? Còn $20$? Còn $-12$?
2. Tìm $\chi_{21}(2)$, $\chi_{21}(5)$ và $\chi_{21}(-1)$.
3. Có bao nhiêu đặc trưng thực modulo $24$, và chúng ứng với những $D$ nào?
:::
