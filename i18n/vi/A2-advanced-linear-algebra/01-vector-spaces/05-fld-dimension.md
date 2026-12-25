---
title: Số chiều
source: content/A2-advanced-linear-algebra/01-vector-spaces/05-fld-dimension.md
source_hash: "755fafa9"
translator: agent
reviewed_by: ""
---

A1 đã chứng minh rằng hai cơ sở của một không gian hữu hạn chiều có cùng số vectơ (@thm:dimension-well-defined). Chứng minh dùng bổ đề trao đổi (@thm:exchange), bổ đề này chỉ cộng, trừ và chia cho các vô hướng khác không, nên đúng trên mọi trường. Mục này mở rộng kết quả cho các cơ sở vô hạn, với lực lượng thay cho số vectơ, rồi đếm các không gian con của các không gian trên một trường hữu hạn.

## Hai cơ sở có cùng kích thước

::: theorem thm:fld-dimension-invariant (Tính bất biến của số chiều)
Hai cơ sở bất kỳ của một không gian vectơ có cùng lực lượng.
:::

::: proof
Cho $(b_i)_{i \in I}$ và $(c_j)_{j \in J}$ là hai cơ sở của $V$. Nếu một trong hai cơ sở là hữu hạn thì $V$ hữu hạn chiều, cơ sở kia có không nhiều vectơ hơn theo bổ đề trao đổi, và A1 cho kết quả. Vậy giả sử cả $I$ và $J$ đều vô hạn.

Mỗi $c_j$ là một tổ hợp của hữu hạn $b_i$. Gọi $I_j$ là tập hữu hạn các chỉ số $i$ xuất hiện trong tổ hợp đó. Ta khẳng định rằng hợp của các tập $I_j$ là toàn bộ $I$. Giả sử $i_0$ là một chỉ số nằm ngoài hợp này. Mỗi $c_j$ nằm trong bao tuyến tính của các $b_i$ với $i \neq i_0$. Bao tuyến tính của mọi $c_j$, tức là $V$, cũng vậy, và do đó $b_{i_0}$ cũng vậy. Khi đó $b_{i_0}$ là một tổ hợp của các vectơ khác của cơ sở, mâu thuẫn với tính độc lập tuyến tính.

Vậy $I$ là hợp của các tập hữu hạn $I_j$ với $j$ thuộc $J$. Đánh số các phần tử của mỗi $I_j$ là $1, 2, \dots$. Với mỗi $i$ thuộc $I$, chọn một $j$ sao cho $i$ thuộc $I_j$, và gọi $m$ là số thứ tự của $i$ trong $I_j$. Ánh xạ $i \mapsto (j, m)$ từ $I$ vào $J \times \mathbb{N}$ là đơn ánh, nên lực lượng của $I$ không vượt quá lực lượng của $J \times \mathbb{N}$. Với một tập vô hạn $J$, tập $J \times \mathbb{N}$ có cùng lực lượng với $J$. Với $J$ đếm được, đây là @prop:card-product-countable của F1. Với các tập lớn hơn, đây là một định lý của lý thuyết tập hợp mà chứng minh cũng dùng tiên đề chọn, và ta lấy nó từ đó. Vậy $|I| \le |J|$. Do tính đối xứng, $|J| \le |I|$, và định lý Schröder-Bernstein (@thm:schroeder-bernstein) cho $|I| = |J|$.
:::

::: lean thm:fld-dimension-invariant
:::

Lực lượng chung đó là số chiều $\dim V$ của $V$, như trong @def:dimension. Một không gian là **vô hạn chiều** khi các cơ sở của nó là vô hạn. Khi đó $\dim V$ là một bản số vô hạn: $F[x]$ có số chiều đếm được, bằng lực lượng của $\mathbb{N}$, còn theo @prop:fld-sequences-no-countable-basis không gian $\mathbb{Q}^{\mathbb{N}}$ thì không. Phần lớn tập sách này làm việc trong trường hợp hữu hạn chiều, và ở đó số chiều là một số $n$ và $V$ là một bản sao của $F^n$.

Số chiều phụ thuộc vào trường. Khi xem là một không gian trên $\mathbb{C}$, $\mathbb{C}$ có cơ sở $1$, nên số chiều của nó bằng 1. Khi xem là một không gian trên $\mathbb{R}$, nó có cơ sở $1$, $i$ và số chiều 2. Khi trường đóng vai trò quan trọng, ta viết nó thành chỉ số dưới:
$$ \dim_{\mathbb{C}} \mathbb{C} = 1 , \qquad \dim_{\mathbb{R}} \mathbb{C} = 2 , \qquad \dim_{\mathbb{Q}} \mathbb{Q}(\sqrt{2}) = 2 . $$

## Các số thực trên các số hữu tỉ

Không gian $\mathbb{R}$ trên $\mathbb{Q}$ là vô hạn chiều, và còn hơn thế nữa.

::: proposition prop:fld-r-over-q (Các số thực có số chiều không đếm được trên các số hữu tỉ)
Mọi cơ sở của $\mathbb{R}$ trên $\mathbb{Q}$ đều không đếm được.
:::

::: proof
Giả sử $\mathbb{R}$ có một cơ sở hữu hạn hay đếm được trên $\mathbb{Q}$. Khi đó chứng minh của @prop:fld-sequences-no-countable-basis sẽ chỉ ra rằng $\mathbb{R}$ đếm được. Với mỗi $n$, các tổ hợp của $n$ vectơ đầu tiên lập thành một tập đếm được, và $\mathbb{R}$ sẽ là hợp đếm được của các tập này. Nhưng $\mathbb{R}$ không đếm được theo lập luận đường chéo của Cantor (@thm:cantor-diagonal).
:::

::: lean prop:fld-r-over-q
:::

Hữu hạn số thực chỉ sinh ra một phần nhỏ của $\mathbb{R}$, nhưng phần đó có thể trù mật. @fig:fld-q-span cho thấy điều này với bao tuyến tính của $1$ và $\sqrt{2}$.

::: figure fig:fld-q-span {fig=a2-fld-q-span width=0.95}
Các số $a + b\sqrt{2}$ trong $[0, 1]$ với $a$ và $b$ nguyên và $|b| \le 1$, $3$, $8$ và $20$, mỗi cận cho một hàng. Chúng ngày càng sát nhau hơn. Bao tuyến tính của $1$ và $\sqrt{2}$ trên $\mathbb{Q}$ trù mật trên đường thẳng, nhưng nó đếm được, nên nó bỏ sót hầu hết mọi số thực.
:::

## Đếm không gian con trên một trường hữu hạn

Trên một trường $\mathbb{F}_q$ có $q$ phần tử, không gian $\mathbb{F}_q^n$ là hữu hạn, với $q^n$ vectơ, và ta có thể đếm các không gian con của nó. Các đường thẳng của mặt phẳng trên $\mathbb{F}_3$ là trường hợp đầu tiên: $\mathbb{F}_3^2$ có 4 không gian con có số chiều 1.

::: proposition prop:fld-count-subspaces (Số không gian con) {lean="none: Mathlib không có phép đếm các không gian con có số chiều cho trước của một không gian vectơ hữu hạn, tức hệ số nhị thức Gauss"}
Gọi $q$ là số phần tử của một trường hữu hạn $F$. Số không gian con có số chiều $k$ trong $F^n$ là
$$ \binom{n}{k}_{q} = \frac{(q^n - 1)(q^n - q) \cdots (q^n - q^{k - 1})}{(q^k - 1)(q^k - q) \cdots (q^k - q^{k - 1})} . $$ {#eq:fld-gaussian-binomial}
:::

::: proof
Đếm các danh sách $(v_1, \dots, v_k)$ gồm các vectơ độc lập tuyến tính trong $F^n$ theo hai cách. Trước hết đếm trực tiếp. Vectơ $v_1$ có thể là bất kỳ vectơ nào trong $q^n - 1$ vectơ khác không. Khi $v_1, \dots, v_j$ đã được chọn và độc lập tuyến tính, bao tuyến tính của chúng có $q^j$ vectơ, và $v_{j + 1}$ có thể là bất kỳ vectơ nào nằm ngoài nó, nên có $q^n - q^j$ cách chọn. Điều này cho tử số.

Cách thứ hai, mỗi danh sách độc lập tuyến tính gồm $k$ vectơ là một cơ sở của không gian con mà nó sinh ra, một không gian con có số chiều $k$. Mỗi không gian con có số chiều $k$ là một bản sao của $F^k$, nên theo cùng phép đếm với $n = k$, số cơ sở có thứ tự của nó bằng mẫu số. Vậy số danh sách bằng số không gian con nhân với mẫu số.
:::

Số @eq:fld-gaussian-binomial là [hệ số nhị thức Gauss]{.idx}. Nó là một đa thức theo $q$, và tại $q = 1$ nó trở thành hệ số nhị thức thông thường $\binom{n}{k}$ [@stanley2012, Section 1.7]. Với $n = 4$, $k = 2$ và $q = 2$:
$$ \binom{4}{2}_{2} = \frac{(16 - 1)(16 - 2)}{(4 - 1)(4 - 2)} = \frac{15 \cdot 14}{3 \cdot 2} = 35 . $$
Vậy $\mathbb{F}_2^4$ có 35 mặt phẳng qua gốc tọa độ. Mã Go tính công thức này và kiểm tra nó bằng vét cạn: nó duyệt qua mọi danh sách $k$ vectơ, giữ lại các danh sách có hạng $k$, và đếm các dạng bậc thang rút gọn khác nhau của chúng. Hai danh sách sinh ra cùng một không gian con khi và chỉ khi các ma trận của chúng có cùng dạng rút gọn.

```go file=examples/A2/field/count.go region=gaussian
num, den := int64(1), int64(1)
qn, qk, qi := pow(q, n), pow(q, k), int64(1)
for i := 0; i < k; i++ {
    num *= qn - qi // choices for the next vector of a basis of the subspace
    den *= qk - qi // bases of one subspace of dimension k
    qi *= q
}
return num / den
```

```go file=examples/A2/field/count.go region=count
seen := map[string]bool{}
total := pow(p, n*k) // the number of lists of k vectors in F_p^n
for code := int64(0); code < total; code++ {
    a := make([][]int64, k)
    c := code
    for i := range a { // read the list from the digits of code in base p
        a[i] = make([]int64, n)
        for j := range a[i] {
            a[i][j] = c % p
            c /= p
        }
    }
    r, piv := RREF[int64](f, a)
    if len(piv) == k {
        seen[fmt.Sprint(r)] = true
    }
}
return len(seen)
```

Phép vét cạn xét $q^{nk}$ danh sách, tức là $2^{18}$ danh sách với $q = 2$, $n = 6$ và $k = 3$, trong khi công thức chỉ tốn $k$ bước. Các phép thử so sánh hai cách này với mười một bộ ba $(q, n, k)$.

::: check chk:fld-dimension
1. $\dim_{\mathbb{R}} \mathbb{C}^3$ bằng bao nhiêu? $\dim_{\mathbb{Q}} \mathbb{Q}(\sqrt{2})^2$ bằng bao nhiêu?
2. $\mathbb{F}_2^3$ có bao nhiêu đường thẳng qua gốc tọa độ? Bao nhiêu mặt phẳng?
3. Tập các số $a + b\sqrt{2}$ với $a$ và $b$ hữu tỉ có đếm được không?
:::
