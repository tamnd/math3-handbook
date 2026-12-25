---
title: "Bổ đề Siegel"
source: content/T8-diophantine-approximation/05-gelfond-schneider/03-dgsc-siegel.md
source_hash: "fb0f1ae9"
translator: agent
reviewed_by: ""
---

Một hệ $M$ phương trình tuyến tính với $N > M$ ẩn và hệ số nguyên có một nghiệm nguyên khác không. Nghiệm đó phải lớn đến mức nào? Các công thức của đại số tuyến tính cho các định thức cỡ $M \times M$ của các hệ số. Nếu $N$ lớn hơn $M$ nhiều, thì có những nghiệm tốt hơn hẳn. Để tìm chúng, ta không giải hệ. Ta đếm.

## Phép đếm

Lấy phương trình $3x - 2y = 0$ và $49$ cặp với $0 \leq x, y \leq 6$. Giá trị $3x - 2y$ là một số nguyên từ $-12$ đến $18$, nên nó nhận nhiều nhất $31$ giá trị. Phải có hai cặp cho cùng một giá trị. Hiệu của chúng là một nghiệm, và cả hai tọa độ của nó có giá trị tuyệt đối không quá $6$. @fig:dgsc-siegel cho thấy điều này. Đây là nguyên lý chuồng bồ câu: một ánh xạ từ một tập hữu hạn đến một tập có ít phần tử hơn thì không đơn ánh.

::: figure fig:dgsc-siegel {fig=t8-dgsc-siegel width=0.9}
Bên trái: $49$ cặp $(x, y)$ với $0 \leq x, y \leq 6$. Bên phải: $31$ số nguyên từ $-12$ đến $18$ có thể là giá trị của $3x - 2y$. Các điểm rỗng, $-11$ và $17$, không phải là giá trị. Các cặp $(0, 0)$ và $(2, 3)$ có cùng giá trị, nên $(2, 3)$ là một nghiệm.
:::

Với $x \in \mathbb{R}^N$, đặt $\lvert x\rvert_\infty = \max_j\lvert x_j\rvert$.

::: lemma lem:dgsc-siegel (Bổ đề Siegel) {lean="none: Mathlib has it for the sup norm as Int.Matrix.exists_ne_zero_int_vec_norm_le"}
Cho $1 \leq M < N$, và cho $A \geq 1$ là một số nguyên. Cho $a_{ij}$ là các số nguyên thỏa mãn $\lvert a_{ij}\rvert \leq A$ với mọi $1 \leq i \leq M$ và $1 \leq j \leq N$. Khi đó có $x \in \mathbb{Z}^N$, $x \neq 0$, sao cho
$$ \sum_{j=1}^Na_{ij}x_j = 0 \quad (1 \leq i \leq M), \qquad \lvert x\rvert_\infty \leq (NA)^{M/(N-M)} . $$ {#eq:dgsc-siegel}
:::

::: proof
Đặt $X = (NA)^{M/(N-M)}$, và cho $B$ là số nguyên lớn nhất với $B \leq X$. Vì $NA \geq 1$, ta có $B \geq 1$. Có $(B+1)^N$ vectơ $x \in \mathbb{Z}^N$ với $0 \leq x_j \leq B$.

Cố định một hàng $i$. Gọi $p_i$ là tổng các hệ số dương của nó, và gọi $-n_i$ là tổng các hệ số âm của nó. Trên hộp gồm các vectơ này, giá trị của hàng nằm giữa $-n_iB$ và $p_iB$. Ta có $p_i + n_i \leq NA$. Vậy hàng nhận nhiều nhất $NAB + 1$ giá trị, và ảnh của hộp có nhiều nhất $(NAB+1)^M$ phần tử. Vì $NA \geq 1$, ta có
$$ (NAB+1)^M \leq (NA)^M(B+1)^M . $$
Mà $B + 1 > X$, nên $(B+1)^{N-M} > (NA)^M$. Do đó $(NAB+1)^M < (B+1)^N$. Vậy có hai vectơ khác nhau của hộp có cùng ảnh. Hiệu $x$ của chúng khác không, nó là nghiệm của hệ, và các tọa độ của nó có giá trị tuyệt đối không quá $B$.
:::

Đây là **bổ đề Siegel**. Siegel dùng nó vào năm 1929 [@siegel1929]. Các hệ số được phép bằng không, và một hệ có mọi hệ số bằng không thì có $A = 1$.

::: example ex:dgsc-two-equations (Hai phương trình với sáu ẩn)
Xét hệ
$$ \begin{aligned} 3x_1 - 7x_2 + 2x_3 + 9x_4 - 4x_5 + x_6 &= 0 , \\ 5x_1 + x_2 - 8x_3 + 2x_4 + 6x_5 - 3x_6 &= 0 . \end{aligned} $$
Ở đây, $M = 2$, $N = 6$ và $A = 9$, nên cận là $54^{2/4} = 7.348\ldots$. Hộp với $B = 7$ có $8^6 = 262144$ điểm. Các hệ số dương và các hệ số âm của hàng thứ nhất có tổng $15$ và $-11$. Vì vậy, các giá trị của hàng này trên hộp nằm trong $26 \cdot 7 + 1 = 183$ số nguyên. Với hàng thứ hai, số đó là $25 \cdot 7 + 1 = 176$. Ảnh có nhiều nhất $183 \cdot 176 = 32208$ điểm. Vậy trung bình khoảng tám vectơ có chung một ảnh.

Bổ đề bảo đảm có một nghiệm với $\lvert x\rvert_\infty \leq 7$. Các nghiệm nhỏ nhất nhỏ hơn nhiều: $x = (-1, -1, 0, 0, 1, 0)$ và vectơ đối của nó là hai nghiệm duy nhất có $\lvert x\rvert_\infty = 1$. Ta kiểm tra rằng $-3 + 7 - 4 = 0$ và $-5 - 1 + 6 = 0$.
:::

Chứng minh không cho phương pháp nhanh nào, vì hộp rất lớn. Chương trình trong `examples/T8/siegel` làm việc với dàn gồm mọi nghiệm. Nó tính một cơ sở, làm cho các vectơ cơ sở ngắn lại, rồi thử mọi tổ hợp có thể ngắn hơn vectơ tốt nhất tìm được cho đến lúc đó:

```go file=examples/T8/siegel/dgsc_smallest.go region=search
// Smallest returns a nonzero integer solution x of the system ax = 0 for which
// the largest |x_j| is as small as possible. There must be more unknowns than
// independent equations, and the coefficients must be small.
func Smallest(a [][]int64) []int64 {
    basis := kernel(a)
    shorten(basis)
    width := widths(basis) // x = sum c_i basis[i] has |c_i| <= width[i] max|x_j|
    best := basis[0]
    for _, b := range basis {
        if size(b) < size(best) {
            best = b
        }
    }
    var try func(i int, x []int64)
    try = func(i int, x []int64) {
        if i == len(basis) {
            if s := size(x); s > 0 && s < size(best) {
                best = x
            }
            return
        }
        limit := floor(new(big.Rat).Mul(width[i], big.NewRat(size(best)-1, 1)))
        for c := -limit; c <= limit; c++ {
            try(i+1, addMul(x, c, basis[i]))
        }
    }
    try(0, make([]int64, len(best)))
    return best
}
```

## Số mũ

Độ lớn của nghiệm phụ thuộc vào số mũ $M/(N - M)$ nhiều hơn là vào $A$. Trong @fig:dgsc-siegel-table, các hệ số được chặn bởi $9$ ở mọi dòng. Với một ẩn dư, cận tăng như $(NA)^M$. Khi số ẩn gấp đôi số phương trình, số mũ là $1$. Đây là trường hợp mà ta dùng trong @sec:dgsc-gelfond. Chương 7 cho dạng chặt của bổ đề, với sự phụ thuộc tốt nhất có thể vào các hệ số.

::: figure fig:dgsc-siegel-table {fig=t8-dgsc-siegel-table width=0.85}
Số mũ $M/(N - M)$ cho năm dạng của một hệ, và cận $(NA)^{M/(N-M)}$ với $A = 9$.
:::

## Hệ số trong một trường số

Trong chứng minh của Gelfond, các hệ số là số nguyên đại số. Ta viết mỗi hệ số theo một cơ sở nguyên, và một phương trình trên $K$ trở thành $d$ phương trình trên $\mathbb{Z}$.

::: corollary cor:dgsc-siegel-number-field (Bổ đề Siegel trong một trường số) {lean="none: Mathlib has a version with another constant, NumberField.house.exists_ne_zero_int_vec_house_le"}
Cho $K \subset \mathbb{C}$ là một trường số bậc $d$ với một cơ sở nguyên $\omega_1, \dots, \omega_d$. Có một hằng số $c_K \geq 1$, chỉ phụ thuộc vào $K$ và vào cơ sở này, với tính chất sau. Cho $A \geq 1$ là số thực, và cho $a_{ij} \in \mathcal{O}_K$ thỏa mãn $\operatorname{house}(a_{ij}) \leq A$ với mọi $1 \leq i \leq M$ và $1 \leq j \leq N$. Xét các phương trình $\sum_ja_{ij}x_j = 0$ với $1 \leq i \leq M$.

1. Nếu $dM < N$, thì chúng có một nghiệm $x \in \mathbb{Z}^N$, $x \neq 0$, với $\lvert x\rvert_\infty \leq (c_KNA)^{dM/(N-dM)}$.
2. Nếu $M < N$, thì chúng có một nghiệm $x \in \mathcal{O}_K^N$, $x \neq 0$, với
$$ \operatorname{house}(x_j) \leq c_K(c_KNA)^{M/(N-M)} \qquad (1 \leq j \leq N) . $$ {#eq:dgsc-siegel-field}
:::

::: proof
*Hằng số.* Gọi $S$ là ma trận có các phần tử $\sigma_k(\omega_l)$. Theo @prop:nrmd-square, $\det(S)^2$ là biệt thức của $K$, và biệt thức này khác không. Vậy $S$ khả nghịch. Cho $c_0 \geq 1$ là một số ít nhất bằng tổng các giá trị tuyệt đối trong mỗi hàng của $S^{-1}$. Gọi $W$ là số lớn nhất trong các số $\operatorname{house}(\omega_l)$. Nó ít nhất là $1$. Ta đặt $c_K = dWc_0$.

Cho $y = y_1\omega_1 + \dots + y_d\omega_d$ với $y_l \in \mathbb{Z}$. Vectơ gồm các số $\sigma_k(y)$ bằng $S$ nhân với vectơ gồm các số $y_l$. Vậy
$$ \lvert y_l\rvert \leq c_0\operatorname{house}(y) \qquad\text{và}\qquad \operatorname{house}(y) \leq dW\max_l\lvert y_l\rvert . $$ {#eq:dgsc-coordinates}

*Phần 1.* Viết $a_{ij} = \sum_la_{ijl}\omega_l$ với các số nguyên $a_{ijl}$. Chúng có giá trị tuyệt đối không quá $c_0A$. Với các số nguyên $x_j$, phương trình $\sum_ja_{ij}x_j = 0$ tương đương với $d$ phương trình $\sum_ja_{ijl}x_j = 0$. Bây giờ áp dụng @lem:dgsc-siegel cho $dM$ phương trình với $N$ ẩn, và lấy số nguyên lớn nhất không vượt quá $c_0A$ làm cận.

*Phần 2.* Viết $x_j = \sum_kx_{jk}\omega_k$ với các ẩn nguyên $x_{jk}$. Các phương trình là $\sum_{j,k}(a_{ij}\omega_k)x_{jk} = 0$. Nhà của các hệ số không quá $AW$. Như trước, ta được $dM$ phương trình trên $\mathbb{Z}$ với $dN$ ẩn, có các hệ số cỡ không quá $c_0AW$. @lem:dgsc-siegel cho một nghiệm với
$$ \lvert x_{jk}\rvert \leq (dNc_0AW)^{dM/(dN-dM)} = (c_KNA)^{M/(N-M)} . $$
Nghiệm này khác không, nên có một $x_j$ khác không. Theo @eq:dgsc-coordinates, $\operatorname{house}(x_j) \leq dW(c_KNA)^{M/(N-M)}$, và $dW \leq c_K$.
:::

Trong phần 2, bậc $d$ không có mặt trong số mũ. Trong phần 1 thì có, và ở đó các ẩn là số nguyên hữu tỉ.

::: check chk:dgsc-siegel
1. @lem:dgsc-siegel cho gì với một phương trình ba ẩn và $A = 100$?
2. Vì sao chứng minh dùng hộp $0 \leq x_j \leq B$ chứ không dùng $-B \leq x_j \leq B$?
3. Tính $c_K$ theo chứng minh cho $K = \mathbb{Q}(\sqrt2)$ với cơ sở $1, \sqrt2$.
:::
