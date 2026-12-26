---
title: Nhóm số và nhóm ma trận
source: content/A3-groups/01-symmetries/03-grp-examples.md
source_hash: "9dde050a"
translator: agent
reviewed_by: ""
---

Nhóm đã được tìm thấy ở nhiều nơi trước khi chúng có tên: trong các số, trong các số dư, trong các ma trận. Mục này tập hợp các ví dụ mà phần còn lại của cuốn sách dùng đi dùng lại. Với mỗi ví dụ, ta kiểm tra tính đóng, tính kết hợp, phần tử đơn vị và nghịch đảo.

## Các số với phép cộng và phép nhân

Các số nguyên $\mathbb{Z}$, các số hữu tỉ $\mathbb{Q}$, các số thực $\mathbb{R}$ và các số phức $\mathbb{C}$ là các nhóm abel với phép cộng. Phần tử đơn vị là $0$ và nghịch đảo của $a$ là $-a$. Tính kết hợp và tính giao hoán là các quy tắc của số học. Các nhóm này là vô hạn.

Với phép nhân, $0$ không có nghịch đảo. Hãy bỏ nó đi. Các số hữu tỉ khác không $\mathbb{Q}^\times$, các số thực khác không $\mathbb{R}^\times$ và các số phức khác không $\mathbb{C}^\times$ là các nhóm abel với phép nhân, với phần tử đơn vị $1$ và nghịch đảo $1/a$. Tích của hai số khác không là khác không, nên tính đóng đúng. Các số thực dương $\mathbb{R}_{>0}$ cũng tạo thành một nhóm với phép nhân, và tập $\{1, -1\}$ cũng vậy. Các số nguyên khác không thì không: $2$ không có nghịch đảo trong số chúng.

## Các số nguyên modulo n

Cho $n \geq 1$. F1 đã xây dựng tập $\mathbb{Z}_n$ các lớp đồng dư $[0], [1], \dots, [n - 1]$ của các số nguyên modulo $n$ (@def:residue-class), và đã chỉ ra rằng các quy tắc
$$ [a] + [b] = [a + b], \qquad [a] \cdot [b] = [ab] $$
không phụ thuộc vào các phần tử đại diện (@ex:rel-addition-mod-n). Trong cuốn sách này ta viết $\mathbb{Z}/n$ cho tập này. Ta thường bỏ dấu ngoặc và viết lớp $[a]$ là số $a$ trong $\{0, 1, \dots, n - 1\}$.

::: example ex:grp-integers-mod-n (Nhóm Z/n)
Các lớp modulo $n$ tạo thành một nhóm abel cấp $n$ với phép cộng. Tính kết hợp và tính giao hoán đúng vì chúng đúng cho các phần tử đại diện: $([a] + [b]) + [c] = [(a + b) + c] = [a + (b + c)] = [a] + ([b] + [c])$. Phần tử đơn vị là $[0]$, và nghịch đảo của $[a]$ là $[-a] = [n - a]$. Tổng của hai lớp là số dư của tổng khi chia cho $n$.
:::

Trên mặt đồng hồ, các giờ tạo thành $\mathbb{Z}/12$: tám giờ sau 7 giờ là 3 giờ, vì $7 + 8 = 15 = 12 + 3$. @fig:grp-clock vẽ tổng này. Nhóm $\mathbb{Z}/12$ là nhóm của mười hai phép quay kim đồng hồ giữ nó trên một vạch giờ. Các phép quay của tam giác trong @sec:grp-symmetries hành xử giống $\mathbb{Z}/3$ theo cùng cách đó.

::: figure fig:grp-clock {fig=a3-grp-clock width=0.4}
Nhóm $\mathbb{Z}/12$ dưới dạng một mặt đồng hồ. Để cộng 8 vào 7, hãy đi tám bước theo chiều kim đồng hồ từ 7: cung kết thúc ở 3, nên $7 + 8 = 3$ trong $\mathbb{Z}/12$.
:::

Với phép nhân, $\mathbb{Z}/n$ không phải là một nhóm khi $n \geq 2$: lớp $[0]$ không có nghịch đảo, vì $[0][b] = [0] \neq [1]$. Các lớp khác cũng có thể không có nghịch đảo. Trong $\mathbb{Z}/6$ lớp $[2]$ không có nghịch đảo, vì $2b$ là số chẵn và không bao giờ lớn hơn một bội của $6$ đúng $1$ đơn vị. F1 đã tìm ra những lớp nào có nghịch đảo: các lớp của những số nguyên tố cùng nhau với $n$ (@prop:inverse-mod-n).

::: definition def:grp-units-mod-n (Nhóm các phần tử khả nghịch modulo n)
Cho $n \geq 2$. **Nhóm các phần tử khả nghịch** modulo $n$ là tập
$$ U(n) = \{ [a] \in \mathbb{Z}/n : \gcd(a, n) = 1 \} $$
với tích $[a][b] = [ab]$. Các phần tử của nó là các [phần tử khả nghịch]{.idx} modulo $n$.
:::

::: lean def:grp-units-mod-n
:::

Điều kiện $\gcd(a, n) = 1$ không phụ thuộc vào phần tử đại diện $a$ của lớp. Thật vậy, nếu $a' = a + kn$ thì một ước chung của $a'$ và $n$ chia hết $a$, và điều ngược lại cũng đúng.

::: proposition prop:grp-units-group (Các phần tử khả nghịch tạo thành một nhóm)
Với $n \geq 2$, $U(n)$ là một nhóm abel cấp $\varphi(n)$, trong đó $\varphi$ là hàm phi Euler.
:::

::: proof
Theo @prop:inverse-mod-n, $U(n)$ là tập các lớp $[a]$ có nghịch đảo modulo $n$: một lớp $[x]$ với $[a][x] = [1]$. Tính đóng: nếu $[a]$ và $[b]$ có các nghịch đảo $[x]$ và $[y]$ thì $[ab][yx] = [a(by)x] = [ax] = [1]$, nên $[ab]$ có nghịch đảo và nằm trong $U(n)$. Tính kết hợp và tính giao hoán đúng vì chúng đúng cho các phần tử đại diện. Lớp $[1]$ nằm trong $U(n)$ và là phần tử đơn vị. Nghịch đảo $[x]$ của $[a]$ có nghịch đảo $[a]$, nên $[x]$ nằm trong $U(n)$. Cuối cùng, các lớp trong $U(n)$ là các lớp của những số $k$ với $1 \leq k \leq n$ và $\gcd(k, n) = 1$. Vì $n \geq 2$, bản thân số $n$ không nguyên tố cùng nhau với $n$, nên các số $k$ này phân biệt modulo $n$, và có $\varphi(n)$ số như vậy (@def:euler-phi).
:::

::: lean prop:grp-units-group
:::

Chẳng hạn $U(10) = \{1, 3, 7, 9\}$, có cấp $\varphi(10) = 4$, và $3 \cdot 7 = 21 = 1$, nên $3$ và $7$ là nghịch đảo của nhau. Với một số nguyên tố $p$, mọi lớp khác không đều khả nghịch, và $U(p)$ có cấp $p - 1$. @fig:grp-units-table cho thấy bảng của $U(15)$, có cấp $\varphi(15) = 8$.

::: figure fig:grp-units-table {fig=a3-grp-units-table width=0.6}
Bảng của $U(15)$. Phần tử ở hàng $a$ và cột $b$ là $ab$ modulo 15. Mỗi hàng và mỗi cột chứa mỗi phần tử khả nghịch đúng một lần. Số $1$ được khoanh tròn ở hàng $a$ nằm trong cột của $a^{-1}$; chẳng hạn $2 \cdot 8 = 16 = 1$. Các màu cho biết cấp của phần tử, được định nghĩa trong @sec:grp-order: xám cho $1$, xanh lam cho $2$, cam cho $4$.
:::

## Ma trận

A1 đã nhân các ma trận và tìm nghịch đảo của chúng. Các ma trận khả nghịch cùng một cỡ tạo thành nhóm được dùng nhiều nhất bên ngoài lý thuyết số.

::: definition def:grp-general-linear (Nhóm tuyến tính tổng quát)
Cho $F$ là một trường và $n \geq 1$. **Nhóm tuyến tính tổng quát** $\mathrm{GL}_n(F)$ là tập các ma trận khả nghịch cỡ $n \times n$ với các phần tử trong $F$, với tích ma trận.
:::

::: lean def:grp-general-linear
:::

Tích của hai ma trận khả nghịch là khả nghịch, với $(AB)^{-1} = B^{-1}A^{-1}$ (@prop:inverse-product). Tích ma trận có tính kết hợp (@prop:product-rules). Ma trận đơn vị $I_n$ là phần tử đơn vị của nhóm, và ma trận nghịch đảo $A^{-1}$ là nghịch đảo. Vậy $\mathrm{GL}_n(F)$ là một nhóm. Với $n = 1$ nó là $F^\times$, các phần tử khác không của $F$ với phép nhân. Với $n \geq 2$ nó không abel. Chẳng hạn, trên mọi trường,
$$ \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix} = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}, \qquad \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix} \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix} . $$

Một ma trận là khả nghịch khi và chỉ khi định thức của nó khác không (@thm:det-invertible). Định thức của một tích là tích các định thức (@thm:det-product). Vậy các ma trận có định thức $1$ đóng với phép nhân và phép lấy nghịch đảo, và chúng cũng tạo thành một nhóm, [nhóm tuyến tính đặc biệt]{.idx} $\mathrm{SL}_n(F)$. Các ma trận thực trực giao cỡ $n \times n$ tạo thành [nhóm trực giao]{.idx} $\mathrm{O}(n)$: theo @prop:orth-matrix-group, tích và nghịch đảo của các ma trận trực giao là trực giao. Trong mặt phẳng, $\mathrm{O}(2)$ gồm các phép quay quanh gốc tọa độ và các phép phản xạ qua các đường thẳng đi qua gốc tọa độ (@prop:orth-two-by-two). Chúng giữ khoảng cách, và @sec:grp-dihedral tìm ra các phép đối xứng của một đa giác đều trong số chúng.

Trên trường $\mathbb{F}_2$ có hai phần tử, $\mathrm{GL}_2(\mathbb{F}_2)$ là hữu hạn. Một ma trận cỡ $2 \times 2$ trên $\mathbb{F}_2$ là khả nghịch khi các cột của nó khác không và khác nhau. Có $3$ lựa chọn cho cột thứ nhất và $2$ cho cột thứ hai, nên $|\mathrm{GL}_2(\mathbb{F}_2)| = 6$. @exr:grp-gl2-f2 chỉ ra rằng nhóm này có cùng bảng với các phép đối xứng của một tam giác.

## Nhóm đường tròn

Các số phức có môđun $1$ nằm trên đường tròn đơn vị. Vì $|zw| = |z||w|$, tích của hai số như vậy có môđun $1$, và $1/z = \bar z$ cũng vậy. Do đó chúng tạo thành một nhóm abel với phép nhân, [nhóm đường tròn]{.idx}
$$ \mathbb{T} = \{ z \in \mathbb{C} : |z| = 1 \} . $$
Viết $z = \cos\theta + i \sin\theta$. Khi đó phép nhân với $z$ quay mặt phẳng một góc $\theta$, và nhân hai số như vậy thì cộng các góc của chúng. Vậy $\mathbb{T}$ là nhóm các phép quay của mặt phẳng quanh gốc tọa độ.

Bên trong $\mathbb{T}$ là các căn của đơn vị của tập sách đi kèm. Các căn bậc $n$ của đơn vị, tức các nghiệm của $z^n = 1$, là các số $\zeta^k$ với $k = 0, 1, \dots, n - 1$, trong đó $\zeta = \cos(2\pi/n) + i \sin(2\pi/n)$. Tích của hai căn bậc $n$ của đơn vị là một căn như vậy, và nghịch đảo cũng vậy, nên chúng tạo thành một nhóm cấp $n$ (@fig:grp-roots-of-unity). Phép nhân với $\zeta$ quay mặt phẳng một góc $360/n$ độ và ánh xạ đa giác đều $n$ cạnh có các đỉnh $\zeta^k$ lên chính nó.

::: figure fig:grp-roots-of-unity {fig=a3-grp-roots-of-unity width=0.45}
Các căn bậc sáu của đơn vị $1, \zeta, \dots, \zeta^5$ với $\zeta = \cos 60^\circ + i \sin 60^\circ$. Chúng là các đỉnh của một lục giác đều. Phép nhân với $\zeta$ quay mỗi căn tới căn kế tiếp (các mũi tên), và $\zeta^6 = 1$.
:::

## Nhóm bốn Klein

Một hình chữ nhật không phải là hình vuông có bốn phép đối xứng: phép đồng nhất $e$, phép quay $h$ một góc $180$ độ, phép phản xạ $a$ qua trục nằm ngang và phép phản xạ $b$ qua trục thẳng đứng. Bảng của nó là:

| | $e$ | $a$ | $b$ | $h$ |
| --- | --- | --- | --- | --- |
| $e$ | $e$ | $a$ | $b$ | $h$ |
| $a$ | $a$ | $e$ | $h$ | $b$ |
| $b$ | $b$ | $h$ | $e$ | $a$ |
| $h$ | $h$ | $b$ | $a$ | $e$ |

Mỗi phần tử là nghịch đảo của chính nó, và tích của hai phần tử khác nhau khác $e$ là phần tử thứ ba. Phản xạ qua cả hai trục, theo thứ tự nào cũng được, quay hình chữ nhật một góc $180$ độ.

::: definition def:grp-klein-four (Nhóm bốn Klein)
**Nhóm bốn Klein** $V_4$ là nhóm $\{e, a, b, c\}$ cấp 4 trong đó $a^2 = b^2 = c^2 = e$ và tích của hai phần tử bất kỳ trong $a$, $b$, $c$ là phần tử thứ ba.
:::

::: lean def:grp-klein-four
:::

Bảng ở trên là bảng của $V_4$, với $c = h$. Một bản sao khác là $U(8) = \{1, 3, 5, 7\}$: ở đây $3^2 = 9 = 1$, $5^2 = 25 = 1$, $7^2 = 49 = 1$, và $3 \cdot 5 = 15 = 7$. Một bản sao thứ ba là tập các ma trận đường chéo cỡ $2 \times 2$ với các phần tử $\pm 1$. Nhóm cấp 4 trong đó một phần tử duy nhất sinh ra mọi phần tử khác, như $\mathbb{Z}/4$, có một bảng khác, và @sec:grp-isomorphic làm cho sự khác biệt này trở nên chính xác.

::: check chk:grp-examples
1. Hãy liệt kê các phần tử của $U(12)$, và tìm nghịch đảo của mỗi phần tử.
2. Tập các ma trận thực cỡ $2 \times 2$ có định thức $2$ có phải là một nhóm với phép nhân ma trận không?
3. Những số nào trong $1$, $-1$, $i$, $-i$ là căn bậc bốn của đơn vị? Chúng có tạo thành một nhóm với phép nhân không?
:::
