---
title: "Trở lại các phương trình"
source: content/T2-algebraic-number-theory/06-class-group/05-fcls-equations.md
source_hash: "2f82d414"
translator: agent
reviewed_by: ""
---


Chương 3 kết thúc với các phương trình $y^2 + 5 = x^3$ và $y^2 + 26 = x^3$ (@sec:idfn-equations). Số lớp quyết định các iđêan nói được gì về chúng. Giờ ta đã biết số lớp của nhiều trường, ta xử lý cả một họ cùng một lúc. Trong mục này, ta viết phương trình dưới dạng
$$ x^2 + d = y^3 , $$
như hầu hết các sách. Vậy ở đây biến $y$ được nâng lên lũy thừa bậc ba, còn trong Chương 3 thì là $x$.

## Định lý

::: theorem thm:fcls-cubes (Phương trình $x^2 + d = y^3$) {lean="none: phương trình x bình phương cộng d bằng y lập phương cần sự phân tích iđêan trong một trường bậc hai ảo có số lớp nguyên tố cùng nhau với 3 và một phép xét trường hợp, mà Mathlib không có"}
Cho $d > 1$ không có ước chính phương với $d \not\equiv 3 \pmod 4$, và cho $3 \nmid h_K$ với $K = \mathbb{Q}(\sqrt{-d})$. Khi đó phương trình $x^2 + d = y^3$ có một nghiệm nguyên khi và chỉ khi $d = 3a^2 + 1$ hoặc $d = 3a^2 - 1$ với một số nguyên dương $a$. Trong trường hợp này có đúng hai nghiệm,
$$ x = \pm a(a^2 - 3d), \qquad y = a^2 + d . $$ {#eq:fcls-cubes-solution}
:::

::: proof
Vì $-d \equiv 2$ hoặc $3 \pmod 4$, ta có $\mathcal{O}_K = \mathbb{Z}[\sqrt{-d}]$ (@ex:nfld-quadratic). Cho $x^2 + d = y^3$, và đặt $\delta = x + \sqrt{-d}$ và $\delta' = x - \sqrt{-d}$. Vậy $\delta\delta' = y^3$.

*Số $y$ là số lẻ.* Nếu $y$ chẵn, thì $x^2 \equiv -d \equiv 2$ hoặc $3 \pmod 4$, và đó không phải là các số chính phương modulo $4$.

*Các iđêan $(\delta)$ và $(\delta')$ nguyên tố cùng nhau.* Giả sử một iđêan nguyên tố $\mathfrak{p}$ trên số nguyên tố $p$ chia hết cả hai. Khi đó $\mathfrak{p}$ chứa $y^3$ và $\delta - \delta' = 2\sqrt{-d}$, nên $p$ chia hết $y$ và $\operatorname{N}(2\sqrt{-d}) = 4d$. Vì $y$ lẻ, $p$ lẻ và chia hết $d$. Khi đó $p$ chia hết $x^2 = y^3 - d$, nên $p^2$ chia hết $x^2$ và $y^3$, và $p^2 \mid d$. Nhưng $d$ không có ước chính phương.

*Một căn bậc ba.* Tích của các iđêan nguyên tố cùng nhau $(\delta)$ và $(\delta')$ là $(y)^3$. Vậy $(\delta) = \mathfrak{a}^3$ với một iđêan $\mathfrak{a}$ (@prop:idfn-product-power). Iđêan $\mathfrak{a}^3$ là iđêan chính và $3$ nguyên tố cùng nhau với $h_K$. Vậy $\mathfrak{a}$ là iđêan chính (@lem:idfn-power-principal). Đây là chỗ duy nhất mà chứng minh dùng số lớp. Cho $\mathfrak{a} = (\gamma)$. Khi đó $\delta$ là một phần tử khả nghịch nhân với $\gamma^3$. Vì $d > 1$, một phần tử khả nghịch $u + v\sqrt{-d}$ của $\mathbb{Z}[\sqrt{-d}]$ có $u^2 + dv^2 = 1$, nên $v = 0$. Các phần tử khả nghịch là $1$ và $-1$, và cả hai đều là lập phương. Vậy ta có thể chọn $\gamma = a + b\sqrt{-d}$ với $\delta = \gamma^3$.

*Hai hệ số.* Ta khai triển:
$$ x + \sqrt{-d} = (a + b\sqrt{-d})^3 = a(a^2 - 3b^2d) + b(3a^2 - b^2d)\sqrt{-d} . $$
Vậy $b(3a^2 - b^2d) = 1$, và $b = \pm1$. Với $b = 1$ ta được $d = 3a^2 - 1$, và với $b = -1$ ta được $d = 3a^2 + 1$. Trong cả hai trường hợp, $x = a(a^2 - 3d)$ và $y = \operatorname{N}(\gamma) = a^2 + d$. Nếu $a = 0$, thì $d = 1$ hoặc $d = -1$, điều đã bị loại trừ.

*Ngược lại*, cho $d = 3a^2 \mp 1$ với $a > 0$, và cho $b = \pm 1$ với dấu tương ứng. Khi đó $(a + b\sqrt{-d})^3 = x + \sqrt{-d}$ với $x = a(a^2 - 3d)$, và các chuẩn cho $x^2 + d = (a^2 + d)^3$.

*Số nghiệm.* Số $d$ không có cả hai dạng, vì một dạng là $1$ và dạng kia là $2$ modulo $3$. Trong mỗi dạng, $d$ xác định $a^2$. Vậy các lựa chọn duy nhất là $a$ và $-a$, và chúng cho hai dấu của $x$. Số $x$ khác $0$, vì $a^2 = 3d$ mâu thuẫn với $d > a^2$.
:::

Vậy số lớp làm công việc của tính phân tích duy nhất. Chứng minh không đòi hỏi $h_K = 1$. Nó chỉ cần không có lớp nào có cấp $3$, và theo định lý Cauchy (@thm:act-cauchy), điều này giống như $3 \nmid h_K$.

::: example ex:fcls-cubes (Bốn phương trình)
1. Với $d = 5$ ta có $h_K = 2$. Số $5$ không có dạng $3a^2 \pm 1$, nên $x^2 + 5 = y^3$ không có nghiệm. Đây là phương trình đầu tiên của Chương 3.
2. Với $d = 13$ ta có $h_K = 2$ và $13 = 3 \cdot 2^2 + 1$. Vậy $a = 2$, $y = 4 + 13 = 17$ và $x = \pm2(4 - 39) = \mp70$. Các nghiệm duy nhất là $(\pm70, 17)$, và $4900 + 13 = 4913 = 17^3$.
3. Với $d = 14$ ta có $h_K = 4$ (@ex:fcls-minus-14). Không có nghiệm nào.
4. Với $d = 74$ ta có $h_K = 10$ và $74 = 3 \cdot 5^2 - 1$. Vậy $a = 5$, $y = 99$ và $x = \pm5(25 - 222) = \mp985$. Các nghiệm duy nhất là $(\pm985, 99)$.
:::

@fig:fcls-cubes cho thấy các đường cong với $d = 13$ và $d = 74$. Mỗi đường cong có vô hạn điểm thực, và định lý nói rằng chỉ hai điểm trong số đó có tọa độ nguyên.

::: figure fig:fcls-cubes {fig=t2-fcls-cubes width=0.95}
Các đường cong $x^2 + 13 = y^3$ và $x^2 + 74 = y^3$ với trục $y$ vẽ nằm ngang, và các điểm nguyên của chúng. Theo @thm:fcls-cubes, không có điểm nguyên nào ở ngoài các hình vẽ.
:::

## Chương trình

::: algorithm alg:fcls-cubes (Các nghiệm nguyên của $x^2 + d = y^3$) {lean="none: thuật toán dựa trên định lý cho x bình phương cộng d bằng y lập phương, mà chứng minh cần một phép phân tích iđêan mà Mathlib không có"}
Đầu vào: một số nguyên $d > 1$ không có ước chính phương. Đầu ra: các nghiệm của @eq:fcls-cubes-solution với $x \geq 0$, và @thm:fcls-cubes có chứng tỏ rằng không có nghiệm nào khác hay không.

```go file=examples/T2/classgroup/classgroup.go region=cubes
// Cubes returns the solutions x >= 0, y of x^2 + d = y^3 that come from
// d = 3a^2 + 1 or d = 3a^2 - 1, for squarefree d > 1: y = a^2 + d and
// x = |a(a^2 - 3d)|. It reports whether the list is complete by thm:fcls-cubes,
// that is, whether d is not 3 modulo 4 and 3 does not divide the class number
// of Q(sqrt -d).
func Cubes(d int64) (sol [][2]int64, complete bool) {
    for a := int64(1); 3*a*a-1 <= d; a++ {
        if d == 3*a*a+1 || d == 3*a*a-1 {
            x := a * (a*a - 3*d)
            sol = append(sol, [2]int64{max(x, -x), a*a + d})
        }
    }
    return sol, d%4 != 3 && len(Classes(-d))%3 != 0
}
```
:::

Có $79$ số $d$ không có ước chính phương với $1 < d \leq 200$ và $d \not\equiv 3 \pmod 4$. Với $63$ số trong đó $3 \nmid h_K$, nên định lý giải được phương trình. Trong số này, chỉ $d = 2, 13, 74, 146, 193$ có nghiệm:

| $d$ | $h_K$ | $a$ | $x$ | $y$ |
| --- | --- | --- | --- | --- |
| $2$ | $1$ | $1$ | $\pm5$ | $3$ |
| $13$ | $2$ | $2$ | $\pm70$ | $17$ |
| $74$ | $10$ | $5$ | $\pm985$ | $99$ |
| $146$ | $16$ | $7$ | $\pm2723$ | $195$ |
| $193$ | $4$ | $8$ | $\pm4120$ | $257$ |

Hàng đầu tiên là định lý của Fermat và Euler mà T1 chứng minh bằng một phép chia có dư (@prop:dio-mordell-minus-two).

## Các trường hợp bị bỏ lại

Không giả thiết nào có thể bỏ được, như $d = 26$ và $d = 11$ cho thấy. Với $16$ trong $79$ số, mà các số đầu tiên là $d = 26$, $29$ và $38$, số lớp chia hết cho $3$. Khi đó iđêan $\mathfrak{a}$ không nhất thiết là iđêan chính. Với $d = 26$ có thêm các nghiệm khác, và @exr:fcls-fails-26 tìm ra bước sai.

Với $d \equiv 3 \pmod 4$, vành $\mathcal{O}_K$ lớn hơn $\mathbb{Z}[\sqrt{-d}]$, và $\gamma$ có thể có tọa độ nửa nguyên. Cho $d \equiv 3 \pmod 8$ và $d > 3$. Khi đó một đồng dư modulo $8$ chứng tỏ rằng $y$ lẻ, các phần tử khả nghịch vẫn là $1$ và $-1$, và chỉ bước cuối thay đổi.

::: example ex:fcls-eleven (Phương trình $x^2 + 11 = y^3$)
Ở đây $h_K = 1$. Nếu $y$ chẵn, thì $x^2 \equiv -11 \equiv 5 \pmod 8$, điều không thể xảy ra. Vậy $y$ lẻ, các iđêan $(\delta)$ và $(\delta')$ nguyên tố cùng nhau như trước, và $\delta = \gamma^3$ với $\gamma = \frac12(u + v\sqrt{-11})$, trong đó $u$ và $v$ cùng chẵn hoặc cùng lẻ. Hệ số của $\sqrt{-11}$ cho
$$ v(3u^2 - 11v^2) = 8 . $$
Vậy $v$ là một ước của $8$. Các giá trị $v = 1, 4, 8, -2, -4, -8$ cho $3u^2 = 19, 178, 705, 40, 174, 703$, và không số nào trong đó là ba lần một số chính phương. Với $v = -1$ ta được $3u^2 = 3$, nên $u = \pm1$, $y = \operatorname{N}(\gamma) = 3$ và $x = \pm4$. Với $v = 2$ ta được $3u^2 = 48$, nên $u = \pm4$, $y = 15$ và $x = \pm58$. Vậy các nghiệm nguyên là $(\pm4, 3)$ và $(\pm58, 15)$. Cặp thứ hai đến từ $11 = 3 \cdot 2^2 - 1$ theo @eq:fcls-cubes-solution, và cặp thứ nhất đến từ các số nửa nguyên.
:::

Nếu $d \equiv 7 \pmod 8$, thì $y$ có thể chẵn, và $(\delta)$ và $(\delta')$ không nhất thiết nguyên tố cùng nhau. Với $d = 7$ có các nghiệm $(\pm1, 2)$ và $(\pm181, 32)$. Trường hợp này cần một tích của một lập phương và một iđêan trên $2$, và chúng tôi bỏ nó ra ngoài.

::: check chk:fcls-equations
1. Những $d \leq 30$ nào thỏa mãn mọi giả thiết của @thm:fcls-cubes và có nghiệm? Bảng của @sec:fcls-opening cho các số lớp.
2. Chứng minh dùng việc $d$ không có ước chính phương ở đâu?
3. Với $d = 1$, tìm mọi nghiệm nguyên của $x^2 + 1 = y^3$. Những bước nào của chứng minh thay đổi?
:::
