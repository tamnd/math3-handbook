---
title: Bổ đề con rắn
source: content/A6-modules/02-exact-sequences/03-exsq-snake.md
source_hash: "3e1bd946"
translator: agent
reviewed_by: ""
---

## Phát biểu

Lấy một ánh xạ giữa các hàng khớp như trong @eq:exsq-ses-map. Các ánh xạ $a$, $b$ và $c$ có hạt nhân và đối hạt nhân, và các ánh xạ của các hàng cảm sinh các ánh xạ giữa chúng. Nếu $a(x) = 0$, thì $b(f(x)) = f'(a(x)) = 0$, nên $f$ biến $\ker a$ vào $\ker b$, và tương tự $g$ biến $\ker b$ vào $\ker c$. Trên các đối hạt nhân, $f'$ biến $\operatorname{im} a$ vào $\operatorname{im} b$, nên nó cảm sinh $\bar f': \operatorname{coker} a \to \operatorname{coker} b$, và $g'$ cảm sinh $\bar g': \operatorname{coker} b \to \operatorname{coker} c$. **Bổ đề con rắn** nối hai hàng ba số hạng này bằng một ánh xạ nữa.

::: theorem thm:exsq-snake (Bổ đề con rắn)
Cho
$$ \begin{array}{ccccccccc} & & A & \xrightarrow{f} & B & \xrightarrow{g} & C & \to & 0 \\ & & \downarrow a & & \downarrow b & & \downarrow c & & \\ 0 & \to & A' & \xrightarrow{f'} & B' & \xrightarrow{g'} & C' & & \end{array} $$
là một biểu đồ giao hoán các $R$-môđun trái với các hàng khớp. Khi đó tồn tại một đồng cấu $\delta: \ker c \to \operatorname{coker} a$ sao cho
$$ \ker a \xrightarrow{\ f\ } \ker b \xrightarrow{\ g\ } \ker c \xrightarrow{\ \delta\ } \operatorname{coker} a \xrightarrow{\ \bar f'\ } \operatorname{coker} b \xrightarrow{\ \bar g'\ } \operatorname{coker} c $$ {#eq:exsq-snake}
là khớp. Nếu $f$ là đơn ánh thì $\ker a \to \ker b$ cũng vậy. Nếu $g'$ là toàn ánh thì $\operatorname{coker} b \to \operatorname{coker} c$ cũng vậy.
:::

::: lean thm:exsq-snake
:::

Với các hàng khớp ngắn, cả hai điều kiện thêm đều thỏa, và @eq:exsq-snake trở thành một dãy khớp sáu số hạng với $0$ ở mỗi đầu. @fig:exsq-opening vẽ dãy này như một con rắn bò dọc theo các hạt nhân, vòng xuống qua biểu đồ, rồi bò dọc theo các đối hạt nhân.

## Đồng cấu nối

Ánh xạ $\delta$ được dựng qua bốn bước, vẽ trong @fig:exsq-snake-chase. Cho $z \in \ker c$.

1. Vì $g$ là toàn ánh, ta chọn $y \in B$ với $g(y) = z$.
2. Khi đó $g'(b(y)) = c(g(y)) = c(z) = 0$.
3. Theo tính khớp của hàng dưới, $b(y) = f'(x)$ với đúng một $x \in A'$, duy nhất vì $f'$ là đơn ánh.
4. Đặt $\delta(z) = x + \operatorname{im} a$, lớp của $x$ trong $\operatorname{coker} a$.

Ánh xạ $\delta$ là **đồng cấu nối** của biểu đồ.

::: figure fig:exsq-snake-chase {fig=a6-exsq-snake-chase width=0.9}
Ánh xạ nối qua bốn bước. 1: lấy $z$ trong $\ker c$. 2: nâng nó lên $y$ trong $B$ với $g(y) = z$. 3: $b(y)$ đi đến $g'(b(y)) = 0$ trong $C'$, nên $b(y) = f'(x)$ với một $x$ nào đó trong $A'$. 4: $\delta(z)$ là lớp của $x$ trong $\operatorname{coker} a$.
:::

Cách chọn ở bước 1 không làm thay đổi lớp. Một phần tử nâng khác là $y_1 = y + f(u)$ với một $u \in A$ nào đó, vì $y_1 - y \in \ker g = \operatorname{im} f$. Khi đó $b(y_1) = f'(x) + b(f(u)) = f'(x + a(u))$, nên $y_1$ cho $x + a(u)$, phần tử này cùng lớp với $x$. Ánh xạ $\delta$ là một đồng cấu: nếu $y_1$ và $y_2$ là phần tử nâng của $z_1$ và $z_2$, thì $y_1 + y_2$ là phần tử nâng của $z_1 + z_2$ và $ry_1$ là phần tử nâng của $rz_1$, còn bước 3 là tuyến tính.

::: proof
Ta chứng minh tính khớp tại $\ker c$ và tại $\operatorname{coker} a$, hai chỗ mà $\delta$ tham gia. Các chỗ còn lại là @exr:exsq-snake-ends.

Tại $\ker c$. Nếu $z = g(y)$ với $y \in \ker b$, ta dùng chính $y$ này ở bước 1: khi đó $b(y) = 0$, nên $x = 0$ và $\delta(z) = 0$. Ngược lại, cho $\delta(z) = 0$. Khi đó phần tử $x$ ở bước 3 bằng $a(u)$ với một $u \in A$ nào đó. Phần tử $y - f(u)$ cũng là một phần tử nâng của $z$, và $b(y - f(u)) = f'(x) - f'(a(u)) = 0$. Vậy $z$ là ảnh của $y - f(u) \in \ker b$.

Tại $\operatorname{coker} a$. Nếu $\delta(z)$ là lớp của $x$, thì $f'(x) = b(y)$ nằm trong $\operatorname{im} b$, nên $\bar f'$ biến lớp của $x$ thành $0$. Ngược lại, giả sử $\bar f'$ biến lớp của $x \in A'$ thành $0$, tức là $f'(x) = b(y)$ với một $y \in B$ nào đó. Khi đó $c(g(y)) = g'(b(y)) = g'(f'(x)) = 0$, nên $z = g(y)$ nằm trong $\ker c$, và các bước 1 đến 4 với $y$ này cho $\delta(z)$ là lớp của $x$.
:::

## Một ví dụ trên các số nguyên

Cho $m, n \geq 1$, và đặt $d = \gcd(m, n)$. Phép nhân với $n$ trên dãy $0 \to \mathbb{Z} \xrightarrow{m} \mathbb{Z} \to \mathbb{Z}/m \to 0$ là một ánh xạ giữa các dãy khớp ngắn (@ex:exsq-multiplication). Trên $\mathbb{Z}$ nó có hạt nhân $0$ và đối hạt nhân $\mathbb{Z}/n$. Trên $\mathbb{Z}/m$, hạt nhân của nó là tập các $x$ với $m \mid nx$, tập này có $d$ phần tử, và ảnh $(n\mathbb{Z} + m\mathbb{Z})/m\mathbb{Z} = d\mathbb{Z}/m\mathbb{Z}$ của nó có $m/d$ phần tử, nên đối hạt nhân của nó là $\mathbb{Z}/d$. Dãy của con rắn là
$$ 0 \to 0 \to 0 \to \mathbb{Z}/d \xrightarrow{\ \delta\ } \mathbb{Z}/n \xrightarrow{\ m\ } \mathbb{Z}/n \to \mathbb{Z}/d \to 0 . $$
Ánh xạ ở giữa là phép nhân với $m$, vì $\bar f'$ được cảm sinh bởi ánh xạ thứ nhất của hàng. Vậy bổ đề con rắn nói rằng $\delta$ là đơn ánh, và ảnh của nó là hạt nhân của phép nhân với $m$ trên $\mathbb{Z}/n$. @fig:exsq-snake-example vẽ trường hợp $m = 4$, $n = 2$.

::: figure fig:exsq-snake-example {fig=a6-exsq-snake-example width=0.95}
Bổ đề con rắn cho phép nhân với $2$ trên $0 \to \mathbb{Z} \xrightarrow{4} \mathbb{Z} \to \mathbb{Z}/4 \to 0$. Các hạt nhân là $0$, $0$ và $\{0, 2\}$, còn ba đối hạt nhân đều có cấp $2$. Ánh xạ nối biến $2$ thành $1$, ánh xạ giữa hai đối hạt nhân đầu tiên là $0$, và ánh xạ cuối cùng là một đẳng cấu. Vậy sáu số hạng là $0 \to 0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$.
:::

Trong hình, $z = 2$ được nâng lên $y = 2$, khi đó $b(y) = 4 = f'(1)$, và $\delta(2)$ là lớp của $1$ trong $\mathbb{Z}/2$.

## Tính con rắn

Với các nhóm abel hữu hạn, mỗi bước có thể làm bằng cách tìm kiếm, và kết quả có thể kiểm tra lại được.

::: algorithm alg:exsq-snake (Con rắn của các nhóm abel hữu hạn)
Đầu vào: các nhóm abel hữu hạn $A, B, C, A', B', C'$, viết dưới dạng tổng các nhóm cyclic, và các đồng cấu của một ánh xạ giữa các dãy khớp ngắn, mỗi đồng cấu cho bởi ảnh của các phần tử sinh. Đầu ra: sáu số hạng của @eq:exsq-snake và ánh xạ $\delta$.

1. Kiểm tra rằng các hàng là khớp ngắn và các hình vuông giao hoán.
2. Liệt kê các hạt nhân của $a$, $b$, $c$ bằng cách thử từng phần tử, và liệt kê các đối hạt nhân bằng phần tử nhỏ nhất của mỗi lớp kề của ảnh.
3. Với mỗi $z \in \ker c$, tìm trong $B$ một $y$ với $g(y) = z$, và tìm trong $A'$ một $x$ với $f'(x) = b(y)$. Đặt $\delta(z)$ là phần tử nhỏ nhất của $x + \operatorname{im} a$.
4. Kiểm tra tính khớp tại mỗi số hạng trong sáu số hạng.
:::

::: lean alg:exsq-snake
:::

Vòng lặp của bước 3 trong `examples/A6/exact`:

```go file=examples/A6/exact/exact.go region=snake
imA := a.Image()
for _, z := range s.KerC {
    var y int // 1. lift z to y in B, with g(y) = z
    for y = 0; g.Apply(y) != z; y++ {
    }
    w := b.Apply(y) // 2. g2(b(y)) = c(z) = 0, so w lies in f2(A')
    var x int       // 3. find x in A' with f2(x) = w
    for x = 0; f2.Apply(x) != w; x++ {
    }
    s.Delta[z] = rep(a.To, imA, x) // 4. delta(z) is the class of x
}
```

Các phép thử kiểm tra ba biểu đồ, mỗi biểu đồ có các ánh xạ dọc là phép nhân với $2$. Trên $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$, sáu số hạng đều có cấp $2$ và $\delta(1) = 1$. Trên $0 \to \mathbb{Z}/3 \to \mathbb{Z}/9 \to \mathbb{Z}/3 \to 0$, ánh xạ là một đẳng cấu, và sáu số hạng đều bằng không. Biểu đồ thứ ba là phép nhân với $2$ trên dãy chẻ ra có số hạng giữa $\mathbb{Z}/2 \oplus \mathbb{Z}/2$, với các cấp $2, 4, 2, 2, 4, 2$ và $\delta = 0$. Trong mỗi trường hợp, các cấp thỏa mãn $|\ker a| \, |\ker c| \, |\operatorname{coker} b| = |\ker b| \, |\operatorname{coker} a| \, |\operatorname{coker} c|$, như @sec:exsq-index chứng minh cho mọi dãy khớp của các nhóm hữu hạn.

::: check chk:exsq-snake
1. Ở bước 3, tại sao $x$ là duy nhất?
2. Với dãy chẻ ra $0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \oplus \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$ và phép nhân với $2$, tại sao $\delta = 0$?
3. Dùng ví dụ với $m = 6$, $n = 4$ để tìm $d$ và sáu số hạng.
:::
