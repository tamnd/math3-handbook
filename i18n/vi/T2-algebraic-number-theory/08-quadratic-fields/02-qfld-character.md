---
title: "Biệt thức và đặc trưng"
source: content/T2-algebraic-number-theory/08-quadratic-fields/02-qfld-character.md
source_hash: "7eb23251"
translator: agent
reviewed_by: ""
---

Ta gọi **trường bậc hai** là một trường số $K$ có bậc $2$. Nó là $\mathbb{Q}(\sqrt m)$ với đúng một số nguyên $m \neq 0, 1$ không có ước chính phương. Nó là một **trường bậc hai thực** khi $m > 0$ và một **trường bậc hai ảo** khi $m < 0$. Trong mục này một số nguyên đặt tên cho trường, và một hàm của $p$ cho biết các số nguyên tố phân rã thế nào.

## Biệt thức đặt tên cho trường

Theo @ex:nfld-quadratic, các số nguyên của $\mathbb{Q}(\sqrt m)$ có cơ sở $1, \omega$ với $\omega = \sqrt m$ nếu $m \equiv 2, 3 \pmod 4$, và $\omega = (1 + \sqrt m)/2$ nếu $m \equiv 1 \pmod 4$. Vậy biệt thức là
$$ d = \begin{cases} 4m & \text{nếu } m \equiv 2, 3 \pmod 4, \\ m & \text{nếu } m \equiv 1 \pmod 4. \end{cases} $$ {#eq:qfld-disc}

::: definition def:qfld-fundamental (Biệt thức cơ bản)
Ta gọi **biệt thức cơ bản** là biệt thức của một trường bậc hai. Vậy đó là một số nguyên $d \neq 1$ thuộc một trong hai loại: $d \equiv 1 \pmod 4$ không có ước chính phương, hoặc $d = 4m$ với $m$ không có ước chính phương và $m \equiv 2, 3 \pmod 4$.
:::

::: lean def:qfld-fundamental
:::

Trong cả hai trường hợp $K = \mathbb{Q}(\sqrt d)$, nên $d$ xác định $K$. Ta cũng có
$$ \mathcal{O}_K = \Bigl\{ \frac{x + y\sqrt d}{2} : x, y \in \mathbb{Z},\ x - dy \text{ chẵn} \Bigr\} , \qquad \operatorname{N}\Bigl(\frac{x + y\sqrt d}{2}\Bigr) = \frac{x^2 - dy^2}{4} . $$ {#eq:qfld-integers}
Các biệt thức cơ bản gần $0$ nhất là $-3, -4, -7, -8, -11$ ở phía dưới, và $5, 8, 12, 13, 17$ ở phía trên. Các số $-12$ và $-16$ không nằm trong danh sách. Chúng là biệt thức của các vành nhỏ hơn $\mathbb{Z}[\sqrt{-3}]$ và $\mathbb{Z}[2i]$.

Các biệt thức cơ bản phân tích được. Các *biệt thức nguyên tố* là $-4$, $8$, $-8$, và $q^* = (-1)^{(q-1)/2}q$ với mỗi số nguyên tố lẻ $q$, sao cho $q^* \equiv 1 \pmod 4$.

::: lemma lem:qfld-prime-discriminants (Biệt thức nguyên tố) {lean="none: Mathlib không có sự phân tích một biệt thức cơ bản thành các biệt thức nguyên tố"}
Cho $t$ là số các số nguyên tố chia hết biệt thức cơ bản $d$. Khi đó $d = d_1 \cdots d_t$ với các biệt thức nguyên tố $d_i$ đôi một nguyên tố cùng nhau, và cách phân tích này là duy nhất sai khác thứ tự.
:::

::: proof
Thừa số ứng với một số nguyên tố lẻ $q \mid d$ phải là $q^*$. Cho $e$ là tích của các $q^*$ này, nên $e \equiv 1 \pmod 4$. Nếu $d$ lẻ thì $d = \pm e$, và cả hai số đều bằng $1$ modulo $4$, nên $d = e$. Nếu $d = 4m$ với $m \equiv 3 \pmod 4$ thì $m = \pm e$, nên $m = -e$ và $d = -4e$. Nếu $d = 4m$ với $m$ chẵn thì $m = \pm 2e$ và $d = \pm 8e$. Vậy có đúng một thừa số phù hợp cho số nguyên tố $2$.
:::

Chẳng hạn $-20 = (-4) \cdot 5$, $-56 = (-7) \cdot 8$, $-84 = (-4)(-3)(-7)$ và $40 = 5 \cdot 8$.

## Đặc trưng

Theo @prop:ramk-quadratic, một số nguyên tố $p$ phân nhánh trong $K$ khi $p \mid d$, còn nếu không thì nó phân rã hoặc trơ. Ta nói $p$ *phân rã* khi $p\mathcal{O}_K = \mathfrak{p}\mathfrak{p}'$ với $\mathfrak{p} \neq \mathfrak{p}'$.

::: definition def:qfld-character (Đặc trưng của một trường bậc hai)
Ta gọi **đặc trưng của trường bậc hai** có biệt thức $d$ là hàm $\chi_d$ trên các số nguyên dương với $\chi_d(1) = 1$ và $\chi_d(nn') = \chi_d(n)\chi_d(n')$, có tại các số nguyên tố $p$ các giá trị
$$ \chi_d(p) = \begin{cases} 1 & \text{nếu } p \text{ phân rã trong } K, \\ -1 & \text{nếu } p \text{ trơ}, \\ 0 & \text{nếu } p \text{ phân nhánh}. \end{cases} $$
Nó còn được gọi là **ký hiệu Kronecker** của $d$.
:::

::: lean def:qfld-character
:::

Định nghĩa xét lần lượt từng số nguyên tố. Luật thuận nghịch biến nó thành một bảng. Với các biệt thức nguyên tố, ta định nghĩa các hàm $\nu$ trên các số nguyên dương $n$ bằng các ký hiệu Jacobi:
$$ \nu_{q^*}(n) = \left(\frac{n}{q}\right), \qquad \nu_{-4}(n) = \left(\frac{-1}{n}\right), \quad \nu_8(n) = \left(\frac{2}{n}\right), \quad \nu_{-8}(n) = \left(\frac{-2}{n}\right) , $$ {#eq:qfld-prime-characters}
trong đó ba hàm cuối dành cho $n$ lẻ, và bằng $0$ với $n$ chẵn. Mỗi hàm đều có tính nhân. Theo @prop:rcp-jacobi-rules, $\nu_{q^*}(n)$ phụ thuộc vào $n$ modulo $q$. Giá trị $\nu_{-4}(n)$ là $1$ với $n \equiv 1$ và $-1$ với $n \equiv 3 \pmod 4$. Hàm $\nu_8$ bằng $1$ trên các lớp $1, 7$ modulo $8$, và $\nu_{-8}$ bằng $1$ trên các lớp $1, 3$. Trên các lớp lẻ khác chúng bằng $-1$.

::: theorem thm:qfld-character (Đặc trưng có tính tuần hoàn) {lean="none: định lý được phát biểu qua các biệt thức nguyên tố, mà Mathlib không có"}
Cho $d = d_1 \cdots d_t$ là một biệt thức cơ bản cùng với các biệt thức nguyên tố của nó. Khi đó với mọi $n \geq 1$
$$ \chi_d(n) = \nu_{d_1}(n) \cdots \nu_{d_t}(n) . $$ {#eq:qfld-character-product}
Vậy $\chi_d(n)$ chỉ phụ thuộc vào $n$ modulo $\lvert d \rvert$, và nó bằng $0$ khi và chỉ khi $\gcd(n, d) > 1$. Với $n$ và $n'$ dương thỏa mãn $n + n' \equiv 0 \pmod{\lvert d \rvert}$, ta có $\chi_d(n') = \chi_d(n)$ nếu $d > 0$, và $\chi_d(n') = -\chi_d(n)$ nếu $d < 0$.
:::

::: proof
Cả hai vế của @eq:qfld-character-product đều có tính nhân và bằng $1$ tại $n = 1$. Vậy chỉ cần xét một số nguyên tố $n = p$. Nếu $p \mid d$ thì cả hai vế bằng $0$.

Cho $p \nmid d$ là lẻ. Khi đó $p$ phân rã khi và chỉ khi $d$ là một bình phương modulo $p$. Vậy $\chi_d(p)$ là ký hiệu Legendre $\left(\frac dp\right) = \prod_i \left(\frac{d_i}{p}\right)$. Với $d_i = -4, 8, -8$, thừa số là $\left(\frac{-1}{p}\right)$, $\left(\frac{2}{p}\right)$ hoặc $\left(\frac{-2}{p}\right)$, vì $4$ là một bình phương. Với $d_i = q^*$, ta dùng @thm:rcp-jacobi-reciprocity và $\left(\frac{-1}{p}\right) = (-1)^{(p-1)/2}$:
$$ \left(\frac{q^*}{p}\right) = \left(\frac{-1}{p}\right)^{(q-1)/2}\left(\frac qp\right) = (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}}\left(\frac qp\right) = \left(\frac pq\right) . $$
Trong mọi trường hợp, thừa số là $\nu_{d_i}(p)$.

Cho $p = 2$ và cho $d$ lẻ. Khi đó $2$ phân rã với $d \equiv 1 \pmod 8$ và trơ với $d \equiv 5 \pmod 8$. Trong trường hợp thứ nhất $\lvert d \rvert \equiv \pm 1 \pmod 8$, và trong trường hợp thứ hai $\lvert d \rvert \equiv \pm 3 \pmod 8$. Vậy $\chi_d(2)$ là ký hiệu Jacobi $\left(\frac{2}{\lvert d \rvert}\right) = \prod_{q \mid d}\left(\frac 2q\right) = \prod_i \nu_{d_i}(2)$. Điều này chứng minh @eq:qfld-character-product.

Hàm $\nu_{d_i}(n)$ phụ thuộc vào $n$ modulo $\lvert d_i \rvert$ và bằng $0$ khi và chỉ khi $\gcd(n, d_i) > 1$, nên khẳng định thứ hai được suy ra. Với khẳng định cuối, cho $n + n'$ là một bội của $\lvert d \rvert$. Khi đó $\nu_{q^*}(n') = \left(\frac{-1}{q}\right)\nu_{q^*}(n)$, và dấu ở đây là dấu của $q^*$. Từ các bảng modulo $4$ và $8$, dấu là $-1$ đối với $\nu_{-4}$ và $\nu_{-8}$ và là $1$ đối với $\nu_8$. Vậy nó luôn là dấu của $d_i$, và tích của các dấu này là dấu của $d$.
:::

Từ nay ta viết $\chi_{d_i}$ thay cho $\nu_{d_i}$. Điều này khớp với @def:qfld-character, vì với $t = 1$ định lý nói rằng $\chi_{d_1} = \nu_{d_1}$. Vậy $\chi_d = \chi_{d_1} \cdots \chi_{d_t}$.

::: example ex:qfld-chi-23 (Trường $\mathbb{Q}(\sqrt{-23})$)
Ở đây $\chi_{-23}(n) = \left(\frac{n}{23}\right)$. Giá trị là $1$ trên các bình phương modulo $23$, tức là các lớp $1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18$. Vậy $2$, $3$ và $13$ phân rã, $5$ và $7$ trơ, và $23$ phân nhánh. Số nguyên tố $47 \equiv 1$ phân rã, còn số nguyên tố $1009 = 43 \cdot 23 + 20$ trơ. Trong @fig:qfld-character các điểm $n$ và $23 - n$ có dấu trái nhau, vì $d < 0$.
:::

::: figure fig:qfld-character {fig=t2-qfld-character width=0.62}
Các giá trị của $\chi_{-23}$ trên các thặng dư modulo $23$, từ $0$ ở trên cùng theo chiều kim đồng hồ. Một điểm đặc có giá trị $1$, một điểm rỗng có giá trị $-1$, và dấu chéo tại $0$ có giá trị $0$. Các đường chấm nối $n$ với $23 - n$ với $n = 1, 2, 3$.
:::

::: pitfall pit:qfld-kronecker (Số nguyên tố 2)
Với $p$ lẻ, ta có thể quyết định sự phân rã bằng câu hỏi “$d$ có là một bình phương modulo $p$ không?”. Với $p = 2$ câu hỏi này vô ích, vì mọi số nguyên đều là bình phương modulo $2$. Số nguyên tố $2$ phân rã khi $d$ bằng $1$ modulo $8$. Với $d = -23 \equiv 1 \pmod 8$ nó phân rã, và với $d = -19 \equiv 5 \pmod 8$ nó trơ.
:::

::: check chk:qfld-character
1. Những số nào trong các số $-24$, $-28$, $-36$, $21$, $45$ và $60$ là biệt thức cơ bản? Gọi tên các trường.
2. Viết $-24$, $60$ và $-104$ thành tích của các biệt thức nguyên tố.
3. Các số $2$, $3$ và $11$ phân rã thế nào trong $\mathbb{Q}(\sqrt{10})$? Với những thặng dư nào modulo $40$ thì một số nguyên tố phân rã ở đó?
:::
