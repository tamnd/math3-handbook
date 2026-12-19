---
title: Cơ sở siêu việt và bậc siêu việt
source: content/A5-galois-theory/11-algebraic-closure/05-aclo-bases.md
source_hash: "5b7c44c0"
translator: agent
reviewed_by: ""
---

Một cơ sở của một không gian vectơ là một tập độc lập sinh ra không gian. Một cơ sở siêu việt là một tập độc lập đại số mà trên nó toàn bộ trường là đại số. Mục này chứng minh rằng cơ sở siêu việt tồn tại, rằng mọi cơ sở siêu việt có cùng lực lượng, và tính lực lượng đó trong các ví dụ.

## Cơ sở siêu việt

::: definition def:aclo-basis (Cơ sở siêu việt và bậc siêu việt)
Cho $L/K$ là một mở rộng. Một **cơ sở siêu việt** của $L/K$ là một tập con $B \subseteq L$ độc lập đại số trên $K$ và sao cho $L$ đại số trên $K(B)$. **Bậc siêu việt** của $L/K$, ký hiệu $\operatorname{trdeg}_K L$, là lực lượng của một cơ sở siêu việt.
:::

Định nghĩa của bậc siêu việt chỉ có nghĩa sau @thm:aclo-degree-invariant, định lý chỉ ra rằng mọi cơ sở siêu việt có cùng lực lượng. Một cơ sở siêu việt tách mở rộng thành hai phần (@fig:aclo-tower): một phần siêu việt thuần túy $K(B)/K$ (@def:aclo-pure), đẳng cấu với một trường các hàm hữu tỉ, và một phần đại số $L/K(B)$.

::: figure fig:aclo-tower {fig=a5-aclo-tower width=0.8}
Tháp $K \subseteq K(B) \subseteq L$ cho một cơ sở siêu việt $B$. Trái: trường hợp tổng quát. Phải: $L = \mathbb{Q}(x, y, \sqrt{x^2 + y^2})$ với $B = \{x, y\}$, trong đó $L$ có bậc 2 trên $\mathbb{Q}(x, y)$.
:::

Theo @lem:aclo-adjoin, một tập độc lập đại số $B$ là một cơ sở siêu việt đúng khi không thể thêm phần tử nào vào nó: mọi $t \in L$ đều đại số trên $K(B)$. Vậy một cơ sở siêu việt là một tập độc lập đại số tối đại.

::: theorem thm:aclo-degree-invariant (Cơ sở siêu việt tồn tại và có cùng lực lượng)
Cho $L/K$ là một mở rộng.

1. Cho $S \subseteq T \subseteq L$, với $S$ độc lập đại số trên $K$ và $L$ đại số trên $K(T)$. Khi đó có một cơ sở siêu việt $B$ với $S \subseteq B \subseteq T$. Nói riêng, $L/K$ có một cơ sở siêu việt.
2. Hai cơ sở siêu việt bất kỳ của $L/K$ có cùng lực lượng.
:::

::: proof
1. Cho $P$ là tập các tập độc lập đại số $A$ với $S \subseteq A \subseteq T$, sắp thứ tự theo quan hệ bao hàm. Nó chứa $S$. Hợp của một xích trong $P$ là độc lập, vì một danh sách hữu hạn các phần tử của nó nằm trong một thành viên của xích. Theo bổ đề Zorn (@thm:fld-zorn), $P$ có một phần tử tối đại $B$. Mỗi $t \in T \setminus B$ đều đại số trên $K(B)$, theo @lem:aclo-adjoin và tính tối đại của $B$. Các phần tử của $L$ đại số trên $K(B)$ tạo thành một trường theo @thm:fext-algebraic-subfield. Trường này chứa $T$, nên nó chứa $K(T)$, và $K(T)$ đại số trên $K(B)$. Vì $L$ đại số trên $K(T)$, @thm:fext-algebraic-tower chỉ ra rằng $L$ đại số trên $K(B)$. Với câu cuối, lấy $S = \emptyset$ và $T = L$.

2. Trước hết cho $B = \{b_1, \dots, b_n\}$ là một cơ sở siêu việt hữu hạn, và cho $c_1, \dots, c_m$ là các phần tử phân biệt của một tập độc lập đại số $C$. Ta chỉ ra rằng $m \leq n$.

Ta chứng minh bằng quy nạp theo $k \leq \min(m, n)$ rằng, sau khi đánh số lại các $b_i$, tập $B_k = \{c_1, \dots, c_k, b_{k+1}, \dots, b_n\}$ là một cơ sở siêu việt. Với $k = 0$, nó là $B$. Giả sử điều này đúng với $k < \min(m, n)$. Phần tử $c_{k+1}$ đại số trên $K(B_k)$, và siêu việt trên $K(c_1, \dots, c_k)$, theo @lem:aclo-adjoin. Cho $D \subseteq \{b_{k+1}, \dots, b_n\}$ là một tập nhỏ nhất sao cho $c_{k+1}$ đại số trên $K(c_1, \dots, c_k, D)$. Nó khác rỗng. Đánh số lại để $b_{k+1} \in D$. Theo cách chọn $D$, $c_{k+1}$ siêu việt trên $K(c_1, \dots, c_k, D \setminus \{b_{k+1}\})$. Theo @prop:aclo-exchange, $b_{k+1}$ đại số trên $K(B_{k+1})$.

Vậy mọi phần tử của $B_k$ đều đại số trên $K(B_{k+1})$, và $L$ đại số trên $K(B_{k+1})$ theo lập luận của phần 1. Còn phải chỉ ra rằng $B_{k+1}$ độc lập. Đặt $R = B_{k+1} \setminus \{c_{k+1}\} = B_k \setminus \{b_{k+1}\}$. Nó độc lập, vì là một tập con của $B_k$. Nếu $c_{k+1}$ đại số trên $K(R)$ thì $b_{k+1}$, vốn đại số trên $K(R \cup \{c_{k+1}\})$, sẽ đại số trên $K(R)$, trái với tính độc lập của $B_k$. Vậy $c_{k+1}$ siêu việt trên $K(R)$, và $B_{k+1} = R \cup \{c_{k+1}\}$ độc lập theo @lem:aclo-adjoin.

Nếu $m > n$, phép quy nạp đi tới $k = n$, và $B_n = \{c_1, \dots, c_n\}$ là một cơ sở siêu việt. Khi đó $c_{n+1}$ đại số trên $K(c_1, \dots, c_n)$, trái với tính độc lập của $C$. Vậy $m \leq n$. Do đó mọi tập độc lập có không quá $n$ phần tử. Khi đó mọi cơ sở siêu việt $C$ khác đều hữu hạn với $|C| \leq n$, và theo tính đối xứng, $n \leq |C|$.

Bây giờ cho $B$ và $C$ là các cơ sở siêu việt vô hạn. Mỗi $b \in B$ đại số trên $K(C)$, nên nó đại số trên $K(C_b)$ với một tập hữu hạn $C_b \subseteq C$. Đặt $C' = \bigcup_{b \in B} C_b$. Khi đó $B \subseteq \operatorname{cl}(C')$, nên $L$ đại số trên $K(C')$. Nếu có một $c \in C$ không nằm trong $C'$ thì $c$ sẽ đại số trên $K(C')$, trái với tính độc lập của $C$. Vậy $C = C'$ là một hợp của $|B|$ tập hữu hạn, và $|C| \leq |B| \cdot \aleph_0$ theo @thm:crd-union-bound. Vì $B$ vô hạn, $|B| \cdot \aleph_0 = |B|$ (@prop:crd-max), nên $|C| \leq |B|$. Theo tính đối xứng, $|B| \leq |C|$, và $|B| = |C|$ theo định lý Schröder-Bernstein (@thm:schroeder-bernstein).
:::

Phần 1 nói nhiều hơn sự tồn tại. Mọi tập độc lập đại số đều mở rộng được thành một cơ sở siêu việt, và mọi tập mà trên nó $L$ đại số đều chứa một cơ sở siêu việt. Đây là hai nửa của @thm:fld-basis-exists cho các không gian vectơ.

## Tính bậc

::: example ex:aclo-trdeg (Các bậc siêu việt)
1. $\operatorname{trdeg}_K K(x_1, \dots, x_n) = n$, với cơ sở $\{x_1, \dots, x_n\}$.
2. $L/K$ đại số đúng khi $\operatorname{trdeg}_K L = 0$, với cơ sở rỗng. Vậy $\operatorname{trdeg}_{\mathbb{Q}} \overline{\mathbb{Q}} = 0$ và $\operatorname{trdeg}_{\mathbb{F}_p} \overline{\mathbb{F}}_p = 0$.
3. Cho $L = \mathbb{Q}(x, y, z)$ với $z = \sqrt{x^2 + y^2}$. Khi đó $\{x, y\}$ là một cơ sở siêu việt, vì $z$ là một nghiệm của $Z^2 - x^2 - y^2$ trên $\mathbb{Q}(x, y)$. Vậy $\operatorname{trdeg}_{\mathbb{Q}} L = 2$. Tập $\{x, z\}$ là một cơ sở khác, vì $y$ là một nghiệm của $Y^2 - (z^2 - x^2)$, và $\{y, z\}$ cũng vậy.
4. $\mathbb{Q}(e, e^2) = \mathbb{Q}(e)$ có bậc siêu việt 1, vì $e$ siêu việt theo @prop:aclo-hermite-lindemann.
5. $\mathbb{Q}(e, \pi)$ có bậc siêu việt 1 hoặc 2, và không ai biết là bậc nào.
6. Trường hàm của đường tròn (@prop:aclo-circle) là $\mathbb{Q}(x, y)$ với $x$ siêu việt và $y^2 = 1 - x^2$. Bậc siêu việt của nó là 1, với cơ sở $\{x\}$.
:::

Ví dụ thứ ba xuất hiện dưới nhiều dạng. Nếu $L$ được sinh bởi $n$ phần tử và có bậc siêu việt $n$ thì $n$ phần tử đó là một cơ sở, theo phần 1 của định lý. Nếu $L$ được sinh bởi $n$ phần tử thì bậc siêu việt của nó không quá $n$.

Ở đặc số 0, có một phép thử thực tế. Các đa thức $f_1, \dots, f_m \in K[x_1, \dots, x_n]$ độc lập đại số đúng khi ma trận Jacobi $J = (\partial f_i/\partial x_j)$ của chúng có hạng $m$ trên $K(x_1, \dots, x_n)$.

::: remark rem:aclo-jacobian (Tiêu chuẩn Jacobi)
Cho $K$ có đặc số 0 và $f_1, \dots, f_m \in K[x_1, \dots, x_n]$. Khi đó $\operatorname{trdeg}_K K(f_1, \dots, f_m)$ bằng hạng của ma trận Jacobi $J$ trên $K(x_1, \dots, x_n)$. Ta không chứng minh điều này ở đây. Một chiều là quy tắc dây chuyền. Giả sử $F(f_1, \dots, f_m) = 0$ với một $F$ khác không có bậc nhỏ nhất. Khi đó vectơ $(\partial F/\partial y_i)(f_1, \dots, f_m)$ khác không, và nhân nó vào bên trái $J$ thì được không. Hạng của $J$ tại một điểm không vượt quá hạng của nó trên $K(x_1, \dots, x_n)$, với dấu bằng tại mọi điểm nằm ngoài một siêu mặt thực sự. Vậy hạng lớn nhất tại một vài điểm ngẫu nhiên cho bậc với xác suất cao.
:::

Gói tính hạng một cách chính xác, trên $\mathbb{Q}$, tại năm điểm cố định.

```go file=examples/A5/transcend/transcend.go region=jacobian
// Term is a monomial c x_1^e_1 ... x_n^e_n.
type Term struct {
    Coef int64
    Exp  []int
}

// MPoly is a polynomial in n variables with integer coefficients, a sum
// of terms.
type MPoly []Term

// Diff returns the partial derivative of f by the variable j.
func (f MPoly) Diff(j int) MPoly {
    var g MPoly
    for _, t := range f {
        if t.Exp[j] == 0 {
            continue
        }
        e := append([]int(nil), t.Exp...)
        e[j]--
        g = append(g, Term{t.Coef * int64(t.Exp[j]), e})
    }
    return g
}

// Eval returns the value of f at the rational point x.
func (f MPoly) Eval(x []*big.Rat) *big.Rat {
    s := new(big.Rat)
    for _, t := range f {
        v := new(big.Rat).SetInt64(t.Coef)
        for j, e := range t.Exp {
            for range e {
                v.Mul(v, x[j])
            }
        }
        s.Add(s, v)
    }
    return s
}

// TrDeg returns the transcendence degree over Q of the field generated by
// the polynomials fs in n variables. In characteristic 0 it is the rank of
// the Jacobian matrix (d f_i / d x_j) over Q(x_1, ..., x_n), and the rank at
// a point is at most that rank, with equality off a proper hypersurface.
// TrDeg takes the largest rank at a few fixed points.
func TrDeg(fs []MPoly, n int) int {
    best := 0
    seed := int64(7)
    for range 5 {
        x := make([]*big.Rat, n)
        for j := range x {
            seed = (seed*1103515245 + 12345) % 2147483648
            x[j] = big.NewRat(seed%97+2, seed%13+1)
        }
        m := make([][]*big.Rat, len(fs))
        for i, f := range fs {
            m[i] = make([]*big.Rat, n)
            for j := range n {
                m[i][j] = f.Diff(j).Eval(x)
            }
        }
        best = max(best, rank(m))
    }
    return best
}

// rank returns the rank of a matrix over Q by Gaussian elimination.
func rank(m [][]*big.Rat) int {
    r := 0
    if len(m) == 0 {
        return 0
    }
    for c := 0; c < len(m[0]) && r < len(m); c++ {
        piv := -1
        for i := r; i < len(m); i++ {
            if m[i][c].Sign() != 0 {
                piv = i
                break
            }
        }
        if piv < 0 {
            continue
        }
        m[r], m[piv] = m[piv], m[r]
        for i := r + 1; i < len(m); i++ {
            if m[i][c].Sign() == 0 {
                continue
            }
            k := new(big.Rat).Quo(m[i][c], m[r][c])
            for j := c; j < len(m[i]); j++ {
                m[i][j] = new(big.Rat).Sub(m[i][j], new(big.Rat).Mul(k, m[r][j]))
            }
        }
        r++
    }
    return r
}
```

::: example ex:aclo-jacobian (Bậc từ hạng của ma trận Jacobi)
1. $x + y$, $xy$ và $x^2 + y^2$ trong $\mathbb{Q}(x, y)$: các hàng của $J$ là $(1, 1)$, $(y, x)$ và $(2x, 2y)$. Hạng là 2, vì $x - y \neq 0$, nên $\operatorname{trdeg} = 2$. Thật vậy, $x^2 + y^2 = (x + y)^2 - 2xy$.
2. $x$ và $x^2$: các hàng là $(1)$ và $(2x)$, có hạng 1.
3. Các đa thức đối xứng sơ cấp $e_1, e_2, e_3$ theo ba biến: hạng là 3, và $J$ có định thức $\pm(x_1 - x_2)(x_1 - x_3)(x_2 - x_3)$.
4. Các tổng lũy thừa $p_1, p_2, p_3, p_4$ theo ba biến: hạng không quá 3, vì chỉ có ba cột, và ba tổng đầu tiên, $p_1, p_2, p_3$, đã có hạng 3. Các đẳng thức Newton (@prop:splf-newton-identities) viết $p_4$ thành một đa thức theo $p_1$, $p_2$ và $p_3$.
5. $x^2 + y^2 - z^2$, $x$ và $y$: hạng là 3. Thật vậy, $\mathbb{Q}(x, y, z)$ đại số trên trường mà ba phần tử này sinh ra, vì $z^2 = x^2 + y^2 - (x^2 + y^2 - z^2)$. Trong vành $\mathbb{Q}[x, y, z]/(x^2 + y^2 - z^2)$, đa thức thứ nhất trở thành 0, và trường các thương có bậc siêu việt 2 (@exr:aclo-cone).
:::

::: pitfall pit:aclo-jacobian-char-p (Phép thử Jacobi thất bại ở đặc số p)
Trong $\mathbb{F}_p(x)$, phần tử $x^p$ siêu việt trên $\mathbb{F}_p$, nhưng đạo hàm $px^{p-1}$ của nó bằng 0. Vậy ma trận Jacobi của một đa thức duy nhất $x^p$ có hạng 0, trong khi $\operatorname{trdeg} \mathbb{F}_p(x^p) = 1$. Tiêu chuẩn cần đặc số 0, hoặc ít nhất là một mở rộng tách được.
:::

## Các trường đóng đại số có cùng bậc

Một trường đóng đại số được xác định bởi hai số, đặc số của nó và bậc siêu việt của nó trên trường nguyên tố. Đây là định lý Steinitz năm 1910 [@steinitz1910].

::: proposition prop:aclo-closed-isomorphic (Phân loại các trường đóng đại số)
Cho $L$ và $L'$ là các trường đóng đại số có cùng đặc số, và cho $k$ là trường nguyên tố chung của chúng, $\mathbb{Q}$ hoặc $\mathbb{F}_p$. Nếu $\operatorname{trdeg}_k L = \operatorname{trdeg}_k L'$ thì $L \cong L'$.
:::

::: proof
Cho $B$ và $B'$ là các cơ sở siêu việt của $L/k$ và $L'/k$, và cho $\beta \colon B \to B'$ là một song ánh. Vì $B$ và $B'$ độc lập đại số, $\beta$ mở rộng thành một đẳng cấu $\sigma \colon k(B) \to k(B')$, như trong phần thảo luận sau @def:aclo-independent. Bây giờ $L$ đại số trên $k(B)$ và đóng đại số, nên nó là một bao đóng đại số của $k(B)$. Tương tự, $L'$ là một bao đóng đại số của $k(B')$, và do đó của $k(B)$ thông qua $\sigma$. Theo @thm:aclo-uniqueness, $\sigma$ mở rộng thành một đẳng cấu $L \to L'$.
:::

Với $\mathbb{C}$, bậc siêu việt trên $\mathbb{Q}$ là lực lượng của $\mathbb{R}$. Một cơ sở siêu việt $B$ không thể đếm được: nếu đếm được thì $\mathbb{Q}(B)$ sẽ đếm được, và các phần tử đại số trên nó cũng vậy, theo chứng minh của @prop:aclo-countable. Bao đóng đại số của $\mathbb{Q}(B)$ bên trong $\mathbb{C}$ là toàn bộ $\mathbb{C}$, nên $B$ không đếm được. Một phép đếm cùng loại nhưng chặt hơn cho $|B| = |\mathbb{R}|$.

::: example ex:aclo-automorphisms-c (Các tự đẳng cấu hoang dã của số phức)
Mở rộng $\{\pi\}$ thành một cơ sở siêu việt $B$ của $\mathbb{C}/\mathbb{Q}$ và $\{e\}$ thành một cơ sở $B'$. Cả hai tập $B \setminus \{\pi\}$ và $B' \setminus \{e\}$ đều có lực lượng của $\mathbb{R}$, nên có một song ánh $B \to B'$ gửi $\pi$ tới $e$. Chứng minh của @prop:aclo-closed-isomorphic biến nó thành một tự đẳng cấu $\sigma$ của $\mathbb{C}$ với $\sigma(\pi) = e$. Một $\sigma$ như vậy không liên tục, vì các tự đẳng cấu liên tục duy nhất của $\mathbb{C}$ là ánh xạ đồng nhất và phép liên hợp phức, và cả hai đều giữ cố định $\pi$. Nó tồn tại chỉ nhờ bổ đề Zorn, và không ai có thể viết nó ra.
:::

::: check chk:aclo-bases
1. Tìm một cơ sở siêu việt của $\mathbb{Q}(x, y, z, xy/z)$ trên $\mathbb{Q}$, và bậc siêu việt của nó.
2. Tính ma trận Jacobi của $x^2 - y^2$ và $x - y$ trong $\mathbb{Q}(x, y)$. Hai đa thức này có độc lập không?
3. Vì sao $\mathbb{C}$ không đẳng cấu với một bao đóng đại số của $\mathbb{Q}(t)$?
:::
