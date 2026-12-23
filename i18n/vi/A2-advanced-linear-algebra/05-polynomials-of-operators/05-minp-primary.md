---
title: Phân tích nguyên sơ
source: content/A2-advanced-linear-algebra/05-polynomials-of-operators/05-minp-primary.md
source_hash: "83405fc9"
translator: agent
reviewed_by: ""
---

Khi $m_T$ phân tích thành các phần nguyên tố cùng nhau, không gian tách thành các phần bất biến, mỗi phần ứng với một nhân tử. Công cụ là đẳng thức Bézout, nay với $T$ được thay vào.

::: lemma lem:minp-coprime-kernels (Các nhân tử nguyên tố cùng nhau)
Cho $p$ và $q$ là các đa thức nguyên tố cùng nhau, với $sp + tq = 1$. Khi đó
$$ \ker (pq)(T) = \ker p(T) \oplus \ker q(T), $$
và trên $\ker (pq)(T)$ toán tử $(tq)(T)$ là phép chiếu lên $\ker p(T)$ dọc theo $\ker q(T)$.
:::

::: proof
Thay $T$ vào đẳng thức: $s(T) p(T) + t(T) q(T) = I$. Đặt $E = (tq)(T)$ và $E' = (sp)(T)$, nên $E + E' = I$. Đặt $W = \ker (pq)(T)$. Cả $E$ và $E'$ đều biến $W$ vào $W$, theo @cor:minp-kernel-invariant. Với $w$ thuộc $W$, $p(T) E w = t(T) (pq)(T) w = 0$, nên $Ew$ thuộc $\ker p(T)$. Tương tự $E'w$ thuộc $\ker q(T)$. Vậy $w = Ew + E'w$ là tổng của một vectơ của $\ker p(T)$ và một vectơ của $\ker q(T)$. Cả hai hạt nhân đều nằm trong $W$. Nếu $w$ thuộc cả hai thì $w = t(T) q(T) w + s(T) p(T) w = 0$. Vậy tổng là trực tiếp. Cuối cùng, $E$ bằng $I$ trên $\ker p(T)$, vì $E' = s(T)p(T)$ bằng $0$ ở đó, và $E$ bằng $0$ trên $\ker q(T)$. Vậy $E$ là phép chiếu lên $\ker p(T)$ dọc theo $\ker q(T)$.
:::

::: lean lem:minp-coprime-kernels
:::

::: theorem thm:minp-primary-decomposition (Phân tích nguyên sơ) {lean="none: Mathlib có tổng trực tiếp của các không gian riêng suy rộng, nhưng không có phân tích nguyên sơ theo các nhân tử bất khả quy của đa thức tối tiểu cùng các phép chiếu là đa thức theo T"}
Cho $m_T = p_1^{e_1} \cdots p_k^{e_k}$, với các $p_i$ bất khả quy chuẩn hóa phân biệt, và đặt $V_i = \ker p_i(T)^{e_i}$. Khi đó:

1. $V = V_1 \oplus \dots \oplus V_k$, và mỗi $V_i$ bất biến dưới $T$;
2. đa thức tối tiểu của thu hẹp $T|_{V_i}$ là $p_i^{e_i}$;
3. phép chiếu $E_i$ lên $V_i$ dọc theo tổng của các $V_j$ còn lại là một đa thức của $T$.
:::

::: proof
Đặt $f_i = p_i^{e_i}$ và $q_i = m_T / f_i$. Không đa thức bất khả quy nào chia hết tất cả $q_1, \dots, q_k$: chỉ có $p_1, \dots, p_k$ chia hết $m_T$, và $p_i$ không chia hết $q_i$. Vậy đa thức chuẩn hóa có bậc nhỏ nhất có dạng $s_1 q_1 + \dots + s_k q_k$ là $1$. Chứng minh giống chứng minh của @prop:minp-bezout, với $k$ đa thức thay cho hai. Chọn các $s_i$ với $s_1 q_1 + \dots + s_k q_k = 1$, và đặt $E_i = (s_i q_i)(T)$. Khi đó:

- $E_1 + \dots + E_k = I$;
- $E_i E_j = 0$ khi $i \neq j$, vì $m_T$ chia hết $q_i q_j$;
- $E_i = E_i (E_1 + \dots + E_k) = E_i^2$, nên mỗi $E_i$ là một phép chiếu;
- $f_i(T) E_i = s_i(T)\, m_T(T) = 0$, nên $\operatorname{im} E_i \subseteq V_i$;
- nếu $v$ thuộc $V_j$ và $i \neq j$ thì $E_i v = 0$, vì $f_j$ chia hết $q_i$.

Cho $v$ thuộc $V_i$. Theo hai sự kiện cuối, $v = E_1 v + \dots + E_k v = E_i v$, nên $V_i = \operatorname{im} E_i$. Mỗi $v$ bằng $E_1 v + \dots + E_k v$, nên các $V_i$ sinh ra $V$. Nếu $v_1 + \dots + v_k = 0$ với $v_i$ thuộc $V_i$, áp dụng $E_j$: mọi số hạng trừ $E_j v_j = v_j$ đều triệt tiêu, nên $v_j = 0$. Tổng là trực tiếp theo Chương 4 (@thm:inv-direct-sum-many). Mỗi $V_i$ bất biến theo @cor:minp-kernel-invariant. Điều này chứng minh các phần 1 và 3.

Với phần 2, $f_i$ triệt tiêu $T|_{V_i}$, nên đa thức tối tiểu $g$ của $T|_{V_i}$ chia hết $f_i$. Khi đó $g q_i$ triệt tiêu $T$: trên $V_i$ vì $g$ triệt tiêu, và trên $V_j$ với $j \neq i$ vì $f_j$ chia hết $q_i$. Vậy $m_T = f_i q_i$ chia hết $g q_i$, và $f_i$ chia hết $g$. Cả hai đều chuẩn hóa, nên $g = f_i$.
:::

Các không gian $V_i$ là các [thành phần nguyên sơ]{.idx} của $T$. Trong một cơ sở ghép từ các cơ sở của $V_1, \dots, V_k$, ma trận của $T$ là chéo khối, với một khối cho mỗi $V_i$ (Chương 4, @thm:inv-block-triangular). Khối ứng với $V_i$ có đa thức tối tiểu $p_i^{e_i}$. Mỗi không gian riêng nằm trong một thành phần nguyên sơ: $E_\lambda = \ker(T - \lambda I)$ nằm trong $V_i$ với $p_i = x - \lambda$.

::: example ex:minp-primary-2x2 (Hai đường thẳng)
Cho $A = \begin{bmatrix} 4 & -2 \\ 1 & 1 \end{bmatrix}$. Khi đó $\chi_A = x^2 - 5x + 6 = (x - 2)(x - 3)$, và $m_A = \chi_A$ vì $A$ không phải ma trận vô hướng. Đẳng thức Bézout cho $p_1 = x - 2$ và $p_2 = x - 3$ là $(x - 2) - (x - 3) = 1$, nên $q_1 = x - 3$ với $s_1 = -1$, và $q_2 = x - 2$ với $s_2 = 1$. Các phép chiếu là
$$ E_1 = 3I - A = \begin{bmatrix} -1 & 2 \\ -1 & 2 \end{bmatrix}, \qquad E_2 = A - 2I = \begin{bmatrix} 2 & -2 \\ 1 & -1 \end{bmatrix}. $$
Ảnh của chúng là các đường thẳng riêng: $E_1$ chiếu lên đường thẳng của $(1, 1)$, với $A(1, 1) = (2, 2)$, và $E_2$ chiếu lên đường thẳng của $(2, 1)$, với $A(2, 1) = (6, 3)$. Ở đây $E_1 + E_2 = I$ và $E_1 E_2 = 0$, và ta tìm được chúng mà không cần vectơ riêng nào.
:::

::: example ex:minp-primary-r4 (Hai mặt phẳng trong bốn chiều)
Cho $A$ tác động trên $\mathbb{R}^4$ với $m_A = (x^2 + 1)(x - 2)^2$. Cả hai nhân tử đều có bậc $2$, và định lý tách $\mathbb{R}^4$ thành các mặt phẳng $V_1 = \ker(A^2 + I)$ và $V_2 = \ker(A - 2I)^2$. Trên $V_1$, $A$ tác động như một phép quay một góc vuông trong một cơ sở thích hợp. Trên $V_2$, nó tác động như $2I$ cộng với một phép trượt. Mặt phẳng $V_1$ không chứa đường thẳng bất biến nào, và mặt phẳng $V_2$ chứa một đường thẳng bất biến không có phần bù bất biến trong $V_2$. Vậy $A$ không tách được thêm nữa (@fig:minp-primary). Chương trình của `examples/A2/minpoly` tìm $E_1$ và $E_2$ cho một ma trận như vậy, viết trong một cơ sở che giấu các khối, và kiểm tra rằng $E_1 + E_2 = I$, $E_1 E_2 = 0$ và $AE_1 = E_1 A$.
:::

::: figure fig:minp-primary {fig=a2-minp-primary width=0.9}
Hai thành phần nguyên sơ của một ma trận trên $\mathbb{R}^4$ với $m_A = (x^2 + 1)(x - 2)^2$, mỗi thành phần được vẽ trong cơ sở riêng của nó. Bên trái: trên $V_1$, các vectơ $v$, $Av$, $A^2 v = -v$ và $A^3 v = -Av$. Bên phải: trên $V_2$, vectơ $w$ và ảnh của nó $Aw = 2w + u$, với $u$ nằm trên đường thẳng riêng duy nhất của $V_2$.
:::

Thuật toán đi theo chứng minh. Nó cần các nhân tử của $m_A$ nhưng không cần vectơ riêng, và trên $\mathbb{Q}$ nó chính xác.

::: algorithm alg:minp-primary-projections (Các phép chiếu của phân tích nguyên sơ)
1. đầu vào: $A$ và các $f_1, \dots, f_k$ nguyên tố cùng nhau với $(f_1 \cdots f_k)(A) = 0$
2. với $i = 1, \dots, k$
3. | gọi $q_i$ là tích của các $f_j$ với $j \neq i$
4. | tìm $s_i$ và $t_i$ với $s_i q_i + t_i f_i = 1$, bằng @alg:minp-gcd
5. | đặt $E_i = (s_i q_i)(A)$
6. trả về $E_1, \dots, E_k$
:::

```go file=examples/A2/minpoly/minpoly.go region=projections
es := make([]Matrix, len(fs))
for i, f := range fs {
    q := poly.New(1)
    for j, g := range fs {
        if j != i {
            q = poly.Mul(q, g)
        }
    }
    g, s, _ := poly.ExtGCD(q, f) // s q + t f = 1
    if g.Degree() != 0 {
        return nil, ErrNotCoprime
    }
    es[i] = Eval(poly.Mul(s, q), a) // u_i = s q is 1 mod f_i and 0 mod f_j
}
return es, nil
```

Thuật toán dùng $k$ cặp, chứ không dùng một đẳng thức với $k$ số hạng. Mỗi $u_i = s_i q_i$ đồng dư với $1$ theo môđun $f_i$ và với $0$ theo môđun mỗi $f_j$ với $j \neq i$. Vậy $u_1 + \dots + u_k - 1$ chia hết cho mỗi $f_j$, nên chia hết cho tích của chúng, là đa thức triệt tiêu $A$. Do đó $E_1 + \dots + E_k = I$, như trong chứng minh.

Vì mỗi $E_i$ là một đa thức của $T$, mỗi toán tử giao hoán với $T$ đều giao hoán với mỗi $E_i$, và giữ mỗi thành phần nguyên sơ. Đây là bước mà Chương 6 cần để xây dựng dạng Jordan từng thành phần một.

::: check chk:minp-primary
Cho $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$. Tìm các phép chiếu $E_1$ và $E_2$ của phân tích nguyên sơ từ đẳng thức Bézout cho $x - 1$ và $x - 2$, và ảnh của chúng.
:::
