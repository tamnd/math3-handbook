---
title: "Tính các thớ trên các số nguyên bằng máy"
source: content/G13-schemes/04-fibre-products/09-fpr-computing.md
source_hash: "84b0fb43"
translator: agent
reviewed_by: ""
---

## Hình dạng của một thớ

Cho $f \in \mathbb{Z}[x]$ và $X = \operatorname{Spec}\mathbb{Z}[x]/(f)$. Thớ trên $p$ là $\operatorname{Spec}\mathbb{F}_p[x]/(\bar f)$, với $\bar f$ là rút gọn của $f$ modulo $p$. Trong @sec:aff-fibres ta đã tìm các điểm của nó từ các nhân tử bất khả quy của $\bar f$. Thường thì ta chỉ cần hình dạng của thớ: có bao nhiêu điểm có trường thặng dư $\mathbb{F}_{p^d}$ và bội $e$? Các điểm với giá trị trong $\mathbb{F}_{p^d}$ trả lời câu hỏi này mà không cần phân tích thành nhân tử. Các phần tử của $\mathbb{F}_{p^d}$ là các nghiệm của $x^{p^d} - x$, và đa thức này không có nghiệm bội. Vậy $\gcd(\bar f, x^{p^d} - x)$ là tích của các nhân tử bất khả quy monic khác nhau của $\bar f$ có bậc chia hết $d$.

::: algorithm alg:fpr-fibre (Hình dạng của một thớ)
*Đầu vào:* $f \in \mathbb{Z}[x]$ và một số nguyên tố $p$ với $\bar f \ne 0$. *Đầu ra:* với mọi $d$ và $e$, số $n_{d, e}$ các điểm của $\operatorname{Spec}\mathbb{F}_p[x]/(\bar f)$ có trường thặng dư $\mathbb{F}_{p^d}$ và bội $e$.

1. Đặt $g = \bar f$ và $d = 1$.
2. Nếu $g$ là hằng số thì dừng. Tính $x^{p^d}$ modulo $g$ và $h = \gcd(g, x^{p^d} - x)$.
3. Với $e = 1, 2, \dots$, chừng nào $h$ không phải là hằng số: thay $g$ bằng $g/h$, đặt $h' = \gcd(g, h)$ và $n_{d, e} = (\deg h - \deg h')/d$, rồi thay $h$ bằng $h'$.
4. Cộng $1$ vào $d$ và quay lại bước 2.
:::

*Vì sao thuật toán đúng.* Khi bước 2 bắt đầu, $g$ không có nhân tử nào có bậc nhỏ hơn $d$. Vậy $h$ là tích của các nhân tử khác nhau có bậc $d$. Trong bước 3, sau $e$ phép chia, $h'$ là tích của những nhân tử xuất hiện nhiều hơn $e$ lần. Vậy $\deg h - \deg h'$ bằng $d$ nhân với số các nhân tử xuất hiện đúng $e$ lần. Ở cuối bước 3, mọi nhân tử bậc $d$ đã được loại khỏi $g$. Số phép chia nhiều nhất là $\deg f$ với mỗi $d$, và từ $x^{p^{d-1}}$ ta cần khoảng $\log p$ phép nhân modulo $g$ để được $x^{p^d}$.

```go file=examples/G13/fibres/fibres.go region=fibre
g := R.Reduce(f)
x := []int{0, 1}
minusX, frob := []int{0, -1}, x
for d := 1; deg(g) > 0; d++ {
    frob = powMod(R, frob, p, g) // x^(p^d) modulo g
    h := gcd(R, g, R.Add(frob, minusX))
    for e := 1; deg(h) > 0; e++ { // h: the factors of degree d that occur e times or more
        g, _ = R.DivMod(g, h)
        next := gcd(R, g, h)
        if n := (deg(h) - deg(next)) / d; n > 0 {
            out = append(out, Points{Deg: d, Mult: e, N: n})
        }
        h = next
    }
}
```

## Một đa thức bậc ba trên mọi số nguyên tố

Cho $f = x^3 - x - 1$. Chương trình cho các thớ trong @fig:fpr-cubic-fibres.

| $p$ | $x^3 - x - 1$ modulo $p$ | thớ |
| --- | --- | --- |
| $2$ | bất khả quy | một điểm với trường thặng dư $\mathbb{F}_8$ |
| $5$ | $(x - 2)(x^2 + 2x + 3)$ | một điểm với $\mathbb{F}_5$, một điểm với $\mathbb{F}_{25}$ |
| $23$ | $(x - 3)(x - 10)^2$ | hai điểm với $\mathbb{F}_{23}$, một trong hai là điểm kép |
| $59$ | $(x - 4)(x - 13)(x - 42)$ | ba điểm với $\mathbb{F}_{59}$ |

::: figure fig:fpr-cubic-fibres {fig=g13-fpr-cubic-fibres width=1.0}
Lược đồ $\operatorname{Spec}\mathbb{Z}[x]/(x^3 - x - 1)$ trên các số nguyên tố cho đến $59$. Một chấm nhỏ là một điểm với trường thặng dư $\mathbb{F}_p$. Một vòng tròn có ghi số là một điểm với trường thặng dư có bậc bằng số đó. Trên $23$ có một điểm kép.
:::

Trong mọi thớ, tổng các tích của bậc với bội là $3$. Để có một cách nhìn hình học, ta đổi cơ sở của thớ sang $\overline{\mathbb{F}}_p$. Khi đó các bậc thặng dư biến mất. Thớ hình học có ba điểm với $p \ne 23$, và nó không rút gọn với $p = 23$. Đa thức $\bar f$ có một nghiệm kép khi và chỉ khi $p$ chia hết biệt thức của $f$, tức là $4 - 27 = -23$. Trường $\mathbb{F}_p$ là hoàn chỉnh, nên theo @prop:fpr-perfect thớ là rút gọn khi và chỉ khi thớ hình học là rút gọn. Vậy $23$ là số nguyên tố duy nhất có thớ không rút gọn.

Hình dạng nào trong ba hình dạng xuất hiện trên một số nguyên tố $p$? Ta có thể chứng minh rằng không có điều kiện đồng dư nào đối với $p$ trả lời được câu hỏi này; lý do là nhóm Galois $S_3$ không giao hoán. Ta không dùng điều này. Trong @exr:fpr-frequencies bạn sẽ đếm các hình dạng.

## Đếm các điểm với giá trị trong một vành hữu hạn

Với đường tròn, ta đã hỏi về các nghiệm modulo $m$. Đây là một câu hỏi về $C(\mathbb{Z}/m)$, không phải về một thớ. Để thử mọi cặp $(x, y)$ ta cần $m^2$ bước. Sẽ tốt hơn nếu ta sắp xếp theo giá trị của $x^2$.

::: algorithm alg:fpr-count (Các nghiệm của một tổng hai bình phương)
*Đầu vào:* $m \ge 1$. *Đầu ra:* số các cặp $(x, y)$ trong $\mathbb{Z}/m$ với $x^2 + y^2 = 1$.

1. Với mỗi $s \in \mathbb{Z}/m$, gọi $r_s$ là số các $x$ với $x^2 = s$. Một lượt duyệt qua mọi $x$ cho tất cả các $r_s$.
2. Trả về $\sum_s r_s\,r_{1 - s}$.
:::

*Vì sao thuật toán đúng.* Lược đồ $C$ là một tích thớ: các cặp gồm hai điểm của $\mathbb{A}^1_{\mathbb{Z}}$ mà tại đó $x^2$ và $1 - y^2$ bằng nhau. Vậy $C(\mathbb{Z}/m)$ là tích thớ của hai bản sao của tập $\mathbb{Z}/m$ trên $\mathbb{Z}/m$ (@eq:fpr-functor), và ta đếm nó theo từng thớ. Thuật toán cần $2m$ bước.

```go file=examples/G13/fibres/fibres.go region=count
roots := make([]int, m) // roots[s] is the number of x in Z/m with x^2 = s
for x := range m {
    roots[x*x%m]++
}
n := 0
for s := range m {
    n += roots[s] * roots[(1-s+m)%m]
}
return n
```

Các số này chính là các số của bảng trong @sec:fpr-opening. Gọi $N(m)$ là số nghiệm modulo $m$. Theo định lý phần dư Trung Hoa, $N(mn) = N(m)N(n)$ với $m$ và $n$ không có nhân tử chung. Chẳng hạn, $N(12) = N(4)N(3) = 8 \cdot 4 = 32$. Chương trình cũng cho $N(2^k) = 2^{k + 1}$ với $2 \le k \le 11$.

::: check chk:fpr-computing
1. Áp dụng @alg:fpr-fibre bằng tay cho $f = x^4 + 2x^2 + 1$ và $p = 3$.
2. Tìm thớ của $\operatorname{Spec}\mathbb{Z}[x]/(2x - 1)$ trên $2$ và trên $3$.
3. Thớ của $\operatorname{Spec}\mathbb{Z}[x]/(x^3 - x - 1)$ trên $5$ có bao nhiêu điểm với giá trị trong $\mathbb{F}_{125}$? Nó có bao nhiêu điểm với giá trị trong $\mathbb{F}_{25}$?
4. Tìm $N(1000)$ từ các khẳng định ở trên và $N(5^k) = 5^{k - 1}N(5)$.
:::
