---
title: Lời giải
source: content/A3-groups/01-symmetries/solutions.md
source_hash: "a0a22cf5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:grp-symmetries
1. Bốn: phép đồng nhất, phép quay nửa vòng quanh tâm, và các phép phản xạ qua hai trục đi qua trung điểm của các cạnh đối diện. Phép quay một phần tư vòng và các phép phản xạ qua các đường chéo không biến hình chữ nhật thành chính nó.
2. $sr$ đưa đỉnh ở vị trí 1 đến vị trí 4 và đỉnh ở vị trí 2 đến vị trí 3. Đó là phép phản xạ qua trục nằm ngang, tức là $r^3 s$ trong hình.
3. Có. Phép quay nửa vòng quanh tâm của chữ cái biến chữ Z thành chính nó. Chữ Z không có trục phản xạ.
:::

::: answer chk:grp-axioms
1. Có. Bảng có các hàng $1 \cdot 1 = 1$, $1 \cdot (-1) = -1$ và $(-1) \cdot 1 = -1$, $(-1)(-1) = 1$. Phần tử đơn vị là $1$, và mỗi phần tử là nghịch đảo của chính nó.
2. Nghịch đảo: $0$ không có nghịch đảo, vì $0 \cdot x = 0 \neq 1$ với mọi $x$. Tính đóng, tính kết hợp và phần tử đơn vị $1$ đều được thỏa mãn.
3. Nhân với $a^{-1}$ ở bên trái và với $b^{-1}$ ở bên phải: $x = a^{-1} c b^{-1}$. Vì nhóm không nhất thiết là nhóm abel, thứ tự của các thừa số là quan trọng.
:::

::: answer chk:grp-examples
1. $U(12) = \{1, 5, 7, 11\}$. Vì $5^2 = 25$, $7^2 = 49$ và $11^2 = 121$ đều bằng $1$ modulo 12, mỗi phần tử là nghịch đảo của chính nó.
2. Không. Tích của hai ma trận có định thức $2$ có định thức $4$ (@thm:det-product), nên tập này không đóng. Nó cũng không chứa phần tử đơn vị.
3. Cả bốn, vì $1^4 = (-1)^4 = i^4 = (-i)^4 = 1$. Chúng tạo thành một nhóm: tích của hai căn bậc bốn của đơn vị cũng là một căn bậc bốn của đơn vị, $1$ thuộc tập này, và các nghịch đảo là $1, -1, -i, i$.
:::

::: answer chk:grp-dihedral
1. Theo @eq:grp-dihedral-products, $r^3 s \cdot r^2 = r^{3-2} s = rs$.
2. Nghịch đảo của $r^2$ là $r^4$, vì $r^2 r^4 = r^6 = e$. Phần tử $r^2 s$ là một phép phản xạ, nên nó là nghịch đảo của chính nó: $(r^2 s)(r^2 s) = r^0 = e$.
3. $e$ và $r^2$. Một phép quay $r^a$ giao hoán với $s$ chỉ khi $r^a s = s r^a = r^{-a} s$, tức là khi $2a \equiv 0 \pmod 4$. Một phép phản xạ $r^a s$ không giao hoán với $r$, vì $r \cdot r^a s = r^{a+1} s$ và $r^a s \cdot r = r^{a-1} s$.
:::

::: answer chk:grp-permutations
1. Từ phải sang trái: $1 \mapsto 1 \mapsto 2$, $2 \mapsto 2 \mapsto 3$, $3 \mapsto 4 \mapsto 4$, $4 \mapsto 3 \mapsto 1$. Vậy $(1\ 2\ 3)(3\ 4) = (1\ 2\ 3\ 4)$.
2. Đảo ngược mỗi chu trình: $(1\ 5\ 3)(2\ 4)$.
3. Chương trình thực hiện $(1\ 2)$ trước và $(2\ 3)$ sau, tức là tích $(2\ 3)(1\ 2)$ của ta. Nó biến $1 \mapsto 2 \mapsto 3$, $3 \mapsto 3 \mapsto 2$ và $2 \mapsto 1 \mapsto 1$, nên nó là $(1\ 3\ 2)$.
:::

::: answer chk:grp-order
1. $3$ có cấp $10/\gcd(10, 3) = 10$, và $4$ có cấp $10/\gcd(10, 4) = 5$.
2. $\operatorname{lcm}(4, 2) = 4$.
3. $g^4$ có cấp $10/\gcd(10, 4) = 5$, và $g^5$ có cấp $10/\gcd(10, 5) = 2$.
:::

::: answer chk:grp-isomorphic
1. $0 \mapsto e$ và $1 \mapsto s$. Quy tắc $1 + 1 = 0$ chuyển thành $s s = e$.
2. Có. Các lũy thừa của $3$ modulo 7 là $3, 2, 6, 4, 5, 1$, nên $3$ có cấp 6. Ánh xạ $k \mapsto 3^k \bmod 7$ là một đẳng cấu từ $\mathbb{Z}/6$ đến $U(7)$.
3. Cả hai câu đều là không. $\mathbb{Z}/8$ và $U(15)$ là nhóm abel, còn $D_4$ thì không (@prop:grp-isomorphism-invariants).
:::

## Bài tập

::: solution exr:grp-fill-tables
1. Hàng của $a$ là dãy $a, a + 1, a + 2$ modulo 3. Các nghịch đảo là $0 \mapsto 0$, $1 \mapsto 2$, $2 \mapsto 1$.
2. Các tích là $3 \cdot 3 = 9$, $3 \cdot 7 = 1$, $3 \cdot 9 = 7$, $7 \cdot 7 = 9$, $7 \cdot 9 = 3$, $9 \cdot 9 = 1$ modulo 10, và $1$ nhân với bất kỳ phần tử nào cũng bằng chính phần tử đó. Các nghịch đảo là $1 \mapsto 1$, $3 \mapsto 7$, $7 \mapsto 3$, $9 \mapsto 9$.
3. Các tích là $i^2 = (-i)^2 = -1$, $i(-i) = 1$, $(-1)^2 = 1$, $(-1)i = -i$ và $(-1)(-i) = i$. Các nghịch đảo là $1 \mapsto 1$, $-1 \mapsto -1$, $i \mapsto -i$, $-i \mapsto i$.
:::

::: solution exr:grp-test-axioms
1. Không phải là nhóm: phép trừ không có tính kết hợp, vì $(1 - 2) - 3 = -4$ và $1 - (2 - 3) = 2$.
2. Là một nhóm, với phần tử đơn vị $1$ và nghịch đảo $1/x$.
3. Không phải là nhóm: $1 + 1 = 2$ không lẻ, nên tập này không đóng.
4. Không phải là nhóm: $0$ và $2$ không có nghịch đảo, vì $0 \cdot x$ và $2 \cdot x$ là chẵn modulo 4.
5. Là một nhóm. Chú ý rằng $a * b = (1 + a)(1 + b) - 1$. Nếu $a \neq -1$ và $b \neq -1$ thì $(1 + a)(1 + b) \neq 0$, nên tập này đóng. Ánh xạ $a \mapsto 1 + a$ biến $*$ thành phép nhân các số thực khác không, nên $*$ có tính kết hợp, $0$ là phần tử đơn vị, và nghịch đảo của $a$ là $1/(1 + a) - 1 = -a/(1 + a)$.
:::

::: solution exr:grp-orders-small
1. Theo @prop:grp-order-of-power, $k$ có cấp $8/\gcd(8, k)$: $0$ có cấp 1, $4$ có cấp 2, $2$ và $6$ có cấp 4, và $1, 3, 5, 7$ có cấp 8.
2. $1$ có cấp 1 và $9$ có cấp 2. Các lũy thừa của $3$ là $3, 9, 7, 1$, và các lũy thừa của $7$ là $7, 9, 3, 1$, nên cả hai đều có cấp 4. Các lũy thừa của $3$ cho toàn bộ $U(10)$.
:::

::: solution exr:grp-permutation-products
$\sigma\tau = (1\ 2\ 4\ 3)$: $1 \mapsto 1 \mapsto 2$, $2 \mapsto 4 \mapsto 4$, $4 \mapsto 2 \mapsto 3$, $3 \mapsto 3 \mapsto 1$. Tương tự, $\tau\sigma = (1\ 4\ 2\ 3)$, nên $\sigma\tau \neq \tau\sigma$. Tiếp theo, $\sigma^{-1} = (1\ 3\ 2)$ và $(\sigma\tau)^{-1} = (1\ 3\ 4\ 2)$. Cuối cùng, $\tau^{-1}\sigma^{-1} = (2\ 4)(1\ 3\ 2)$ biến $1 \mapsto 3 \mapsto 3$, $3 \mapsto 2 \mapsto 4$, $4 \mapsto 4 \mapsto 2$ và $2 \mapsto 1 \mapsto 1$, tức là $(1\ 3\ 4\ 2)$.
:::

::: solution exr:grp-roots-of-unity
1. $\zeta^0 = 1$, $\zeta = \tfrac12 + \tfrac{\sqrt3}{2} i$, $\zeta^2 = -\tfrac12 + \tfrac{\sqrt3}{2} i$, $\zeta^3 = -1$, $\zeta^4 = -\tfrac12 - \tfrac{\sqrt3}{2} i$, $\zeta^5 = \tfrac12 - \tfrac{\sqrt3}{2} i$.
2. $\zeta$ có cấp 6, nên $\zeta^k$ có cấp $6/\gcd(6, k)$: $\zeta$ và $\zeta^5$ có cấp 6, $\zeta^2$ và $\zeta^4$ có cấp 3, $\zeta^3$ có cấp 2, và $1$ có cấp 1.
3. Các tích là $\zeta^2 \zeta^2 = \zeta^4$, $\zeta^2 \zeta^4 = \zeta^6 = 1$ và $\zeta^4 \zeta^4 = \zeta^8 = \zeta^2$, nên tập này đóng. Nó chứa $1$, và $\zeta^2$ và $\zeta^4$ là nghịch đảo của nhau. Tính kết hợp được thỏa mãn trong $\mathbb{C}$.
:::

::: solution exr:grp-table-d4
Ô ở hàng của $x$ và cột của $y$ là $xy$.

| | $e$ | $r$ | $r^2$ | $r^3$ | $s$ | $rs$ | $r^2 s$ | $r^3 s$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $e$ | $e$ | $r$ | $r^2$ | $r^3$ | $s$ | $rs$ | $r^2 s$ | $r^3 s$ |
| $r$ | $r$ | $r^2$ | $r^3$ | $e$ | $rs$ | $r^2 s$ | $r^3 s$ | $s$ |
| $r^2$ | $r^2$ | $r^3$ | $e$ | $r$ | $r^2 s$ | $r^3 s$ | $s$ | $rs$ |
| $r^3$ | $r^3$ | $e$ | $r$ | $r^2$ | $r^3 s$ | $s$ | $rs$ | $r^2 s$ |
| $s$ | $s$ | $r^3 s$ | $r^2 s$ | $rs$ | $e$ | $r^3$ | $r^2$ | $r$ |
| $rs$ | $rs$ | $s$ | $r^3 s$ | $r^2 s$ | $r$ | $e$ | $r^3$ | $r^2$ |
| $r^2 s$ | $r^2 s$ | $rs$ | $s$ | $r^3 s$ | $r^2$ | $r$ | $e$ | $r^3$ |
| $r^3 s$ | $r^3 s$ | $r^2 s$ | $rs$ | $s$ | $r^3$ | $r^2$ | $r$ | $e$ |

Phần tử đơn vị có cấp 1, $r$ và $r^3$ có cấp 4, còn $r^2$ và bốn phép phản xạ có cấp 2.
:::

::: solution exr:grp-order-of-power
1. Theo @prop:grp-order-of-power: $g^4$ có cấp $18/2 = 9$, $g^6$ có cấp $18/6 = 3$, $g^9$ có cấp $18/9 = 2$, và $g^{10}$ có cấp $18/2 = 9$.
2. $(g^{-1})^n = (g^n)^{-1}$ theo @prop:grp-exponent-laws, và lũy thừa này bằng $e$ khi và chỉ khi $g^n = e$. Vậy những số mũ $n$ dùng được cho $g$ và cho $g^{-1}$ là như nhau, và số nhỏ nhất trong chúng cũng như nhau.
3. $(hgh^{-1})^n = h g^n h^{-1}$, vì các thừa số bên trong $h^{-1} h$ triệt tiêu. Và $h g^n h^{-1} = e$ khi và chỉ khi $g^n = h^{-1} e h = e$.
:::

::: solution exr:grp-exponent-two
Mỗi phần tử là nghịch đảo của chính nó, nên $ab = (ab)^{-1} = b^{-1} a^{-1} = ba$ theo @prop:grp-inverse-of-product. Nhóm bốn Klein $V_4$ là một ví dụ.
:::

::: solution exr:grp-square-of-product
Nếu $G$ là nhóm abel thì $(ab)^2 = abab = aabb = a^2 b^2$. Ngược lại, nếu $abab = aabb$, hãy giản ước $a$ ở bên trái và $b$ ở bên phải (@prop:grp-cancellation). Ta được $ba = ab$.
:::

::: solution exr:grp-units-isomorphic
1. $3$ có cấp 4 trong $U(10)$ (@exr:grp-orders-small). Vậy $k \mapsto 3^k \bmod 10$ là một song ánh từ $\mathbb{Z}/4$ đến $U(10)$, và $3^{a+b} = 3^a 3^b$.
2. Trong cả hai nhóm, mỗi phần tử khác $1$ có cấp 2, và tích của hai phần tử khác nhau, đều khác $1$, là phần tử thứ ba. Vậy mọi song ánh biến $1$ thành $1$ đều là một đẳng cấu, chẳng hạn $1 \mapsto 1$, $3 \mapsto 5$, $5 \mapsto 7$, $7 \mapsto 11$. Kiểm tra một tích: $3 \cdot 5 = 15 = 7$ modulo 8, và $5 \cdot 7 = 35 = 11$ modulo 12.
3. $\mathbb{Z}/8$ có một phần tử cấp 8. Trong $U(16)$, các phần tử $7, 9, 15$ có cấp 2, và $3, 5, 11, 13$ có cấp 4: chẳng hạn $3^2 = 9$ và $3^4 = 81 = 1$. Vậy $U(16)$ không có phần tử cấp 8 (@prop:grp-isomorphism-invariants).
:::

::: solution exr:grp-dihedral-reflections
1. Theo @eq:grp-dihedral-products, $(r^k s)(r^k s) = r^{k-k} = e$, và $r^k s \neq e$.
2. Đây là quy tắc cuối cùng của @eq:grp-dihedral-products. Nó suy ra từ $s r^b s = r^{-b}$, và đẳng thức này có được bằng cách áp dụng $srs = r^{-1}$ đúng $b$ lần.
3. $(rs)s = r$, nên $r$ là một tích của hai phép phản xạ đó. Khi đó mỗi $r^k$ và mỗi $r^k s$ cũng vậy.
:::

::: solution exr:grp-closure-compute
1. Chương trình tìm được 24 phần tử, tức là toàn bộ $S_4$. Có 1 phần tử cấp 1, 9 phần tử cấp 2, 8 phần tử cấp 3 và 6 phần tử cấp 4.
2. Nó tìm được 8 phần tử: 1 phần tử cấp 1, 5 phần tử cấp 2 và 2 phần tử cấp 4. Hoán vị $(1\ 3)$ là phép phản xạ của hình vuông qua đường chéo đi qua các vị trí 2 và 4, nên nhóm này là $D_4$.
3. Nó tìm được 12 phần tử: 1 phần tử cấp 1, 3 phần tử cấp 2 và 8 phần tử cấp 3. Chương 2 sẽ gặp lại nhóm này dưới dạng nhóm các phép quay của một tứ diện.

Một chương trình ngắn bằng Go:

```text
r := perm.MustParse("(1 2 3 4)", 4)
t := perm.MustParse("(1 2)", 4)
g := cayley.Closure(perm.Identity(4), []perm.Perm{r, t}, perm.Mul, perm.Perm.Key)
fmt.Println(g.Order(), g.OrderProfile())
```
:::

::: solution exr:grp-cancellation-group
1. Cố định $a$ thuộc $G$. Ánh xạ $x \mapsto xa$ là đơn ánh theo luật giản ước bên phải, nên nó là toàn ánh, vì $G$ hữu hạn. Tương tự, $x \mapsto ax$ là toàn ánh. Chọn $e$ sao cho $ae = a$. Với mọi $b$, viết $b = ya$; khi đó $be = yae = ya = b$, nên $e$ là một phần tử đơn vị bên phải. Khi đó $ee = e$, và $b(eb) = (be)b = bb$, nên $eb = b$ theo luật giản ước bên trái. Về nghịch đảo, chọn $c$ sao cho $bc = e$. Khi đó $(cb)c = c(bc) = c = ec$, và luật giản ước bên phải cho $cb = e$.
2. Các số nguyên dương với phép cộng có tính kết hợp và thỏa mãn cả hai luật giản ước, nhưng không có phần tử đơn vị. Các số nguyên $n \geq 0$ có phần tử đơn vị $0$, nhưng $1$ không có nghịch đảo.
:::

::: solution exr:grp-cube-rotations
1. Một phép quay có thể đưa một mặt cho trước đến vị trí của bất kỳ mặt nào trong sáu mặt, rồi quay nó quanh trục của mặt đó theo bốn cách. Cả $6 \cdot 4 = 24$ vị trí này đều khác nhau, và mỗi vị trí đến từ một phép quay.
2. Mặt: 3 trục, mỗi trục có các phép quay một góc $90$ và $270$ độ (6 phép quay cấp 4) và một góc $180$ độ (3 phép quay cấp 2). Đỉnh: 4 trục, mỗi trục có các phép quay một góc $120$ và $240$ độ (8 phép quay cấp 3). Cạnh: 6 trục, mỗi trục có một phép quay một góc $180$ độ (6 phép quay cấp 2). Tính cả phép đồng nhất, ta có $1 + 6 + 3 + 8 + 6 = 24$.
3. Hình lập phương có 1, 9, 8 và 6 phần tử với cấp lần lượt là 1, 2, 3 và 4, giống như các số của $S_4$. Các bất biến của @prop:grp-isomorphism-invariants trùng nhau. Điều này không chứng minh rằng hai nhóm đẳng cấu. Thực ra chúng đẳng cấu: mỗi phép quay hoán vị bốn đường chéo lớn của hình lập phương, và ánh xạ này là một đẳng cấu, điều mà ta không chứng minh ở đây.
:::

::: solution exr:grp-bracketings
1. Trong một cách đặt dấu ngoặc của $a_1 a_2 \cdots a_n$, phép nhân cuối cùng chia các thừa số thành $a_1 \cdots a_k$ và $a_{k+1} \cdots a_n$ với một $k$ nào đó thỏa mãn $1 \leq k \leq n - 1$. Hai phần này có thể được đặt dấu ngoặc lần lượt theo $b_k$ và $b_{n-k}$ cách, một cách độc lập.
2. $b_3 = 2$ và $b_4 = 5$, nên $b_5 = 5 + 2 + 2 + 5 = 14$ và $b_6 = 14 + 5 + 4 + 5 + 14 = 42$. Đây là các số Catalan.
:::

::: solution exr:grp-gl2-f2
1. Cột thứ nhất có thể là bất kỳ vectơ nào trong ba vectơ khác không. Cột thứ hai không được là bội của cột thứ nhất, nên nó là một trong $4 - 2 = 2$ vectơ nằm ngoài $\{0, \text{cột thứ nhất}\}$. Như vậy có $3 \cdot 2 = 6$ ma trận khả nghịch. Chúng là
$$ \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}, \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}, \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}, \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}, \begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}, \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix} . $$
2. Một ma trận khả nghịch $A$ biến các vectơ khác không thành các vectơ khác không một cách đơn ánh, nên nó hoán vị ba vectơ khác không. Gọi hoán vị này là $\varphi(A)$. Vì $(AB)v = A(Bv)$, ta có $\varphi(AB) = \varphi(A)\varphi(B)$. Nếu $\varphi(A)$ là hoán vị đồng nhất thì $A$ giữ cố định $(1, 0)$ và $(0, 1)$, nên $A = I$. Do đó $\varphi$ là đơn ánh. Cả hai nhóm đều có sáu phần tử, nên $\varphi$ là một song ánh và là một đẳng cấu.
:::

::: solution exr:grp-cayley-1854
1. Giả sử $g$ có cấp 3, và gọi $h$ là phần tử thứ tư. Khi đó $gh$ không phải là $e$, $g$, $g^2$ hay $h$: các trường hợp này sẽ cho $h = g^2$, $h = e$, $h = g$ hoặc $g = e$. Điều đó là không thể. Vậy mỗi phần tử khác $e$ có cấp 2 hoặc 4. Nếu có một phần tử cấp 4 thì các lũy thừa của nó lấp đầy $G$ và $G \cong \mathbb{Z}/4$. Nếu không thì $g^2 = e$ với mọi $g$. Khi đó với hai phần tử $a \neq b$ khác $e$, $ab$ không phải là $e$, $a$ hay $b$, nên nó là phần tử thứ ba. Đây là bảng của $V_4$.
2. Nếu $g$ có cấp 5 và $h$ là phần tử thứ sáu thì $gh$ là $h$ hoặc là một lũy thừa của $g$, và cả hai đều không thể xảy ra. Nếu $g$ có cấp 4, với hai phần tử còn lại là $h$ và $k$, thì $gh = k$ và $g^2 h$ không phải là một lũy thừa của $g$, không phải $h$ và không phải $k = gh$. Vậy các cấp là 1, 2, 3 hoặc 6. Nếu mọi phần tử khác $e$ đều có cấp 2 thì $G$ sẽ là nhóm abel theo @exr:grp-exponent-two. Với $a \neq b$ khác $e$, tập $\{e, a, b, ab\}$ sẽ đóng, và với $c$ nằm ngoài nó, $\{c, ca, cb, cab\}$ sẽ cho thêm bốn phần tử. Như vậy có 8 phần tử, quá nhiều.
3. Nếu $G$ có một phần tử cấp 6 thì $G \cong \mathbb{Z}/6$. Nếu không, lấy $a$ có cấp 3 và $b \notin \{e, a, a^2\}$. Theo luật giản ước, $b$, $ab$ và $a^2 b$ đôi một khác nhau và không phải là lũy thừa của $a$, nên chúng là ba phần tử còn lại. Bây giờ $b^2$ không phải là $b$, $ab$ hay $a^2 b$, vì nếu không thì $b$ sẽ là một lũy thừa của $a$. Nếu $b^2 = a$ hoặc $b^2 = a^2$ thì $b$ có cấp 6. Vậy $b^2 = e$. Tương tự, $ba$ là $ab$ hoặc $a^2 b$. Nếu $ba = ab$ thì $ab$ có cấp 6. Nếu $ba = a^2 b$ thì bảng là bảng của $S_3$ với $a = (1\ 2\ 3)$ và $b = (1\ 2)$, vì $(1\ 2)(1\ 2\ 3) = (1\ 3\ 2)(1\ 2)$. Cayley liệt kê hai bảng cấp 6 trong [@cayley1854].
:::
