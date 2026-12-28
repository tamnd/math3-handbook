---
title: "Đường cong trên trường hữu hạn"
source: content/G14-cohomology-of-schemes/07-riemann-roch-surfaces/08-rrsf-weil.md
source_hash: "dfa4a838"
translator: agent
reviewed_by: ""
---

Định lý chỉ số là một phát biểu về một mặt. Bây giờ ta dùng nó để đếm điểm trên một đường cong. Trong mục này $q$ là số phần tử của một trường hữu hạn, $\Gamma$ là một đồ thị, và ta viết $H^0$ cho các lát cắt.

## Tích của hai đường cong

Cho $C$ và $C'$ là các đường cong xạ ảnh trơn liên thông trên trường đóng đại số $k$, và đặt $X = C \times_k C'$. Khi đó $X$ là một mặt: nó trơn có số chiều $2$ (@prop:smo-permanence) và xạ ảnh (@prop:prj-segre). Theo công thức Künneth (@thm:cech-kunneth), $H^0(X, \mathcal{O}_X) = k \otimes_k k = k$, nên $X$ liên thông.

Với các điểm đóng $P \in C$ và $P' \in C'$, đặt
$$ F_1 = C \times \{P'\} , \qquad F_2 = \{P\} \times C' . $$
Đây là các thớ của các phép chiếu, nên các lớp của chúng trong $\operatorname{Num} X$ không phụ thuộc vào các điểm (@eq:rrsf-fibres). Hai thớ khác nhau của cùng một phép chiếu thì rời nhau, và $F_1$ gặp $F_2$ tại một điểm, với một lược đồ có độ dài $1$. Do đó
$$ F_1^2 = F_2^2 = 0 , \qquad F_1 \cdot F_2 = 1 . $$ {#eq:rrsf-product-fibres}
Với một ước $D$, các số $D \cdot F_1$ và $D \cdot F_2$ là các bậc của $D$ trên hai nhân tử. Nếu $D$ là đồ thị của một cấu xạ hữu hạn $f : C \to C'$ thì $D \cdot F_2 = 1$, và $D \cdot F_1 = \deg f$ là số điểm trong $f^{-1}(P')$ tính cả bội.

Phát biểu tiếp theo là **bất đẳng thức Castelnuovo-Severi**.

::: proposition prop:rrsf-castelnuovo-severi (Castelnuovo và Severi) {lean="none: Mathlib không có phép ghép cặp giao trên một mặt"}
Cho $D$ là một ước trên $X = C \times_k C'$ với $a = D \cdot F_1$ và $b = D \cdot F_2$. Khi đó $D^2 \leq 2ab$. Đẳng thức xảy ra khi và chỉ khi $D \equiv bF_1 + aF_2$.
:::

::: proof
Đặt $D' = D - bF_1 - aF_2$. Theo @eq:rrsf-product-fibres, $D' \cdot F_1 = a - a = 0$ và $D' \cdot F_2 = b - b = 0$. Vậy $D'$ trực giao với $M = F_1 + F_2$, và $M^2 = 2 > 0$. Theo phần 3 của @cor:rrsf-hodge-inequality, $D'^2 \leq 0$, với đẳng thức chỉ khi $D' \equiv 0$. Bây giờ
$$ D'^2 = D^2 - 2(ab + ab) + 2ab = D^2 - 2ab . $$
:::

Trên mặt bậc hai, mỗi ước có $D^2 = 2ab$, theo @eq:rrsf-quadric. Trên $C \times C$, đường chéo $\Delta$ có $a = b = 1$. Ta sẽ thấy rằng $\Delta^2 = 2 - 2g$, nên với $g \geq 1$, bất đẳng thức là ngặt.

## Đồ thị của ánh xạ Frobenius

Cho $C$ là một đường cong xạ ảnh trơn trên trường $\mathbb{F}_q$ có $q$ phần tử, và giả sử $C$ nguyên hình học. Tập $C(\mathbb{F}_q)$ các điểm có giá trị trong $\mathbb{F}_q$ là hữu hạn, vì $C$ là một lược đồ con đóng của một $\mathbb{P}^n$ nào đó. Tập này có thể có bao nhiêu phần tử?

Gọi $k$ là một bao đóng đại số của $\mathbb{F}_q$. Khi đó $\overline{C} = C \times_{\mathbb{F}_q} \operatorname{Spec} k$ là một đường cong xạ ảnh trơn liên thông trên $k$. Gọi $\varphi : C \to C$ là cấu xạ bằng ánh xạ đồng nhất trên không gian và bằng $s \mapsto s^q$ trên các hàm. Đây là một cấu xạ trên $\mathbb{F}_q$, vì $c^q = c$ với $c \in \mathbb{F}_q$. Ta gọi $F = \varphi \times \operatorname{id} : \overline{C} \to \overline{C}$ là *cấu xạ Frobenius* của $\overline{C}$ trên $k$. Với $C \subset \mathbb{P}^n$, nó biến một điểm đóng $(x_0 : \dots : x_n)$ của $\overline{C}$ thành $(x_0^q : \dots : x_n^q)$. Điểm này lại nằm trên $\overline{C}$, vì các phương trình có hệ số trong $\mathbb{F}_q$.

::: lemma lem:rrsf-frobenius (Cấu xạ Frobenius) {lean="none: Mathlib không có các đường cong trên một trường như các lược đồ cùng với ánh xạ này"}

1. Các điểm đóng cố định của $F$ là các điểm thuộc $C(\mathbb{F}_q)$.
2. Cho $P'$ là một điểm đóng của $\overline{C}$ và $Q = F^{-1}(P')$. Khi đó $F^\ast t$ là lũy thừa bậc $q$ của một phần tử sinh của $\mathfrak{m}_Q$, với mỗi phần tử sinh $t$ của $\mathfrak{m}_{P'}$. Vậy $F^\ast P' = qQ$ có bậc $q$.
:::

::: proof

1. Giả sử $(x_0^q : \dots : x_n^q) = (x_0 : \dots : x_n)$, và giả sử một tọa độ bằng $1$. Khi đó $x_i^q = x_i$ với mọi $i$. Đa thức $x^q - x$ có nhiều nhất $q$ nghiệm trong $k$, nên các nghiệm của nó là các phần tử của $\mathbb{F}_q$.
2. Ánh xạ $F$ là song ánh trên các điểm đóng, vì $x \mapsto x^q$ là một tự đẳng cấu của $k$. Cho $\operatorname{Spec} A \subset C$ là một tập mở afin chứa ảnh của $P'$. Tập này cũng chứa ảnh của $Q$, vì $\varphi$ là ánh xạ đồng nhất trên không gian. Trên $A \otimes_{\mathbb{F}_q} k$ ta có
   $$ F^\ast\Bigl(\sum_i s_i \otimes c_i\Bigr) = \sum_i s_i^q \otimes c_i = \Bigl(\sum_i s_i \otimes c_i^{1/q}\Bigr)^q . $$
   Vậy $F^\ast f = \sigma(f)^q$, trong đó $\sigma = \operatorname{id} \otimes (c \mapsto c^{1/q})$ là một tự đẳng cấu của vành $A \otimes_{\mathbb{F}_q} k$. Một hàm $f$ triệt tiêu tại $P'$ khi và chỉ khi $F^\ast f$, và do đó $\sigma(f)$, triệt tiêu tại $Q$. Vậy $\sigma$ biến iđêan của $P'$ thành toàn bộ iđêan của $Q$, và $\sigma(t)$ sinh ra $\mathfrak{m}_Q$.
:::

Đặt $X = \overline{C} \times_k \overline{C}$, gọi $\Delta$ là đường chéo và $\Gamma$ là ảnh của phép nhúng đóng $(\operatorname{id}, F) : \overline{C} \to X$ (@fig:rrsf-frobenius). Cả hai là các đường cong trên $X$ đẳng cấu với $\overline{C}$.

::: figure fig:rrsf-frobenius {fig=g14-rrsf-frobenius width=0.62}
Đường chéo $\Delta$ và đồ thị $\Gamma$ của cấu xạ Frobenius trên $\overline{C} \times \overline{C}$ với $q = 3$, được vẽ như các đường cong thực $y = x$ và $y = x^3$. Các chấm tượng trưng cho các điểm của $C$ trên $\mathbb{F}_3$. Một thớ nằm ngang $F_1$ gặp $\Gamma$ tại một điểm với bội $3$, và một thớ thẳng đứng $F_2$ gặp $\Gamma$ một lần.
:::

## Cận Weil

Phát biểu tiếp theo là **cận Weil cho đường cong** trên một trường hữu hạn.

::: theorem thm:rrsf-weil-bound (Cận Weil) {lean="none: Mathlib không có định lý như vậy cho các đường cong trên các trường hữu hạn"}
Cho $C$ là một đường cong xạ ảnh trơn, nguyên hình học, có giống $g$ trên $\mathbb{F}_q$, và gọi $N$ là số phần tử của $C(\mathbb{F}_q)$. Khi đó
$$ |N - q - 1| \leq 2g\sqrt{q} . $$ {#eq:rrsf-weil-bound}
:::

Kế hoạch chứng minh có bốn bước.

1. Theo công thức liên hợp, $\Delta^2 = 2 - 2g$ và $\Gamma^2 = q(2 - 2g)$.
2. Các đường cong $\Gamma$ và $\Delta$ cắt nhau tại các điểm của $C(\mathbb{F}_q)$, mỗi điểm với bội $1$. Vậy $\Gamma \cdot \Delta = N$.
3. Bất đẳng thức Castelnuovo-Severi đúng với mọi ước $r\Delta + s\Gamma$. Vậy một dạng toàn phương theo $r$ và $s$ không nhận giá trị âm nào.
4. Biệt thức của dạng này không lớn hơn $0$, và đây chính là cận cần chứng minh.

::: proof
*Bước 1.* Bó $\omega_X$ là $\mathrm{pr}_1^\ast\omega_{\overline{C}} \otimes \mathrm{pr}_2^\ast\omega_{\overline{C}}$ (@prop:smo-locally-free, @lem:smo-det). Bậc của $\omega_{\overline{C}}$ là $2g - 2$, nên $K \equiv (2g - 2)(F_1 + F_2)$ theo @eq:rrsf-fibres. Giống của $\overline{C}$ là $g$, vì đặc trưng Euler không đổi khi mở rộng trường (@prop:sfin-euler). Ta có
$$ \Delta \cdot F_1 = \Delta \cdot F_2 = 1 , \qquad \Gamma \cdot F_1 = q , \qquad \Gamma \cdot F_2 = 1 , $$
trong đó $\Gamma \cdot F_1 = \deg F^\ast P' = q$ là phần 2 của @lem:rrsf-frobenius. Công thức liên hợp cho ta
$$ 2g - 2 = \Delta^2 + 2(2g - 2) , \qquad 2g - 2 = \Gamma^2 + (q + 1)(2g - 2) . $$
Vậy $\Delta^2 = 2 - 2g$ và $\Gamma^2 = q(2 - 2g)$.

*Bước 2.* Các số $\Gamma \cdot F_1$ và $\Delta \cdot F_1$ khác nhau, nên $\Gamma \neq \Delta$. Các điểm đóng chung là các điểm $(P, P)$ với $F(P) = P$. Theo phần 1 của bổ đề, có $N$ điểm như vậy. Cho $t$ là một phần tử sinh của $\mathfrak{m}_P$. Hàm $\mathrm{pr}_1^\ast t - \mathrm{pr}_2^\ast t$ bằng $0$ trên $\Delta$. Thu hẹp của nó lên $\Gamma \cong \overline{C}$ là $t - F^\ast t = t - \sigma(t)^q$. Ở đây $\sigma(t) \in \mathfrak{m}_P$ và $q \geq 2$, nên hàm này sinh ra $\mathfrak{m}_P$. Do đó lược đồ $\Gamma \cap \Delta$ có độ dài $1$ tại $(P, P)$, và $\Gamma \cdot \Delta = N$ theo @prop:rrsf-local.

*Bước 3.* Với các số nguyên $r, s$, đặt $D = r\Delta + s\Gamma$. Khi đó $D \cdot F_1 = r + qs$ và $D \cdot F_2 = r + s$. Theo @prop:rrsf-castelnuovo-severi,
$$ (2 - 2g)r^2 + 2Nrs + q(2 - 2g)s^2 \leq 2(r + qs)(r + s) , $$
và điều này cũng có nghĩa là
$$ g r^2 + (q + 1 - N)rs + gqs^2 \geq 0 . $$ {#eq:rrsf-weil-form}

*Bước 4.* Giả sử $g = 0$. Với $r = 1$ và $s = \pm 1$, ta được $N = q + 1$. Giả sử $g > 0$. Vế trái của @eq:rrsf-weil-form không nhỏ hơn $0$ với mọi số hữu tỉ $r, s$, vì ta có thể nhân với một mẫu số chung, và khi đó điều này đúng với mọi số thực $r, s$. Vậy biệt thức $(q + 1 - N)^2 - 4g^2q$ không lớn hơn $0$.
:::

Số $q + 1$ là số điểm của đường thẳng. Đường cong $\Gamma$ cũng tồn tại cho mỗi lũy thừa của $q$: trên $\mathbb{F}_{q^n}$, số điểm $N_n$ thỏa mãn $|N_n - q^n - 1| \leq 2gq^{n/2}$. Vậy $N_n > 0$ với $n$ đủ lớn.

## Đếm điểm

Cho $p$ là một số nguyên tố lẻ và $f \in \mathbb{F}_p[x]$ là một đa thức bậc lẻ không có nghiệm bội trong $k$. Đường cong $y^2 = f(x)$ có thêm một điểm ở vô cực, như trong Mục 6.1. Với mỗi $x$, phương trình này có $2$, $1$ hoặc $0$ nghiệm $y$. Tiêu chuẩn Euler cho biết trường hợp nào xảy ra: $f(x)^{(p-1)/2}$ là $1$, $0$ hoặc $-1$ trong $\mathbb{F}_p$.

```go file=examples/G14/surfaces/points.go region=points
// Symbol returns 1, 0 or -1 if a is a nonzero square, zero or no square modulo the odd prime p. It computes the power
// of a with the exponent (p-1)/2.
func Symbol(a, p int) int {
    power := 1
    for range (p - 1) / 2 {
        power = power * a % p
    }
    if power == p-1 {
        return -1
    }
    return power
}

// Points counts the points of y^2 = f(x) over the field with p elements, with one point at infinity. The degree of f
// is odd.
func Points(p int, f ...int) int {
    count := 1
    for x := range p {
        count += 1 + Symbol(Value(p, x, f...), p)
    }
    return count
}
```

::: example ex:rrsf-points (Các đường cong nhỏ)

1. Xét $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$. Biệt thức là $-16(4 + 27) = -496 \equiv 4$, nên đường cong là trơn, và $g = 1$. Với $x = 0, 1, 2, 3, 4$, vế phải là $1, 3, 1, 1, 4$. Các bình phương là $0, 1, 4$. Vậy có $2 + 0 + 2 + 2 + 2 = 8$ điểm và thêm điểm ở vô cực, do đó $N = 9$. Cận này cho phép $2 \leq N \leq 10$, vì $2\sqrt{5} = 4.47\dots$.
2. Chương trình tìm $N$ cho nhiều đường cong khác có giống $1$. Với mọi số nguyên tố $5 \leq p \leq 47$, mỗi số nguyên mà cận này cho phép đều xuất hiện (@fig:rrsf-weil).

   | $p$ | $5$ | $5$ | $7$ | $7$ | $11$ | $13$ | $13$ |
   |---|---|---|---|---|---|---|---|
   | $(a, b)$ trong $y^2 = x^3 + ax + b$ | $(1, 1)$ | $(0, 1)$ | $(1, 1)$ | $(1, 0)$ | $(1, 1)$ | $(1, 1)$ | $(0, 1)$ |
   | $N$ | $9$ | $6$ | $5$ | $8$ | $14$ | $18$ | $12$ |
   | $N - p - 1$ | $3$ | $0$ | $-3$ | $0$ | $2$ | $4$ | $-2$ |

3. Đường cong $y^2 = x^5 + 1$ của @ex:rrcv-genus-two có giống $2$ với $p \neq 2, 5$. Trên $\mathbb{F}_3$, $\mathbb{F}_7$, $\mathbb{F}_{11}$ và $\mathbb{F}_{13}$, nó lần lượt có $4$, $8$, $8$ và $14$ điểm. Với $p = 3, 7, 13$, số $5$ nguyên tố cùng nhau với $p - 1$. Vậy $x \mapsto x^5$ là một song ánh của $\mathbb{F}_p$, và $N = p + 1$. Với $p = 11$, các giá trị của $x^5$ là $0$, năm lần $1$ và năm lần $-1$. Các phương trình $y^2 = 1, 2, 0$ lần lượt có $2, 0, 1$ nghiệm, nên $N = 2 + 0 + 5 + 1 = 8$.
4. Cận này có thể đạt được. Đường cong $y^3 + y = x^4$ trên $\mathbb{F}_9$ có giống $3$ và có $28 = 9 + 1 + 2 \cdot 3 \cdot 3$ điểm (@ex:rrcv-artin-schreier).
:::

::: check chk:rrsf-weil

1. Cho $f : C \to C$ là một cấu xạ bậc $d$ trên một đường cong có giống $1$, và $\Gamma_f$ là đồ thị của nó. Tìm $\Gamma_f^2$.
2. Đường cong $y^2 + y = x^3$ là một đường bậc ba trơn trên $\mathbb{F}_4$. Hãy đếm các điểm của nó. Có đạt được cận không?
3. Chứng minh dùng $q \geq 2$ ở chỗ nào và dùng định lý chỉ số ở chỗ nào?
4. Cận này nói gì về số điểm của một đường cong có giống $2$ trên $\mathbb{F}_{17}$? Còn trên $\mathbb{F}_{13}$ thì sao?
:::
