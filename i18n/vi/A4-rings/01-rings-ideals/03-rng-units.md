---
title: Phần tử khả nghịch và ước của không
source: content/A4-rings/01-rings-ideals/03-rng-units.md
source_hash: "dab96735"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Q}$ ta chia được cho mọi số khác không. Trong $\mathbb{Z}$ ta chỉ chia được cho $1$ và $-1$, và trong $\mathbb{Z}/12$ các phần tử khác không chia thành hai loại, như hình mở đầu đã cho thấy. Mục này đặt tên cho các loại phần tử mà một vành có thể có.

## Phần tử khả nghịch

::: definition def:rng-unit (Phần tử khả nghịch)
Cho $R$ là một vành. Một phần tử $a$ của $R$ là một **phần tử khả nghịch** khi có một phần tử $b$ của $R$ với $ab = ba = 1$. Tập các phần tử khả nghịch của $R$ được viết là $R^{\times}$.
:::

::: lean def:rng-unit
:::

Nếu $b$ và $b'$ là hai phần tử như vậy, thì $b = b(ab') = (ba)b' = b'$. Vậy phần tử $b$ là duy nhất. Ta gọi nó là nghịch đảo của $a$ và viết $a^{-1}$.

::: proposition prop:rng-units-group (Các phần tử khả nghịch tạo thành một nhóm)
Với mọi vành $R$, tập $R^{\times}$ các phần tử khả nghịch là một nhóm với phép nhân của $R$.
:::

::: proof
Phần tử đơn vị $1$ khả nghịch, vì $1 \cdot 1 = 1$. Nếu $a$ và $b$ khả nghịch, thì $(ab)(b^{-1}a^{-1}) = a(bb^{-1})a^{-1} = aa^{-1} = 1$, và tương tự $(b^{-1}a^{-1})(ab) = 1$. Vậy $ab$ khả nghịch. Phép nhân có tính kết hợp trong $R$, nên nó có tính kết hợp trong $R^{\times}$. Cuối cùng, nghịch đảo $a^{-1}$ của một phần tử khả nghịch cũng khả nghịch, với nghịch đảo là $a$.
:::

::: lean prop:rng-units-group
:::

Ta gọi $R^{\times}$ là nhóm các phần tử khả nghịch của $R$. Nhóm này abel khi $R$ giao hoán.

::: example ex:rng-unit-groups (Các nhóm phần tử khả nghịch)
1. $\mathbb{Z}^{\times} = \{1, -1\}$, vì $ab = 1$ với các số nguyên $a$ và $b$ đòi hỏi $|a| = |b| = 1$.
2. Với một trường $F$, $F^{\times} = F \setminus \{0\}$. Vậy $\mathbb{Q}^{\times}$, $\mathbb{R}^{\times}$ và $\mathbb{C}^{\times}$ là các nhóm của A3.
3. Với $n \geq 2$, $(\mathbb{Z}/n)^{\times}$ là nhóm $U(n)$ của A3 (@def:grp-units-mod-n): các lớp của những số nguyên tố cùng nhau với $n$. Nó có cấp $\varphi(n)$ theo @prop:grp-units-group.
4. Với một trường $F$, $M_n(F)^{\times}$ là [[general-linear-group|nhóm tuyến tính tổng quát]] $\mathrm{GL}_n(F)$. Nếu $AB = I$, thì $\det A \det B = 1$ theo @thm:det-product, nên $\det A \neq 0$. Ngược lại, một ma trận với $\det A \neq 0$ có ma trận nghịch đảo theo A1.
5. Trong $\mathbb{Z}[i]$ các phần tử khả nghịch là $1, -1, i, -i$, bốn điểm được khoanh tròn của @fig:rng-gaussian-lattice. @exr:rng-gaussian-units chứng minh rằng không có phần tử nào khác.
:::

## Ước của không

::: definition def:rng-zero-divisor (Ước của không)
Cho $R$ là một vành. Một phần tử $a$ của $R$ là một **ước của không** khi $a \neq 0$ và có một phần tử $b \neq 0$ với $ab = 0$ hoặc $ba = 0$.
:::

::: lean def:rng-zero-divisor
:::

Các tích trong @sec:rng-examples cho nhiều ước của không. Trong $\mathbb{Z}/6$, $2 \cdot 3 = 0$, nên $2$ và $3$ là các ước của không. Trong $M_2(\mathbb{R})$, $E_{12}E_{12} = 0$. Trong $C[0, 1]$, hai hàm $f$ và $g$ với giá rời nhau là các ước của không. Trong $\mathbb{Z} \times \mathbb{Z}$, $(1, 0)(0, 1) = (0, 0)$. Các vành $\mathbb{Z}$, $\mathbb{Z}[i]$ và mọi trường không có ước của không.

Một phần tử khả nghịch không bao giờ là ước của không. Thật vậy, cho $a$ khả nghịch với $ab = 0$. Khi đó $b = a^{-1}ab = a^{-1}0 = 0$, và trường hợp $ba = 0$ cũng vậy. Vậy các phần tử khả nghịch và các ước của không là hai tập rời nhau gồm các phần tử khác không. Trong $\mathbb{Z}$ chúng không phủ hết các phần tử khác không: $2$ không khả nghịch cũng không là ước của không. Trong $\mathbb{Z}/n$ thì chúng phủ hết.

::: proposition prop:rng-zn-unit-or-zero-divisor (Phần tử khả nghịch và ước của không của Z/n)
Cho $n \geq 2$, và cho $a$ là một phần tử khác không của $\mathbb{Z}/n$. Nếu $\gcd(a, n) = 1$, thì $a$ khả nghịch. Nếu $\gcd(a, n) > 1$, thì $a$ là một ước của không. Vậy mỗi phần tử khác không của $\mathbb{Z}/n$ là phần tử khả nghịch hoặc ước của không, và không đồng thời là cả hai.
:::

::: proof
Nếu $\gcd(a, n) = 1$, thì theo định lý Bézout (@thm:bezout) có các số nguyên $s$ và $t$ với $sa + tn = 1$. Vậy $sa = 1$ trong $\mathbb{Z}/n$, và $a$ khả nghịch. Nếu $d = \gcd(a, n) > 1$, đặt $b = n/d$. Khi đó $0 < b < n$, nên $b \neq 0$ trong $\mathbb{Z}/n$. Nhưng $ab = (a/d)n$ là một bội của $n$, nên $ab = 0$ trong $\mathbb{Z}/n$, và $a$ là một ước của không. Một phần tử khả nghịch không là ước của không, như ta đã thấy ở trên.
:::

::: lean prop:rng-zn-unit-or-zero-divisor
:::

Vậy $\mathbb{Z}/n$ có $\varphi(n)$ phần tử khả nghịch và $n - 1 - \varphi(n)$ ước của không. @fig:rng-units-zn vẽ hai loại này với mỗi $n$ tới $30$. Các hàng của số nguyên tố không có ước của không: với số nguyên tố $p$, mọi phần tử khác không của $\mathbb{Z}/p$ đều khả nghịch, và $\mathbb{Z}/p$ là trường $\mathbb{F}_p$ của A1. Trong hàng của $n$, cột của $a$ là một ước của không đúng khi $a$ có chung một thừa số nguyên tố với $n$, nên mỗi thừa số nguyên tố $p$ của $n$ đánh dấu các cột $p, 2p, 3p, \dots$.

::: figure fig:rng-units-zn {fig=a4-rng-units-zn width=0.8}
Các phần tử của $\mathbb{Z}/n$ với $n = 2, 3, \dots, 30$, mỗi $n$ một hàng, với phần tử $a$ ở cột $a$. Các phần tử khả nghịch có màu nhạt hơn, các ước của không có màu đậm hơn, và cột của $0$ có màu thứ ba. Các hàng của các số nguyên tố $n = 2, 3, 5, \dots, 29$ không có ước của không.
:::

## Phân loại các phần tử của Z/n

Chứng minh của @prop:rng-zn-unit-or-zero-divisor cho nhiều hơn câu trả lời. Thuật toán Euclid mở rộng của tập sách đi kèm về chứng minh (@thm:euclid-algorithm) tìm $s$ với $sa + tn = \gcd(a, n)$, và khi ước chung lớn nhất bằng $1$, $s$ là nghịch đảo của $a$. Một chương trình có thể phân loại mọi phần tử của $\mathbb{Z}/n$ theo cách này, cùng với các phần tử lũy linh và lũy đẳng của tiểu mục sau.

::: algorithm alg:rng-classify (Các phần tử của Z/n theo loại)
1. với mỗi $a = 0, 1, \dots, n - 1$
2. | tìm $g = \gcd(a, n)$ và $s, t$ với $sa + tn = g$ bằng thuật toán Euclid mở rộng
3. | nếu $g = 1$, đánh dấu $a$ là phần tử khả nghịch với nghịch đảo $s \bmod n$
4. | nếu $a \neq 0$ và $ab = 0$ với một $b$ nào đó mà $0 < b < n$, đánh dấu $a$ là ước của không
5. | nếu $a^n = 0$, đánh dấu $a$ là lũy linh
6. | nếu $a^2 = a$, đánh dấu $a$ là lũy đẳng
7. trả về các dấu
:::

Gói `zn` viết một phần tử của $\mathbb{Z}/n$ như một `int` trong $0, 1, \dots, n - 1$. Nghịch đảo đến từ thuật toán Euclid mở rộng:

```go file=examples/A4/zn/zn.go region=inverse
g, s, _ := ExtGCD(r.Norm(a), r.N) // s*a + t*n = g
if g != 1 {
    return 0, false // a is not a unit
}
return r.Norm(s), true // s*a = 1 - t*n = 1 in Z/n
```

Vòng lặp qua các phần tử theo các bước của thuật toán:

```go file=examples/A4/zn/zn.go region=classify
for a := 0; a < r.N; a++ {
    k := Kind{Elem: a}
    k.Inverse, k.Unit = r.Inverse(a)
    for b := 1; b < r.N && a != 0; b++ {
        if r.Mul(a, b) == 0 {
            k.ZeroDivisor = true // a b = 0 with a, b nonzero
            break
        }
    }
    k.Nilpotent = r.Pow(a, r.N) == 0 // a^m = 0 for some m <= n
    k.Idempotent = r.Mul(a, a) == a
    out[a] = k
}
```

Bước 4 thử mọi $b$, tốn $n$ phép nhân cho mỗi $a$, nên cả vòng lặp tốn khoảng $n^2$ phép nhân. Theo @prop:rng-zn-unit-or-zero-divisor, phép thử “$a \neq 0$ và $g > 1$” cho cùng câu trả lời chỉ với một lần tính ước chung lớn nhất. Chương trình giữ phép thử chậm, và các bài kiểm thử của nó kiểm tra rằng hai câu trả lời trùng nhau với mọi $n \leq 100$. Bước 5 chỉ cần lũy thừa $a^n$: nếu $a^m = 0$ với một $m$ nào đó, thì $a^m = 0$ với một $m \leq n$ nào đó, như @exr:rng-nilpotents-zn chỉ ra. Lũy thừa $a^n$ tốn khoảng $\log_2 n$ phép nhân nhờ bình phương liên tiếp.

Ví dụ, trong $\mathbb{Z}/26$ thuật toán tìm được $s = -11$ với $a = 7$, vì $-11 \cdot 7 + 3 \cdot 26 = 1$. Vậy $7^{-1} = -11 = 15$, và quả thật $7 \cdot 15 = 105 = 4 \cdot 26 + 1$.

## Phần tử lũy linh và phần tử lũy đẳng

::: definition def:rng-nilpotent (Phần tử lũy linh)
Một phần tử $a$ của một vành $R$ là một **phần tử lũy linh** khi $a^m = 0$ với một số nguyên $m \geq 1$ nào đó.
:::

::: lean def:rng-nilpotent
:::

::: definition def:rng-idempotent (Phần tử lũy đẳng)
Một phần tử $e$ của một vành $R$ là một **phần tử lũy đẳng** khi $e^2 = e$.
:::

::: lean def:rng-idempotent
:::

Phần tử $0$ lũy linh, và $0$ và $1$ lũy đẳng trong mọi vành. Một phần tử lũy linh khác không $a$ là một ước của không: nếu $m$ là số mũ nhỏ nhất với $a^m = 0$, thì $m \geq 2$ và $a \cdot a^{m-1} = 0$ với $a^{m-1} \neq 0$. Một phần tử lũy đẳng $e$ khác $0$ và $1$ cũng là một ước của không, vì $e(1 - e) = e - e^2 = 0$, và $1 - e \neq 0$.

Trong $M_2(\mathbb{R})$ ma trận $E_{12}$ lũy linh, và mọi ma trận tam giác trên ngặt của A1 cũng vậy. A2 đã nghiên cứu các [[nilpotent-operator|toán tử lũy linh]], mà ma trận của chúng là các phần tử lũy linh của $M_n(F)$. Ma trận đường chéo $E_{11}$ lũy đẳng, và mọi phép chiếu của A1 cũng vậy. Trong vành các tập con của một tập, mọi phần tử đều lũy đẳng.

::: example ex:rng-nilpotent-zn (Phần tử lũy linh và lũy đẳng của Z/n)
Trong $\mathbb{Z}/12$, các phần tử lũy linh là $0$ và $6$. Thật vậy $6^2 = 36 = 0$. Ngược lại, nếu $12$ chia hết $a^m$, thì $2$ và $3$ chia hết $a$ theo bổ đề Euclid (@thm:euclid-lemma), nên $6$ chia hết $a$. Các phần tử lũy đẳng là $0, 1, 4, 9$, vì $4^2 = 16 = 4$ và $9^2 = 81 = 9$. Tổng quát, $a$ lũy linh trong $\mathbb{Z}/n$ đúng khi mọi thừa số nguyên tố của $n$ chia hết $a$. @fig:rng-nilpotent cho thấy $\mathbb{Z}/12$, $\mathbb{Z}/36$ và $\mathbb{Z}/72$, trong đó các phần tử lũy linh là các bội của $6$. Số lượng của chúng là $2$, $6$ và $12$, và mỗi vành này có $4$ phần tử lũy đẳng.
:::

::: figure fig:rng-nilpotent {fig=a4-rng-nilpotent width=1.0}
Các phần tử lũy linh và lũy đẳng của $\mathbb{Z}/n$, với các phần tử xếp thành hàng mười hai. Bên trái: $\mathbb{Z}/12$. Ở giữa: $\mathbb{Z}/36$. Bên phải: $\mathbb{Z}/72$. Các phần tử lũy linh tô đậm, và chúng là các bội của $6$, nằm trong hai cột. Các phần tử lũy đẳng được khoanh tròn: $0, 1, 4, 9$ trong $\mathbb{Z}/12$, $0, 1, 9, 28$ trong $\mathbb{Z}/36$ và $0, 1, 9, 64$ trong $\mathbb{Z}/72$.
:::

## Trường và vành chia

Một [[field]] là một vành giao hoán với $1 \neq 0$ trong đó mọi phần tử khác không đều khả nghịch. Đây là định nghĩa của A1 (@def:field) trong ngôn ngữ vành. Khi bỏ tính giao hoán, ta được một lớp rộng hơn.

::: definition def:rng-division-ring (Vành chia)
Một **vành chia** là một vành với $1 \neq 0$ trong đó mọi phần tử khác không đều khả nghịch.
:::

::: lean def:rng-division-ring
:::

Một trường là một vành chia giao hoán. Một vành chia không có ước của không, vì các phần tử khác không của nó khả nghịch. Các quaternion $\mathbb{H}$ là một vành chia không phải là trường, theo @eq:rng-quaternion-norm. Một số sách gọi vành chia là thể.

Mọi trường hữu hạn $\mathbb{F}_p$ đều giao hoán, và mọi vành chia hữu hạn cũng vậy. Đây là định lý Wedderburn năm 1905, và @exr:rng-wedderburn chứng minh nó bằng phương trình lớp của A3. Vậy một vành chia không giao hoán, như $\mathbb{H}$, phải vô hạn.

::: check chk:rng-units
1. Liệt kê các phần tử khả nghịch của $\mathbb{Z}/15$ cùng nghịch đảo của chúng, và liệt kê các ước của không của nó.
2. Tìm nghịch đảo của $5$ trong $\mathbb{Z}/17$ bằng thuật toán Euclid mở rộng.
3. Tìm các phần tử lũy linh và lũy đẳng của $\mathbb{Z}/8$ và của $\mathbb{Z}/10$.
4. $(1, 1)$ có là phần tử khả nghịch của $\mathbb{Z} \times \mathbb{Z}$ không? Còn $(2, 1)$? $(2, 0)$ có là ước của không không?
:::

## Số nguyên modulo n trong lý thuyết số {#sec:rng-units-link link=T1}

Tập sách lý thuyết số gặp $\mathbb{Z}/n$ như một vành từ sớm, trong chương đầu tiên của nó (@def:zn-ring). Nó chứng minh sự phân đôi của @prop:rng-zn-unit-or-zero-divisor thành hai phần: các [[unit-mod-n|phần tử khả nghịch modulo n]] là các lớp nguyên tố cùng nhau với $n$ (@prop:zn-unit-iff-coprime), và các [[zero-divisor-mod-n|ước của không modulo n]] là các lớp khác không còn lại (@prop:zn-zero-divisor-gcd). Tập sách đó sau đó dùng nhóm các phần tử khả nghịch cho các định lý Fermat và Euler. Ở đây cùng các sự kiện đó là ví dụ đầu tiên của một khuôn mẫu chung trong các vành.
