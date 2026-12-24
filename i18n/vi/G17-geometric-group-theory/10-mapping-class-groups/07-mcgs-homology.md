---
title: "Tác động lên đồng điều"
source: content/G17-geometric-group-theory/10-mapping-class-groups/07-mcgs-homology.md
source_hash: "6940723d"
translator: agent
reviewed_by: ""
---

Với $g \geq 2$, tác động lên $H_1$ vẫn cho các ma trận nguyên, nhưng một phần thông tin bị mất.

::: lemma lem:mcgs-transvection (Phép xoắn trên đồng điều) {lean="none: not in Mathlib"}
Cho $a$ là một đường cong có định hướng trong một mặt đóng $S_g$ và $k \in \mathbb{Z}$. Với mỗi $x \in H_1(S_g)$, ta có
$$ (T_a^k)_*(x) = x + k\, (x \cdot a)\, a . $$ {#eq:mcgs-transvection}
:::

::: proof
Cho một đường cong đóng có định hướng đại diện cho $x$. Tại mỗi giao điểm với $a$, phép xoắn chèn thêm $k$ vòng dọc theo $a$. Nếu $a$ cắt $x$ từ phải sang trái, thì giao điểm này được tính là $+1$ trong $x \cdot a$. Khi đó việc rẽ trái đi theo hướng của $a$, nên mỗi vòng cộng thêm $a$. Tại các giao điểm khác, mỗi vòng trừ đi $a$.
:::

Vế phải không đổi nếu ta thay $a$ bởi $-a$. Trên mặt xuyến, công thức này lại cho @eq:mcgs-torus-twists.

Cho $a_1, b_1, \dots, a_g, b_g$ là các đường cong có định hướng trên $S_g$ như trong @fig:mcgs-curves với $b_i \cdot a_i = 1$, và với mọi cặp khác rời nhau. Các lớp của chúng là một cơ sở của $H_1(S_g) = \mathbb{Z}^{2g}$. Một phép đồng phôi bảo toàn định hướng thì bảo toàn dạng $x \cdot y$. Vậy ma trận của nó nằm trong nhóm symplectic $\mathrm{Sp}(2g, \mathbb{Z})$, là nhóm các ma trận nguyên bảo toàn dạng này. Với $g = 1$, nhóm này là $\mathrm{SL}(2, \mathbb{Z})$.

::: theorem thm:mcgs-symplectic (Biểu diễn symplectic) {lean="none: not in Mathlib"}
Đồng cấu $\operatorname{Mod}(S_g) \to \mathrm{Sp}(2g, \mathbb{Z})$, $f \mapsto f_*$, là toàn ánh với mỗi $g \geq 1$.
:::

::: proof
Với $u \in \mathbb{Z}^{2g}$, đặt $\tau_u(x) = x + (x \cdot u)u$. Với một ma trận $M$ trong nhóm symplectic, $M\tau_uM^{-1} = \tau_{Mu}$. Cho $c_i$ là đường cong của @fig:mcgs-chain có lớp $b_i - b_{i+1}$, và cho $\Gamma$ là nhóm được sinh bởi mọi $\tau_{a_i}, \tau_{b_i}, \tau_{c_i}$. Theo @eq:mcgs-transvection, $\Gamma$ nằm trong ảnh. Ta chứng tỏ rằng $\Gamma = \mathrm{Sp}(2g, \mathbb{Z})$. Ta viết một vectơ dưới dạng một danh sách các cặp $(p_i; q_i)$, thay cho $p_ia_i + q_ib_i$.

*Bước 1: nếu các thành phần của $u$ không có ước chung, thì có $\gamma \in \Gamma$ với $\gamma(u) = a_1$.* Các ánh xạ $\tau_{a_i}, \tau_{b_i}$ chỉ tác động lên cặp thứ $i$, như $\mathrm{SL}(2, \mathbb{Z})$. Vậy ta có thể biến mỗi cặp thành $(d; 0)$, với $d \geq 0$ là ước chung lớn nhất của nó. Cho hai cặp kề nhau $i, i + 1$ là $(d; 0)$ và $(d'; 0)$. Khi đó $x \cdot c_i = d' - d$, và $\tau_{c_i}$ biến chúng thành $(d; d' - d)$ và $(d'; d - d')$. Cả hai có ước chung lớn nhất $m = \gcd(d, d')$, nên ta đạt được $(m; 0), (m; 0)$ rồi $(m; 0), (0; m)$. Bây giờ $x \cdot c_i = -m$, và $\tau_{c_i}^{-1}$ cộng thêm $m(b_i - b_{i+1})$. Kết quả là $(m; m), (0; 0)$, rồi $(m; 0), (0; 0)$. Nếu ta làm điều này với $i = g - 1, \dots, 1$, thì chỉ còn lại cặp thứ nhất, và nó là $(1; 0)$.

Vậy $\tau_u = \gamma^{-1}\tau_{a_1}\gamma \in \Gamma$ với mọi vectơ $u$ như thế.

*Bước 2: mỗi $M$ trong nhóm symplectic thuộc $\Gamma$.* Theo bước 1, ta có thể giả sử rằng $M(a_1) = a_1$. Đặt $y = M(b_1)$. Khi đó $y \cdot a_1 = 1$, nên $y = b_1 + pa_1 + dv$, với $v$ là một tổ hợp của các vectơ cơ sở khác mà các hệ số không có ước chung. Vectơ $u = a_1 + v$ có $a_1 \cdot u = 0$ và $y \cdot u = 1$. Vậy $\tau_u^{-d}$ cố định $a_1$ và biến $y$ thành $y - d(a_1 + v) = b_1 + (p - d)a_1$, và $\tau_{a_1}^{d - p}$ biến vectơ này thành $b_1$. Do đó ta có thể giả sử rằng $M$ cố định $a_1$ và $b_1$. Khi đó $M$ bảo toàn không gian sinh bởi các vectơ cơ sở khác, và trên đó nó là symplectic. Ta lặp lại lập luận ở đó. Sau $g$ vòng thì không còn gì.
:::

::: algorithm alg:mcgs-symplectic (Ma trận của các phép xoắn)
**Đầu vào:** giống $g$. **Đầu ra:** các ma trận của $2g + 1$ phép xoắn của Humphries trong cơ sở $a_1, b_1, \dots, a_g, b_g$.

Với mỗi lớp $c$ trong số $b_1$, $b_2$, mọi $a_i$ và mọi $b_i - b_{i+1}$, và với mỗi vectơ cơ sở $x$, tính cột $x + (x \cdot c)c$.
:::

```go file=examples/G17/mapping_class/symplectic.go region=symplectic
// Dot returns the algebraic intersection number in the basis a_1, b_1, ..., a_g, b_g.
func Dot(x, y []int) int {
    s := 0
    for i := 0; i < len(x); i += 2 {
        s += x[i+1]*y[i] - x[i]*y[i+1]
    }
    return s
}

// Twist returns the matrix of the twist about a curve of the class c.
func Twist(c []int) [][]int {
    m := make([][]int, len(c))
    for i := range m {
        m[i] = make([]int, len(c))
    }
    for j := range c {
        e := make([]int, len(c))
        e[j] = 1
        k := Dot(e, c)
        for i := range c {
            m[i][j] = e[i] + k*c[i]
        }
    }
    return m
}
```

Các kiểm thử kiểm tra dạng này và các hệ thức với $g = 2, 3$.

::: definition def:mcgs-torelli (Nhóm Torelli)
**Nhóm Torelli** $\mathcal{I}(S_g)$ là hạt nhân của $\operatorname{Mod}(S_g) \to \mathrm{Sp}(2g, \mathbb{Z})$.
:::

::: example ex:mcgs-torelli (Các phần tử của nhóm Torelli)
Với $g = 1$, nhóm Torelli tầm thường theo @thm:mcgs-torus. Với $g \geq 2$, một đường cong tách cốt yếu $c$, chẳng hạn $s$ trong @fig:mcgs-curves, có lớp $0$. Vậy $T_c \in \mathcal{I}(S_g)$ theo @eq:mcgs-transvection, và $T_c$ có cấp vô hạn. Với $g \geq 3$, có hai đường cong $a, b$ rời nhau và không đẳng luân với nhau, mỗi đường cong đều không tách, nhưng cả hai cùng nhau tách mặt. Với các hướng thích hợp, chúng có cùng lớp. Vậy $T_aT_b^{-1} \in \mathcal{I}(S_g)$, và phần tử này khác $1$ theo @cor:mcgs-twist-facts.
:::

Tiếp nối công trình của Birman, Powell đã chứng tỏ rằng các phần tử này sinh ra nhóm Torelli [@powell1978]. Với $g \geq 3$, các tích $T_aT_b^{-1}$ là đủ, theo Johnson [@johnson1979].

Nhóm $\mathrm{Sp}(2g, \mathbb{Z})$ hữu hạn thặng dư theo @prop:wmet-integer-matrices. Vậy ta có thể phát hiện trong một nhóm hữu hạn mỗi lớp ánh xạ nằm ngoài nhóm Torelli. Grossman đã chứng minh rằng điều này làm được với mọi lớp: $\operatorname{Mod}(S_g)$ hữu hạn thặng dư [@grossman1974]. Chứng minh cần một nghiên cứu tinh tế hơn về tính liên hợp trong $\pi_1(S_g)$. Cùng với @thm:wmet-malcev, ta suy ra rằng $\operatorname{Mod}(S_g)$ là Hopfian.

::: check chk:mcgs-homology
1. Viết ra ma trận của $T_{c_1}$ với $g = 2$.
2. Cho $a$ và $b$ rời nhau và có cùng lớp. Chứng tỏ rằng $T_a$ và $T_b$ tác động như nhau lên đồng điều. Chúng có bằng nhau không?
:::
