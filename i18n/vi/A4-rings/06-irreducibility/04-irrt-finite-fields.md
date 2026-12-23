---
title: Đa thức bất khả quy trên trường hữu hạn
source: content/A4-rings/06-irreducibility/04-irrt-finite-fields.md
source_hash: "46cf4758"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{F}_p$ có đúng $p^n$ đa thức monic bậc $n$, vì mỗi hệ số trong $n$ hệ số dưới hệ số cao nhất có thể nhận $p$ giá trị. Vậy ta có thể hỏi có bao nhiêu đa thức trong số đó bất khả quy. Gauss đã tìm ra câu trả lời. Nó đến từ một đa thức, $x^{p^n} - x$, chứa mọi đa thức monic bất khả quy có bậc chia hết $n$, mỗi đa thức đúng một lần.

## Phép đếm

Viết $N_p(n)$ cho **số đa thức bất khả quy** trên $\mathbb{F}_p$ là monic bậc $n$. Trên $\mathbb{F}_2$ các giá trị đầu tiên dễ liệt kê:

- bậc 1: $x$ và $x + 1$, nên $N_2(1) = 2$;
- bậc 2: chỉ có $x^2 + x + 1$, nên $N_2(2) = 1$;
- bậc 3: $x^3 + x + 1$ và $x^3 + x^2 + 1$, nên $N_2(3) = 2$;
- bậc 4: $x^4 + x + 1$, $x^4 + x^3 + 1$ và $x^4 + x^3 + x^2 + x + 1$, nên $N_2(4) = 3$.

Một đa thức bậc ba bất khả quy khi và chỉ khi nó không có nghiệm, theo @thm:irrt-degree-three, và một đa thức bậc bốn bất khả quy khi và chỉ khi nó không có nghiệm và không chia hết cho $x^2 + x + 1$. @fig:irrt-f2-tree cho thấy mọi đa thức monic bậc không quá 4 trên $\mathbb{F}_2$, với các đa thức bất khả quy được đánh dấu.

::: figure fig:irrt-f2-tree {fig=a4-irrt-f2-tree width=0.98}
Các đa thức monic bậc 1 đến 4 trên $\mathbb{F}_2$, xếp thành một cây. Mỗi đa thức được viết bằng các hệ số của nó từ trên xuống, nên $10011$ là $x^4 + x + 1$. Hai con của $f$ là $xf$ và $xf + 1$. Các đa thức bất khả quy được vẽ bằng hình tròn tô đặc. Cột $n$ có $2^n$ đa thức và $N_2(n)$ hình tròn tô đặc: 2, 1, 2 và 3.
:::

## Đa thức có các nghiệm là cả một trường

Sự kiện chính là một phân tích. Chứng minh của nó dùng đạo hàm hình thức của một đa thức trên một trường $F$: với $f = \sum a_i x^i$, đặt $Df = \sum i a_i x^{i - 1}$. Điều này không cần giới hạn. Đạo hàm là tuyến tính, và quy tắc đạo hàm của tích $D(fg) = (Df) g + f (Dg)$ đúng. Cả hai vế của quy tắc đạo hàm của tích đều tuyến tính theo $f$ và theo $g$, nên chỉ cần kiểm tra nó với $f = x^i$ và $g = x^j$, khi đó cả hai vế đều bằng $(i + j) x^{i + j - 1}$.

::: lemma lem:irrt-squarefree (Một nhân tử bình phương chia hết đạo hàm)
Cho $F$ là một trường và $f, g \in F[x]$. Nếu $g^2$ chia hết $f$, thì $g$ chia hết $Df$.
:::

::: proof
Viết $f = g^2 h$. Theo quy tắc đạo hàm của tích, $Df = 2g(Dg)h + g^2 Dh = g \cdot (2(Dg)h + g Dh)$.
:::

::: lean lem:irrt-squarefree
:::

::: proposition prop:irrt-frobenius-product (Các nhân tử của $x^{p^n} - x$)
Cho $p$ là một số nguyên tố và $n \geq 1$. Trong $\mathbb{F}_p[x]$,
$$ x^{p^n} - x = \prod g , $$
trong đó $g$ chạy qua mọi đa thức monic bất khả quy trên $\mathbb{F}_p$ có bậc chia hết $n$, mỗi đa thức lấy một lần.
:::

::: proof
Cho $F = x^{p^n} - x$. Có ba bước.

*Không có nhân tử bình phương.* Giả sử $g^2 \mid F$ với $\deg g \geq 1$. Theo @lem:irrt-squarefree, $g$ chia hết $DF = p^n x^{p^n - 1} - 1$. Nhưng $p^n = 0$ trong $\mathbb{F}_p$, nên $DF = -1$, và không đa thức bậc ít nhất 1 nào chia hết $-1$.

*Mỗi g có bậc chia hết n đều chia hết F.* Cho $g$ là đa thức monic bất khả quy bậc $d$. Theo @thm:rquo-adjoin-root, $K = \mathbb{F}_p[x]/(g)$ là một trường, và mỗi phần tử viết được thành $c_0 + c_1 \alpha + \dots + c_{d-1}\alpha^{d-1}$ theo đúng một cách, với $c_i$ trong $\mathbb{F}_p$ và $\alpha$ là lớp của $x$. Vậy $K$ có $p^d$ phần tử, và nhóm các phần tử khác không của nó có $p^d - 1$ phần tử. Theo Lagrange (@cor:cos-order-divides), $\beta^{p^d - 1} = 1$ với mọi $\beta \neq 0$ trong $K$. Vậy $\beta^{p^d} = \beta$ với mọi $\beta$ trong $K$, kể cả $\beta = 0$. Theo ngôn ngữ ánh xạ Frobenius, $\operatorname{Fr}^d$ là ánh xạ đồng nhất của $K$. Nếu $d \mid n$, thì $\operatorname{Fr}^n = (\operatorname{Fr}^d)^{n/d}$ cũng là ánh xạ đồng nhất. Vậy $\alpha^{p^n} = \alpha$, tức là lớp của $F$ trong $K$ bằng $0$, và $g \mid F$.

*Mỗi nhân tử bất khả quy của F có bậc chia hết n.* Cho $g$ là một nhân tử monic bất khả quy bậc $d$ của $F$, và cho $K$ và $\alpha$ như trên. Khi đó $\alpha^{p^n} = \alpha$. Ánh xạ $\operatorname{Fr}^n$ là một đồng cấu vành (@prop:idom-frobenius-hom), và nó giữ cố định mỗi $c$ trong $\mathbb{F}_p$, vì $c^p = c$ (@cor:idom-fermat). Nó cũng giữ cố định $\alpha$, nên nó giữ cố định mọi $c_0 + c_1 \alpha + \dots + c_{d-1}\alpha^{d-1}$. Vậy $\operatorname{Fr}^n$ là ánh xạ đồng nhất của $K$, và $\operatorname{Fr}^d$ cũng vậy. Chia: $n = qd + r$ với $0 \leq r < d$. Khi đó $\operatorname{Fr}^r = \operatorname{Fr}^n \circ (\operatorname{Fr}^d)^{-q}$ cũng là ánh xạ đồng nhất, nên mọi $p^d$ phần tử của $K$ đều là nghiệm của $x^{p^r} - x$. Nếu $r \geq 1$, đa thức này có bậc $p^r < p^d$, và nó có không quá $p^r$ nghiệm (@thm:pring-roots). Vậy $r = 0$, và $d \mid n$.

Đa thức $F$ là monic, nên nó là tích các nhân tử monic bất khả quy của nó (@prop:minp-unique-factorization). Theo ba bước trên, đó đúng là các đa thức monic bất khả quy $g$ có bậc chia hết $n$, mỗi đa thức một lần.
:::

Với $p = 2$ và $n = 3$ mệnh đề nói rằng
$$ x^8 - x = x (x + 1)(x^3 + x + 1)(x^3 + x^2 + 1) , $$
và quả thật tổng các bậc bằng $1 + 1 + 3 + 3 = 8$. Đa thức bậc hai bất khả quy $x^2 + x + 1$ không xuất hiện, vì $2 \nmid 3$.

## Công thức Gauss

::: theorem thm:irrt-count (Số đa thức bất khả quy theo Gauss)
Với mọi số nguyên tố $p$ và mọi $n \geq 1$,
$$ \sum_{d \mid n} d \, N_p(d) = p^n . $$
:::

::: proof
So sánh bậc của hai vế trong @prop:irrt-frobenius-product. Vế trái có bậc $p^n$. Ở vế phải, mỗi ước $d$ của $n$ góp $N_p(d)$ nhân tử bậc $d$.
:::

Đồng nhất thức này xác định $N_p(n)$ từ các giá trị tại các ước thực sự của $n$, nên nó cho một công thức truy hồi. Đó là **công thức Gauss**. Một số trường hợp:

- $N_p(1) = p$, các đa thức $x - c$;
- $N_p(2) = (p^2 - p)/2$;
- $N_p(\ell) = (p^\ell - p)/\ell$ với một số nguyên tố $\ell$, vì các ước của $\ell$ là $1$ và $\ell$;
- $N_p(4) = (p^4 - p^2)/4$, vì $p^4 = N_p(1) + 2N_p(2) + 4N_p(4)$ và $N_p(1) + 2N_p(2) = p^2$.

Dòng thứ ba lại chứa định lý nhỏ Fermat: $N_p(\ell)$ là một số nguyên, nên $\ell$ chia hết $p^\ell - p$. Phép nghịch đảo Möbius biến công thức truy hồi thành một công thức tường minh (@exr:irrt-count-formula).

::: corollary cor:irrt-exists (Đa thức bất khả quy ở mọi bậc)
Với mọi số nguyên tố $p$ và mọi $n \geq 1$,
$$ \frac{p^n - p^{\lfloor n/2 \rfloor + 1}}{n} < N_p(n) \leq \frac{p^n}{n} . $$
Nói riêng $N_p(n) \geq 1$, và có một trường với $p^n$ phần tử.
:::

::: proof
Cận trên đúng vì mọi số hạng của tổng trong @thm:irrt-count đều ít nhất bằng $0$. Mọi ước thực sự $d$ của $n$ đều không quá $m = \lfloor n/2 \rfloor$, và $d N_p(d) \leq p^d$ theo cận trên cho $d$. Vậy
$$ p^n - n N_p(n) = \sum_{d \mid n,\, d < n} d \, N_p(d) \leq \sum_{d=1}^{m} p^d = \frac{p^{m+1} - p}{p - 1} < p^{m + 1} . $$
Đây là cận dưới. Vì $m + 1 \leq n$, cận dưới ít nhất bằng $0$, nên $N_p(n) \geq 1$. Với một đa thức bất khả quy $g$ bậc $n$, trường $\mathbb{F}_p[x]/(g)$ có $p^n$ phần tử.
:::

Vậy gần như đúng một tỉ lệ $1/n$ các đa thức monic bậc $n$ là bất khả quy. @fig:irrt-count so sánh $N_2(n)$ với $2^n/n$. Có một sự tương tự với các số nguyên tố. Một số có $n$ chữ số là số nguyên tố với xác suất khoảng $1/(n \ln 10)$, theo định lý số nguyên tố, và một đa thức bậc $n$ bất khả quy với xác suất khoảng $1/n$. Với đa thức, số hạng sai số nhỏ và dễ chứng minh.

::: figure fig:irrt-count {fig=a4-irrt-count width=0.9}
Số $N_2(n)$ các đa thức monic bất khả quy bậc $n$ trên $\mathbb{F}_2$ với $n = 1, \dots, 12$, vẽ thành các chấm, bên cạnh đường cong $2^n/n$, trên thang lôgarit. Các giá trị là $2, 1, 2, 3, 6, 9, 18, 30, 56, 99, 186, 335$. Từ $n = 5$ trở đi, khó phân biệt các chấm với đường cong.
:::

## Đếm bằng tìm kiếm

Một chương trình có thể đếm các đa thức bất khả quy bằng cách kiểm tra từng đa thức monic bằng @alg:irrt-finite-field. Cách này chậm, vì nó kiểm tra $p^n$ đa thức, nhưng nó không phụ thuộc vào lý thuyết, và nó kiểm chứng công thức.

::: algorithm alg:irrt-count (Đếm các đa thức monic bất khả quy bậc n)
1. đặt $N = 0$
2. với mỗi $f$ trong $p^n$ đa thức monic bậc $n$ trên $\mathbb{F}_p$
3. | nếu $f$ bất khả quy theo @alg:irrt-finite-field, cộng 1 vào $N$
4. trả về $N$
:::

```go file=examples/A4/irreducible/irreducible.go region=count
// CountIrreducible returns the number of monic irreducible polynomials of
// degree n over F_p, by testing each of the p^n monic polynomials.
func CountIrreducible(p, n int) int {
    count := 0
    for _, f := range Monics(p, n) {
        if IsIrreducibleFp(f) {
            count++
        }
    }
    return count
}

// GaussCount returns the same number by Gauss's formula, in the form
// p^n = sum of d N(d) over the divisors d of n: N(n) is p^n minus the
// terms of the proper divisors, divided by n.
func GaussCount(p, n int) int {
    pw := func(k int) int {
        r := 1
        for i := 0; i < k; i++ {
            r *= p
        }
        return r
    }
    s := pw(n)
    for d := 1; d < n; d++ {
        if n%d == 0 {
            s -= d * GaussCount(p, d)
        }
    }
    return s / n
}
```

Các bài kiểm thử của gói so sánh hai hàm với $p = 2$ và $n \leq 10$, với $p = 3$ và $n \leq 6$, với $p = 5$ và $n \leq 4$, và với $p = 7$ và $n \leq 3$. Chúng trùng nhau trong mọi trường hợp. Chẳng hạn, có $N_3(3) = (27 - 3)/3 = 8$ đa thức bậc ba monic bất khả quy trên $\mathbb{F}_3$.

::: check chk:irrt-finite-fields
1. Tính $N_3(2)$ và $N_5(2)$, và liệt kê các đa thức bậc hai monic bất khả quy trên $\mathbb{F}_3$.
2. Tính $N_2(6)$ từ công thức.
3. Phân tích $x^4 - x$ trên $\mathbb{F}_2$, và kiểm tra @prop:irrt-frobenius-product với $n = 2$.
4. Vì sao $x^9 - x$ trên $\mathbb{F}_3$ không chia hết cho $x^3 - x + 1$?
:::
