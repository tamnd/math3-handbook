---
title: Iđêan
source: content/A4-rings/01-rings-ideals/06-rng-ideals.md
source_hash: "1d007279"
translator: agent
reviewed_by: ""
---

Hạt nhân của phép rút gọn $\mathbb{Z} \to \mathbb{Z}/n$ là $n\mathbb{Z}$. Nó đóng với tổng, và nó đóng với phép nhân với mọi số nguyên, không chỉ với các phần tử của chính nó: nếu $n$ chia hết $a$, thì $n$ chia hết $ra$ với mọi $r$. Tính chất này của hạt nhân là chủ đề của mục này.

## Định nghĩa

::: definition def:rng-ideal (Iđêan)
Cho $R$ là một vành. Một **iđêan** của $R$ là một nhóm con $I$ của $(R, +)$ sao cho $ra \in I$ và $ar \in I$ với mọi $r \in R$ và $a \in I$.
:::

::: lean def:rng-ideal
:::

Một nhóm con với $ra \in I$ với mọi $r$ và $a$ là một **iđêan trái**, và một nhóm con với $ar \in I$ với mọi $r$ và $a$ là một **iđêan phải**. Một iđêan là cả hai, và đôi khi được gọi là một **iđêan hai phía** cho rõ. Trong một vành giao hoán ba khái niệm trùng nhau. Mọi vành $R$ có các iđêan $\{0\}$ và $R$. Ta viết $0$ cho iđêan $\{0\}$.

::: proposition prop:rng-ideal-test (Tiêu chuẩn iđêan)
Cho $R$ là một vành. Một tập con khác rỗng $I$ của $R$ là một iđêan đúng khi $a - b \in I$ với mọi $a, b \in I$, và $ra, ar \in I$ với mọi $r \in R$ và $a \in I$. Một iđêan $I$ là toàn bộ $R$ đúng khi nó chứa $1$, và đúng khi nó chứa một phần tử khả nghịch.
:::

::: proof
Điều kiện thứ nhất làm $I$ thành một nhóm con của $(R, +)$ theo @prop:cos-subgroup-test, và điều kiện thứ hai là phần còn lại của @def:rng-ideal. Nếu $I$ chứa một phần tử khả nghịch $u$, thì $1 = u^{-1}u \in I$, và khi đó $r = r1 \in I$ với mọi $r$, nên $I = R$. Ngược lại, $R$ chứa phần tử khả nghịch $1$.
:::

::: lean prop:rng-ideal-test
:::

Vậy iđêan duy nhất là vành con là chính $R$. Iđêan không phải là các vành nhỏ bên trong $R$. Chúng là các tập mà một đồng cấu có thể gửi tới $0$.

::: theorem thm:rng-kernel-ideal (Hạt nhân là iđêan)
Hạt nhân của một đồng cấu vành $\varphi : R \to S$ là một iđêan của $R$.
:::

::: proof
Hạt nhân là một nhóm con của $(R, +)$, vì $\varphi$ là một đồng cấu của các nhóm cộng. Nếu $a \in \ker \varphi$ và $r \in R$, thì $\varphi(ra) = \varphi(r)\varphi(a) = \varphi(r)0 = 0$ theo @prop:rng-basic-rules, và tương tự $\varphi(ar) = 0$. Vậy $ra$ và $ar$ nằm trong hạt nhân.
:::

::: lean thm:rng-kernel-ideal
:::

Chương 2 chứng minh chiều ngược lại: mỗi iđêan $I$ là hạt nhân của một đồng cấu lên một vành thương $R/I$. Vậy các iđêan của một vành đóng vai trò của các nhóm con chuẩn tắc của một nhóm.

## Iđêan sinh bởi các phần tử

Trong một vành giao hoán, các iđêan đơn giản nhất là các bội của một phần tử.

::: definition def:rng-generated-ideal (Iđêan sinh bởi các phần tử)
Cho $R$ là một vành giao hoán và cho $a_1, \dots, a_n \in R$. **Iđêan sinh bởi** $a_1, \dots, a_n$ là tập
$$ (a_1, \dots, a_n) = \{ r_1 a_1 + r_2 a_2 + \dots + r_n a_n : r_1, \dots, r_n \in R \} . $$
Một iđêan có dạng $(a) = \{ra : r \in R\}$, sinh bởi một phần tử, là một **iđêan chính**.
:::

::: lean def:rng-generated-ideal
:::

Tập $(a_1, \dots, a_n)$ là một iđêan theo tiêu chuẩn: hiệu của hai tổng như vậy là một tổng như vậy, và $r$ nhân với một tổng như vậy cũng thế. Nó chứa mỗi $a_i$. Mỗi iđêan chứa $a_1, \dots, a_n$ thì chứa mọi tổng $r_1 a_1 + \dots + r_n a_n$. Vậy $(a_1, \dots, a_n)$ là iđêan nhỏ nhất chứa $a_1, \dots, a_n$.

::: example ex:rng-generated-ideals (Iđêan sinh bởi các phần tử)
1. Trong $\mathbb{Z}$, $(n) = n\mathbb{Z}$, và $(4, 6) = 2\mathbb{Z}$: nó chứa $2 = -1 \cdot 4 + 1 \cdot 6$, và mọi $4r + 6s$ đều chẵn. Tổng quát $(a, b) = (\gcd(a, b))$, theo định lý Bézout.
2. Trong $R[x]$, iđêan $(x)$ là tập các đa thức có hệ số tự do bằng $0$. Trong $\mathbb{R}[x]$, iđêan $(x - 2)$ là hạt nhân của phép tính giá trị tại $2$, như trong @ex:rng-kernels.
3. Trong $\mathbb{Z}[x]$, iđêan $(2, x)$ là tập các đa thức có hệ số tự do chẵn. Chương 2 chỉ ra rằng nó không chính.
4. Trong một trường $F$, $(a) = F$ với mọi $a \neq 0$, vì $a$ khả nghịch.
:::

## Tổng, tích và giao

Các iđêan mới nảy sinh từ các iđêan cũ theo ba cách. Với một tập các tổng của các tích, ta dùng ký hiệu $IJ$.

::: proposition prop:rng-ideal-operations (Các phép toán trên iđêan)
Cho $I$ và $J$ là các iđêan của một vành $R$. Khi đó các tập sau là các iđêan của $R$:

1. tổng $I + J = \{a + b : a \in I, b \in J\}$;
2. giao $I \cap J$;
3. tích $IJ$, tập các tổng hữu hạn $a_1 b_1 + \dots + a_k b_k$ với mỗi $a_i \in I$ và mỗi $b_i \in J$.

Hơn nữa, $IJ \subseteq I \cap J \subseteq I \subseteq I + J$. Tổng $I + J$ là iđêan nhỏ nhất chứa $I$ và $J$.
:::

::: proof
1. $I + J$ chứa $0 = 0 + 0$. Hiệu $(a + b) - (a' + b') = (a - a') + (b - b')$ nằm trong $I + J$, và $r(a + b) = ra + rb$ và $(a + b)r = ar + br$ nằm trong $I + J$. Mỗi iđêan chứa $I$ và $J$ thì chứa mọi tổng $a + b$.
2. Mỗi điều kiện của tiêu chuẩn iđêan đúng trong $I$ và trong $J$, nên nó đúng trong $I \cap J$.
3. $IJ$ chứa $0$, và nó đóng với hiệu, vì phần tử đối của một tổng các tích là một tổng các tích $(-a_i)b_i$. Với $r \in R$, $r(a_1 b_1 + \dots) = (ra_1)b_1 + \dots$ với $ra_i \in I$, và $(a_1 b_1 + \dots)r = a_1(b_1 r) + \dots$ với $b_i r \in J$.

Mỗi tích $ab$ với $a \in I$ và $b \in J$ nằm trong $I$, vì $I$ là một iđêan, và nằm trong $J$, vì $J$ là một iđêan. Vậy $IJ \subseteq I \cap J$. Các bao hàm còn lại là rõ ràng, vì $a = a + 0$.
:::

::: lean prop:rng-ideal-operations
:::

Trong $\mathbb{Z}$, cả ba đều là iđêan chính. @fig:rng-ideal-z cho thấy trường hợp $I = 4\mathbb{Z}$ và $J = 6\mathbb{Z}$. Tổng $4\mathbb{Z} + 6\mathbb{Z} = (4, 6) = 2\mathbb{Z}$. Giao là tập các bội chung của $4$ và $6$, nên $4\mathbb{Z} \cap 6\mathbb{Z} = 12\mathbb{Z}$. Tích là $4\mathbb{Z} \cdot 6\mathbb{Z} = 24\mathbb{Z}$, nhỏ hơn giao. Tổng quát, $m\mathbb{Z} + n\mathbb{Z} = \gcd(m, n)\mathbb{Z}$, $m\mathbb{Z} \cap n\mathbb{Z} = \operatorname{lcm}(m, n)\mathbb{Z}$ và $(m\mathbb{Z})(n\mathbb{Z}) = mn\mathbb{Z}$.

::: figure fig:rng-ideal-z {fig=a4-rng-ideal-z width=1.0}
Các iđêan của $\mathbb{Z}$ trên trục số từ $-12$ tới $24$. Hai đường trên cùng đánh dấu các iđêan $4\mathbb{Z}$ và $6\mathbb{Z}$. Đường thứ ba đánh dấu tổng của chúng $4\mathbb{Z} + 6\mathbb{Z} = 2\mathbb{Z}$, các số chẵn. Đường dưới cùng đánh dấu giao của chúng $4\mathbb{Z} \cap 6\mathbb{Z} = 12\mathbb{Z}$, các điểm được đánh dấu trên cả hai đường trên cùng.
:::

## Các iđêan của số nguyên

A3 đã chứng minh rằng các nhóm con của $\mathbb{Z}$ là các tập $n\mathbb{Z}$ (@thm:cos-subgroups-of-z). Mỗi tập đó là một iđêan, vì một bội của một bội của $n$ là một bội của $n$. Vậy các iđêan của $\mathbb{Z}$ là các nhóm con.

::: theorem thm:rng-ideals-of-z (Các iđêan của Z)
Mọi iđêan của $\mathbb{Z}$ là $n\mathbb{Z} = (n)$ với đúng một số nguyên $n \geq 0$. Vậy mọi iđêan của $\mathbb{Z}$ là iđêan chính.
:::

::: proof
Một iđêan $I$ là một nhóm con của $\mathbb{Z}$, nên $I = n\mathbb{Z}$ với một $n \geq 0$ nào đó theo @thm:cos-subgroups-of-z. Với $I \neq 0$ số nguyên $n$ là phần tử dương nhỏ nhất của $I$, và với $I = 0$ nó là $0$. Vậy $n$ là duy nhất.
:::

::: lean thm:rng-ideals-of-z
:::

Chứng minh của @thm:cos-subgroups-of-z dùng phép chia có dư: phần tử dương nhỏ nhất $n$ của $I$ chia hết mỗi $a$ trong $I$, vì phần dư $a - qn$ nằm trong $I$ và nhỏ hơn $n$. Chương 4 lặp lại lập luận này trong các vành khác có phép chia, như $F[x]$ và $\mathbb{Z}[i]$.

## Các iđêan của Z/n

Các iđêan của $\mathbb{Z}/n$ cũng đơn giản như vậy. Với mỗi ước dương $d$ của $n$, các bội của $d$ tạo thành iđêan $(d)$, với $n/d$ phần tử $0, d, 2d, \dots, n - d$. Với một phần tử $a$ mà $\gcd(a, n) = d$, iđêan $(a)$ bằng $(d)$. Thật vậy, $d = sa + tn$ cho $d = sa$ trong $\mathbb{Z}/n$, nên $d \in (a)$, và $d$ chia hết $a$, nên $a \in (d)$. @exr:rng-ideals-zn chỉ ra rằng không có iđêan nào khác.

::: algorithm alg:rng-ideals (Các iđêan của Z/n)
1. với mỗi $d = 1, 2, \dots, n$
2. | nếu $d$ chia hết $n$, ghi lại iđêan $(d) = \{0, d, 2d, \dots, n - d\}$
3. trả về các iđêan đã ghi
:::

```go file=examples/A4/zn/zn.go region=ideals
for d := 1; d <= r.N; d++ {
    if r.N%d != 0 {
        continue
    }
    id := Ideal{D: d}
    for x := 0; x < r.N; x += d {
        id.Elems = append(id.Elems, x)
    }
    out = append(out, id)
}
```

Các bài kiểm thử của gói kiểm tra, với mọi $n \leq 100$, rằng $\mathbb{Z}/n$ có một iđêan được liệt kê cho mỗi ước của $n$. Chúng cũng tính mỗi iđêan chính $(a)$ như tập các tích $ab$, và kiểm tra rằng nó có $n/\gcd(a, n)$ phần tử. Với $n = 24$ có tám iđêan, mỗi iđêan ứng với một ước $1, 2, 3, 4, 6, 8, 12, 24$. @fig:rng-ideal-lattice vẽ chúng. Iđêan $(d)$ nằm trong $(e)$ đúng khi $e$ chia hết $d$, nên thứ tự của các iđêan là thứ tự của các ước bị lật ngược.

::: figure fig:rng-ideal-lattice {fig=a4-rng-ideal-lattice width=0.9}
Bên trái: tám iđêan của $\mathbb{Z}/24$, với một đoạn thẳng đi lên từ mỗi iđêan tới mỗi iđêan lớn hơn mà không có iđêan thứ ba nào nằm giữa chúng. Số nhỏ bên cạnh $(d)$ là số phần tử của nó, $24/d$. Bên phải: tám ước của $24$, với một đoạn thẳng đi lên từ mỗi ước tới mỗi bội mà không có ước thứ ba nào nằm giữa chúng. Hai hình có cùng hình dạng, với $(d)$ ở vị trí của $24/d$.
:::

## Iđêan trái và iđêan phải của ma trận

Trong một vành không giao hoán, một iđêan phải đóng với phép nhân ở cả hai phía, và ít tập con làm được vậy. Trong $M_2(\mathbb{R})$, cho $L$ là tập các ma trận có cột thứ hai bằng $0$. Với mọi ma trận $A$ và mọi $B \in L$, các cột của $AB$ là $A$ nhân với các cột của $B$, nên cột thứ hai của $AB$ bằng $0$. Do đó $L$ là một iđêan trái. Nó không là một iđêan phải: $E_{11} \in L$, nhưng $E_{11}E_{12} = E_{12}$ không thuộc $L$.

Tương tự, các ma trận có hàng thứ hai bằng $0$ tạo thành một iđêan phải không là iđêan trái. @sec:rng-simple chỉ ra rằng $M_2(\mathbb{R})$ không có iđêan hai phía nào khác $0$ và $M_2(\mathbb{R})$.

::: check chk:rng-ideals
1. $\{0, 3, 6, 9\}$ có là một iđêan của $\mathbb{Z}/12$ không? Còn $\{0, 4, 8, 1\}$?
2. Tìm $6\mathbb{Z} + 15\mathbb{Z}$, $6\mathbb{Z} \cap 15\mathbb{Z}$ và $(6\mathbb{Z})(15\mathbb{Z})$.
3. Tập các đa thức trong $\mathbb{Z}[x]$ có hệ số cao nhất chẵn có là một iđêan không?
4. Liệt kê các iđêan của $\mathbb{Z}/18$ cùng số phần tử của chúng.
:::
