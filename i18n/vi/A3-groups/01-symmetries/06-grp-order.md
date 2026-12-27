---
title: Lũy thừa và cấp
source: content/A3-groups/01-symmetries/06-grp-order.md
source_hash: "7ecc420b"
translator: agent
reviewed_by: ""
---

Quay một hình vuông $90$ độ bốn lần thì nó trở lại vị trí ban đầu. Phản xạ nó hai lần thì nó cũng trở lại. Số bước cần để trở lại là cấp của phép biến đổi đó. Mục này định nghĩa lũy thừa trong một nhóm bất kỳ, chứng minh các quy tắc về số mũ, và tính cấp.

## Lũy thừa

Cho $g$ là một phần tử của nhóm $G$. Định nghĩa $g^0 = e$, $g^n = g\,g^{n-1}$ với $n \geq 1$, và $g^{-n} = (g^{-1})^n$ với $n \geq 1$. Vậy $g^n$ là tích của $n$ bản sao của $g$, và $g^{-n}$ là tích của $n$ bản sao của $g^{-1}$. Theo @prop:grp-general-associativity, cách đặt dấu ngoặc không quan trọng. Trong một nhóm viết bằng phép $+$, lũy thừa $g^n$ trở thành [bội]{.idx} $ng$: vậy $3g = g + g + g$ và $(-2)g = -g - g$. Trong $\mathbb{Z}$, bội $ng$ là tích của hai số nguyên $n$ và $g$.

::: proposition prop:grp-exponent-laws (Các quy tắc về số mũ)
Cho $g$ là một phần tử của một nhóm và $m$, $n$ là các số nguyên. Khi đó
$$ g^m g^n = g^{m+n}, \qquad (g^m)^n = g^{mn}, \qquad (g^n)^{-1} = g^{-n} . $$
Nếu $gh = hg$ thì $(gh)^n = g^n h^n$.
:::

::: proof
Trước hết, $g\,g^n = g^{n+1}$ với mọi số nguyên $n$. Với $n \geq 0$, đây là định nghĩa. Với $n = -k$, $k \geq 1$, ta có $g^{-k} = g^{-1} (g^{-1})^{k-1} = g^{-1} g^{-k+1}$, và nhân bên trái với $g$ cho $g\,g^{-k} = g^{-k+1}$. Nhân $g\,g^{n-1} = g^n$ bên trái với $g^{-1}$ cho $g^{-1} g^n = g^{n-1}$ với mọi $n$.

Bây giờ cố định $n$ và chứng minh $g^m g^n = g^{m+n}$ bằng quy nạp theo $m$, đi lên từ $0$ và đi xuống từ $0$. Với $m = 0$, cả hai vế đều là $g^n$. Nếu đẳng thức đúng với $m$ thì $g^{m+1} g^n = g\,g^m g^n = g\,g^{m+n} = g^{m+n+1}$, và $g^{m-1} g^n = g^{-1} g^m g^n = g^{-1} g^{m+n} = g^{m+n-1}$. Ở đây $g^{m+1} = g\,g^m$ và $g^{m-1} = g^{-1} g^m$ là bước đầu tiên, áp dụng cho $m$.

Quy tắc thứ nhất với $m = -n$ cho $g^n g^{-n} = g^0 = e$, đó là quy tắc thứ ba. Với quy tắc thứ hai, trường hợp $n \geq 0$ suy ra bằng quy nạp theo $n$ từ quy tắc thứ nhất: $(g^m)^{n+1} = g^m (g^m)^n = g^m g^{mn} = g^{m(n+1)}$. Với $n = -k < 0$, $(g^m)^{-k} = ((g^m)^{-1})^k = (g^{-m})^k = g^{-mk}$.

Nếu $gh = hg$ thì các nhân tử của $(gh)(gh) \cdots (gh)$ có thể đổi chỗ cho nhau, và tích bằng $g^n h^n$ với $n \geq 0$. Với $n < 0$, áp dụng điều này cho $g^{-1}$ và $h^{-1}$, hai phần tử này cũng giao hoán với nhau.
:::

::: lean prop:grp-exponent-laws
:::

::: pitfall pit:grp-power-of-product
Trong một nhóm không abel, $(gh)^2 = ghgh$ không nhất thiết bằng $g^2 h^2 = gghh$. Trong $D_3$, $(rs)^2 = e$ vì $rs$ là một phép phản xạ, nhưng $r^2 s^2 = r^2 \neq e$. @exr:grp-square-of-product chỉ ra rằng $(gh)^2 = g^2 h^2$ với mọi $g$ và $h$ chỉ khi nhóm là abel.
:::

## Cấp của một phần tử

::: definition def:grp-order-of-element (Cấp của phần tử)
Cho $g$ là một phần tử của một nhóm. Nếu $g^n = e$ với một số nguyên $n \geq 1$ nào đó thì **cấp** của $g$ là số $n$ nhỏ nhất như vậy, ký hiệu $\operatorname{ord}(g)$. Nếu không có số $n$ như vậy thì $g$ có cấp vô hạn.
:::

::: lean def:grp-order-of-element
:::

Một số sách viết $|g|$ hay $o(g)$ cho cấp. Phần tử đơn vị là phần tử duy nhất có cấp $1$. Trong $D_n$, phép quay $r$ có cấp $n$, và mỗi phép phản xạ có cấp $2$. Trong $\mathbb{Z}$ với phép cộng, mọi phần tử khác không đều có cấp vô hạn, vì $ng \neq 0$ với $n \geq 1$. Trong $\mathbb{Z}/12$, phần tử $8$ có cấp $3$, vì $8 + 8 = 4$ và $8 + 8 + 8 = 0$. Trong $\mathbb{C}^\times$, số $i$ có cấp $4$, và $\zeta = \cos(2\pi/n) + i\sin(2\pi/n)$ có cấp $n$.

::: proposition prop:grp-order-divides (Các lũy thừa bằng phần tử đơn vị)
Cho $g$ có cấp $n$. Khi đó $g^k = e$ khi và chỉ khi $n$ chia hết $k$. Tổng quát hơn, $g^a = g^b$ khi và chỉ khi $a \equiv b \pmod{n}$, nên các lũy thừa $e, g, \dots, g^{n-1}$ đôi một khác nhau và mọi lũy thừa của $g$ đều là một trong số chúng.
:::

::: proof
Chia $k$ cho $n$ (@thm:division-algorithm): $k = qn + t$ với $0 \leq t < n$. Khi đó $g^k = (g^n)^q g^t = g^t$ theo @prop:grp-exponent-laws. Nếu $n \mid k$ thì $t = 0$ và $g^k = e$. Nếu $g^k = e$ thì $g^t = e$ với $0 \leq t < n$, và vì $n$ là số mũ dương nhỏ nhất với $g^n = e$ nên $t = 0$. Với khẳng định thứ hai, $g^a = g^b$ khi và chỉ khi $g^{a-b} = e$, tức là khi $n \mid a - b$.
:::

::: lean prop:grp-order-divides
:::

Nếu $g$ có cấp vô hạn thì cùng lập luận đó chỉ ra rằng các lũy thừa $g^a$ đôi một khác nhau: nếu $g^a = g^b$ với $a \neq b$ thì $g^{a-b} = e$, và khi đó $g$ hoặc $g^{-1}$ có cấp hữu hạn.

::: proposition prop:grp-finite-order (Các phần tử của nhóm hữu hạn)
Trong một nhóm hữu hạn, mọi phần tử đều có cấp hữu hạn, và cấp đó không vượt quá $|G|$.
:::

::: proof
$|G| + 1$ lũy thừa $g^0, g^1, \dots, g^{|G|}$ đều nằm trong $G$, nên có hai lũy thừa bằng nhau: $g^a = g^b$ với $0 \leq a < b \leq |G|$. Khi đó $g^{b-a} = e$ với $1 \leq b - a \leq |G|$.
:::

::: lean prop:grp-finite-order
:::

Chương 2 chứng minh một điều mạnh hơn nhiều: cấp của một phần tử chia hết cấp của nhóm.

## Cấp của một lũy thừa

::: proposition prop:grp-order-of-power (Cấp của một lũy thừa)
Cho $g$ có cấp $n$, và cho $k$ là một số nguyên. Khi đó
$$ \operatorname{ord}(g^k) = \frac{n}{\gcd(n, k)} . $$
Nói riêng, $g^k$ có cấp $n$ khi và chỉ khi $\gcd(n, k) = 1$.
:::

::: proof
Đặt $d = \gcd(n, k)$, và viết $n = d n'$ và $k = d k'$. Khi đó $\gcd(n', k') = 1$. Theo @prop:grp-order-divides, $(g^k)^m = g^{km} = e$ khi và chỉ khi $n \mid km$, tức là khi $d n' \mid d k' m$, tức là khi $n' \mid k' m$. Vì $n'$ và $k'$ nguyên tố cùng nhau nên điều này đúng khi và chỉ khi $n' \mid m$ (@lem:div-coprime-divides). Vậy số $m \geq 1$ nhỏ nhất với $(g^k)^m = e$ là $n' = n/d$.
:::

::: lean prop:grp-order-of-power
:::

Trong $\mathbb{Z}/12$, phần tử $1$ có cấp $12$. Vậy phần tử $k$, bằng $k$ lần $1$, có cấp $12/\gcd(12, k)$:

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cấp | 1 | 12 | 6 | 4 | 3 | 12 | 2 | 12 | 3 | 4 | 6 | 12 |

Các phần tử cấp 12 là $1, 5, 7, 11$, các phần tử khả nghịch modulo 12. Mỗi cấp xuất hiện đều chia hết 12. Trong $U(15)$, @fig:grp-units-table tô màu mỗi ô theo cấp của nó: $1$ có cấp $1$, các phần tử $4, 11, 14$ có cấp $2$, và $2, 7, 8, 13$ có cấp $4$. Chẳng hạn $2^2 = 4$, $2^3 = 8$ và $2^4 = 16 = 1$.

## Cấp của một hoán vị

Một chu trình độ dài $l$ có cấp $l$: mỗi số trong chu trình cần $l$ bước để trở lại. Hai chu trình rời nhau $c$ và $d$ giao hoán với nhau. Một số bị $c$ di chuyển thì được $d$ giữ cố định, và $c$ gửi nó tới một số mà $d$ cũng giữ cố định. Vậy $cd$ và $dc$ đều gửi nó tới $c(x)$. Điều tương tự đúng khi đổi vai trò của $c$ và $d$, và các số không bị cái nào di chuyển thì được cả hai tích giữ cố định.

::: proposition prop:grp-permutation-order (Cấp của một hoán vị)
Cho $\sigma$ là tích của các chu trình rời nhau có độ dài $l_1, \dots, l_m$. Khi đó $\operatorname{ord}(\sigma) = \operatorname{lcm}(l_1, \dots, l_m)$.
:::

::: proof
Viết $\sigma = c_1 c_2 \cdots c_m$. Các chu trình giao hoán với nhau, nên $\sigma^k = c_1^k c_2^k \cdots c_m^k$ theo @prop:grp-exponent-laws. Lũy thừa $c_i^k$ chỉ di chuyển các số của chu trình $c_i$, nên $\sigma^k$ trùng với $c_i^k$ trên các số này. Do đó $\sigma^k = e$ khi và chỉ khi $c_i^k = e$ với mọi $i$, tức là khi mỗi $l_i$ chia hết $k$. Số $k \geq 1$ nhỏ nhất như vậy là bội chung nhỏ nhất (@prop:div-lcm-divides).
:::

::: lean prop:grp-permutation-order
:::

::: algorithm alg:grp-order (Cấp của một hoán vị)
1. đặt $k = 1$ và chưa đánh dấu điểm nào là đã xét
2. với mỗi điểm $i$ chưa được xét
3. | đi theo $i, \sigma(i), \sigma^2(i), \dots$ cho tới khi trở lại $i$, đánh dấu mỗi điểm là đã xét; gọi $l$ là số bước
4. | thay $k$ bằng $\operatorname{lcm}(k, l) = k l / \gcd(k, l)$
5. trả về $k$
:::

```go file=examples/A3/perm/perm.go region=order
k := 1
for _, c := range p.Cycles() {
    l := len(c)
    k = k / gcd(k, l) * l // lcm(k, l)
}
return k
```

Chi phí là $O(n)$ bước để tìm các chu trình, cộng thêm một lần tính gcd cho mỗi chu trình. Nhân $\sigma$ với chính nó cho tới khi trở lại $e$ sẽ cần $\operatorname{ord}(\sigma)$ phép nhân, mỗi phép $n$ bước, và cấp có thể rất lớn. Trong $S_{30}$, hoán vị có các chu trình rời nhau độ dài $2, 3, 5, 7$ và $13$ dùng hết 30 điểm và có cấp $2 \cdot 3 \cdot 5 \cdot 7 \cdot 13 = 2730$.

::: example ex:grp-order-of-permutation (Các cấp trong $S_5$)
Hoán vị $\sigma = (1\ 3\ 5)(2\ 4)$ của @fig:grp-permutation-arrows có cấp $\operatorname{lcm}(3, 2) = 6$. Bình phương của nó $\sigma^2 = (1\ 5\ 3)$ có cấp $3$, và lập phương của nó $\sigma^3 = (2\ 4)$ có cấp $2$, đúng như @prop:grp-order-of-power dự đoán: $6/\gcd(6, 2) = 3$ và $6/\gcd(6, 3) = 2$. Không phần tử nào của $S_5$ có cấp lớn hơn $6$, vì tổng độ dài của các chu trình rời nhau không vượt quá 5.
:::

::: check chk:grp-order
1. Tìm cấp của $3$ và của $4$ trong $\mathbb{Z}/10$.
2. Tìm cấp của $(1\ 2\ 3\ 4)(5\ 6)$ trong $S_6$.
3. Nếu $g$ có cấp 10 thì $g^4$ có cấp bao nhiêu? Còn $g^5$?
:::
