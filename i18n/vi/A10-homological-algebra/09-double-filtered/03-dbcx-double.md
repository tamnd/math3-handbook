---
title: "Phức kép"
source: content/A10-homological-algebra/09-double-filtered/03-dbcx-double.md
source_hash: "922f6dc4"
translator: agent
reviewed_by: ""
---

## Hai bộ lọc của phức toàn phần

Cho $C$ là một phức kép, và cho $\operatorname{Tot}(C)$ là $\operatorname{Tot}^{\oplus}(C)$, với các tổng trực tiếp. Nếu các đường chéo là hữu hạn, đây là phức toàn phần của @def:chcx-total. Có hai bộ lọc bằng các phức con:
$$ {}^{I}F^p\operatorname{Tot}(C)^n = \bigoplus_{i \geq p} C^{i,\,n-i} , \qquad {}^{II}F^p\operatorname{Tot}(C)^n = \bigoplus_{j \geq p} C^{n-j,\,j} . $$ {#eq:dbcx-two-filtrations}
Bộ lọc thứ nhất giữ các cột từ $p$ trở đi, và bộ lọc thứ hai giữ các hàng từ $p$ trở đi (@fig:dbcx-two-filtrations). Chúng là các phức con vì $D$ chỉ đi sang phải và đi lên. Cả hai đều vét cạn.

::: figure fig:dbcx-two-filtrations {fig=a10-dbcx-two-filtrations width=0.95}
Hai bộ lọc của một phức toàn phần. Bên trái, phức con ${}^{I}F^2$ gồm các cột $p \geq 2$, và bên phải, ${}^{II}F^1$ gồm các hàng $q \geq 1$. Các đường chéo màu xám là các số hạng của $\operatorname{Tot}(C)$.
:::

Viết $H_I^{p,q}(C)$ cho đối đồng điều của hàng $q$ tại vị trí $(p, q)$, và $H_{II}^{p,q}(C)$ cho đối đồng điều của cột $p$ tại vị trí này. Cấu xạ $d_I$ tác động trên $H_{II}(C)$, và $d_{II}$ tác động trên $H_I(C)$, vì các hình vuông giao hoán.

::: theorem thm:dbcx-double (Hai dãy phổ của một phức kép) {lean="none: Mathlib không có hai dãy phổ của một phức kép"}
Cho $C$ là một phức kép. Các bộ lọc @eq:dbcx-two-filtrations cho hai **dãy phổ của một phức kép**, với
$$ {}^{I}E_1^{p,q} = H_{II}^{p,q}(C), \qquad {}^{I}E_2^{p,q} = H^p\big(H_{II}^{\bullet,q}(C), d_I\big) , $$ {#eq:dbcx-first}
$$ {}^{II}E_1^{p,q} = H_I^{q,p}(C), \qquad {}^{II}E_2^{p,q} = H^p\big(H_I^{q,\bullet}(C), d_{II}\big) . $$ {#eq:dbcx-second}

1. Nếu mỗi đường chéo $p + q = n$ chỉ có hữu hạn số hạng khác không, cả hai hội tụ đến $H^{p+q}(\operatorname{Tot}(C))$, với các bộ lọc hữu hạn.
2. Nếu có một $q_0$ với $C^{p,q} = 0$ với $q < q_0$, dãy thứ nhất hội tụ đến $H^{p+q}(\operatorname{Tot}^{\oplus}(C))$.
3. Nếu có một $p_0$ với $C^{p,q} = 0$ với $p < p_0$, dãy thứ hai hội tụ đến $H^{p+q}(\operatorname{Tot}^{\oplus}(C))$.
:::

::: proof
*Các trang đầu tiên.* Tầng $p$ của ${}^{I}F$ ở bậc toàn phần $p + q$ là $C^{p,q}$. Phần của $D$ ở lại trong tầng là $(-1)^pd_{II}$. Vậy ${}^{I}E_1^{p,q} = H_{II}^{p,q}(C)$. Cho $x \in C^{p,q}$ với $d_{II}x = 0$. Khi đó $Dx = d_Ix$ nằm trong ${}^{I}F^{p+1}$, và $d_1[x] = [d_Ix]$. Điều này cho @eq:dbcx-first.

*Dãy thứ hai.* Cho $C'$ là phức kép với $C'^{p,q} = C^{q,p}$ và với hai vi phân đổi chỗ cho nhau. Như trong chứng minh của @thm:chcx-acyclic-rows, dấu $(-1)^{pq}$ trên $C^{p,q}$ là một đẳng cấu từ $\operatorname{Tot}(C')$ đến $\operatorname{Tot}(C)$. Nó đưa bộ lọc ${}^{I}F$ của phức thứ nhất đến ${}^{II}F$ của phức thứ hai. Vậy @eq:dbcx-second là @eq:dbcx-first cho $C'$.

*Sự hội tụ.* Với phần 1, cả hai bộ lọc bị chặn, và @thm:dbcx-convergence áp dụng được. Trong phần 2, ta có ${}^{I}F^p\operatorname{Tot}(C)^n = 0$ với $p > n - q_0$, vì $n - i < q_0$ với mọi $i \geq p$. Vậy bộ lọc bị chặn dưới, và @thm:dbcx-bounded-below áp dụng được. Phần 3 là phần 2 cho $C'$.
:::

Trong dãy thứ nhất, $p$ đếm các cột. Trong dãy thứ hai, $p$ đếm các hàng, nên vị trí $(p, q)$ của trang của nó thuộc về vị trí $(q, p)$ của lưới.

Nhiều phức kép đến từ các phức xích, với $C^{-p,-q} = C_{p,q}$. Khi đó chúng ta viết $E^r_{p,q} = E_r^{-p,-q}$, và các trang thứ hai là $E^2_{p,q} \Rightarrow H_{p+q}(\operatorname{Tot}(C))$, với $d^r$ có song bậc $(-r, r - 1)$. Nếu $C_{p,q} = 0$ với $p < 0$ và với $q < 0$, mọi đường chéo là hữu hạn.

## Bậc thang

::: proposition prop:dbcx-staircase (Các vi phân qua một bậc thang) {lean="none: phát biểu dùng hai dãy phổ của một phức kép, mà Mathlib không có"}
Cho $x_0 \in C^{p,q}$ với $d_{II}x_0 = 0$, và cho $r \geq 1$. Lớp của $x_0$ trong ${}^{I}E_1^{p,q}$ sống đến trang $r$ đúng khi có các $x_i \in C^{p+i,\,q-i}$ với $1 \leq i \leq r - 1$ thỏa
$$ d_Ix_{i-1} = (-1)^{p+i-1}\,d_{II}x_i \qquad (1 \leq i \leq r - 1) . $$ {#eq:dbcx-staircase}
Khi đó $d_r[x_0] = [d_Ix_{r-1}]$. Nói riêng, nếu $d_Ix_0 = d_{II}y$, thì $d_2[x_0] = (-1)^p[d_Iy]$.
:::

::: proof
Thành phần của $D(x_0 + x_1 + \cdots)$ trong cột $p + i$ là $d_Ix_{i-1} + (-1)^{p+i}d_{II}x_i$. Vậy @eq:dbcx-staircase nói rằng $D(x_0 + \cdots + x_{r-1})$ không có thành phần nào trong các cột trước $p + r$, và thành phần của nó trong cột $p + r$ là $d_Ix_{r-1}$. Khi đó phần tử này nằm trong $Z_r^{p,q}$, và $D$ của nó đại diện cho $d_r$.

Ngược lại, cho lớp của $x_0$ trong $E_1$ là lớp của một $z \in Z_r^{p,q}$ nào đó. Theo @eq:dbcx-page với $r = 1$, ta có $z = x_0 + f + Dg$ với $f \in {}^{I}F^{p+1}$ và $g \in {}^{I}F^p$. Vậy $D(x_0 + f) = Dz$ nằm trong ${}^{I}F^{p+r}$. Các thành phần của $f$ trong các cột $p + 1, \dots, p + r - 1$ là các $x_i$.

Với $r = 2$, lấy $x_1 = (-1)^py$.
:::

@fig:dbcx-staircase cho thấy $d_2$. Cách chọn $y$ không ảnh hưởng đến lớp trong $E_2$.

::: figure fig:dbcx-staircase {fig=a10-dbcx-staircase width=0.9}
Vi phân $d_2$ trong hai bước. Từ $x_0$, ánh xạ $d_I$ đi sang phải. Kết quả là $d_{II}y$ với một $y$ nào đó trong hàng bên dưới. Khi đó $d_Iy$ đại diện cho $d_2[x_0]$, sai khác dấu $(-1)^p$.
:::

::: example ex:dbcx-nine (Mọi trang của phức mở đầu)
Với phức @eq:dbcx-nine, dãy thứ nhất có ${}^{I}E_1 = {}^{I}E_2$ với một lớp tại mỗi vị trí trong $(0, 0)$, $(0, 1)$, $(0, 2)$ và $(2, 0)$. Với $d_2$, bắt đầu từ $x_0 = x$. Khi đó $d_Ix = u = d_{II}y$, và $d_2[x] = [d_Iy] = [w]$. Với $a$, ta có $d_Ia = v = d_{II}b$ và $d_Ib = 0$, nên $d_2[a] = 0$. Trang ${}^{I}E_3 = {}^{I}E_\infty$ có lớp của $e$ tại $(0, 0)$ và lớp của $a$ tại $(0, 2)$.

Dãy thứ hai có ${}^{II}E_1$ với lớp của $e$ tại $(0, 0)$ và lớp của $b$ tại $(1, 1)$. Các vi phân của nó là $0$, nên ${}^{II}E_1 = {}^{II}E_\infty$. Cả hai giới hạn có số chiều $1$ ở các bậc toàn phần $0$ và $2$, như trong @ex:dbcx-opening.
:::

## Cả hai dãy bằng máy tính

Trên một trường, các số chiều của mọi trang đến từ các hạng. Với một phức có lọc $C$ hữu hạn chiều, cho $\rho_n(p, q)$ là hạng của ánh xạ $F^pC^n \to C^{n+1}/F^qC^{n+1}$ mà $d$ cảm sinh. Khi đó $\dim Z_r^{p,n-p} = \dim F^pC^n - \rho_n(p, p + r)$.

::: proposition prop:dbcx-ranks (Các trang từ các hạng) {lean="none: phát biểu dùng hai dãy phổ của một phức kép, mà Mathlib không có"}
Viết $z_r^p(n) = \dim Z_r^{p,\,n-p}$. Với $r \geq 1$ và $n = p + q$,
$$ \dim E_r^{p,q} = z_r^p(n) - z_{r-1}^{p+1}(n) - z_{r-1}^{p-r+1}(n - 1) + z_r^{p-r+1}(n - 1) . $$ {#eq:dbcx-ranks}
:::

::: proof
Cho $W = Z_{r-1}^{p-r+1}$ ở bậc $n - 1$. Mẫu của @eq:dbcx-page có số chiều $z_{r-1}^{p+1}(n) + \dim dW - \dim(Z_{r-1}^{p+1} \cap dW)$. Các phần tử $w \in W$ với $dw \in F^{p+1}C$ là các phần tử của $Z_r^{p-r+1}$, và $dw$ của chúng nằm trong $Z_{r-1}^{p+1}$. Vậy giao là $dZ_r^{p-r+1}$. Ánh xạ $d$ có cùng hạt nhân trên $W$ và trên $Z_r^{p-r+1}$. Vậy $\dim dW - \dim dZ_r^{p-r+1} = z_{r-1}^{p-r+1}(n - 1) - z_r^{p-r+1}(n - 1)$.
:::

::: algorithm alg:dbcx-two (Cả hai dãy phổ của một phức kép)
Đầu vào: một phức kép với hữu hạn phần tử cơ sở trên một trường có số phần tử là một số nguyên tố. Đầu ra: $\dim {}^{I}E_r^{p,q}$ và $\dim {}^{II}E_r^{p,q}$ với mọi $r \geq 1$.

1. Lập các ma trận của $D$ bằng @alg:chcx-total. Cho mỗi phần tử cơ sở của $C^{p,q}$ tầng $p$ với dãy thứ nhất và tầng $q$ với dãy thứ hai.
2. Số $\rho_n(p, q)$ là hạng của khối của $D$ với các cột của các tầng $\geq p$ và các hàng của các tầng $< q$.
3. Trả về các số @eq:dbcx-ranks, cho đến khi $r$ lớn hơn số các tầng.
:::

```go file=examples/A10/dbcx/pages.go region=page
func (f Filtered) Page(r, p, n int) int {
    return f.z(r, p, n) - f.z(r-1, p+1, n) - f.z(r-1, p-r+1, n-1) + f.z(r, p-r+1, n-1)
}
```

::: algorithm alg:dbcx-staircase (Một bậc thang)
Đầu vào: một phức kép như trước, và $x_0 \in C^{p,q}$ với $d_{II}x_0 = 0$. Đầu ra: số $r$ lớn nhất mà các $x_i$ của @eq:dbcx-staircase tồn tại, các $x_i$ này, và $d_Ix_{r-1}$, hoặc câu trả lời rằng $x_0$ là một thành phần của một đối chu trình.

1. Với $r = 1, 2, \dots$, giải các phương trình @eq:dbcx-staircase cho mọi $x_1, \dots, x_{r-1}$ cùng một lúc.
2. Khi $r$ là số đầu tiên mà $r + 1$ không có nghiệm, trả về nghiệm cho $r$.
3. Nếu cột $p + r$ nằm ngoài phức, trả về đối chu trình.
:::

Ta phải giải cho mọi $x_i$ cùng một lúc. Một $x_1$ sai có thể làm bậc thang dừng lại dù một $x_1$ khác đi tiếp được. Với $r$ lớn nhất, lớp $d_r[x_0]$ khác $0$, vì nếu không, $x_0$ sẽ sống đến trang $r + 1$. Các bài kiểm thử của gói `examples/A10/dbcx` chạy cả hai chương trình trên @eq:dbcx-nine và trên $100$ phức kép ngẫu nhiên trên $\mathbb{F}_3$. Các giới hạn có cùng các số chiều ở mỗi bậc toàn phần, và chúng phù hợp với các hạng của $D$.

::: check chk:dbcx-double
1. Lớp tại vị trí $(3, 1)$ của dãy thứ hai nằm ở đâu trong lưới, và $d_2$ của nó đi đến vị trí nào?
2. Trong @ex:chcx-square với $\mathbb{Q}$ thay cho $\mathbb{Z}$, ${}^{I}E_1$ là gì?
3. Một phức kép chỉ có số hạng khác không với $q \in \{0, 1\}$. Các vi phân nào của dãy thứ nhất có thể khác không?
:::
