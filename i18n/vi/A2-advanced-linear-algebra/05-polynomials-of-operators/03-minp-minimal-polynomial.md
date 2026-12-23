---
title: Đa thức tối tiểu
source: content/A2-advanced-linear-algebra/05-polynomials-of-operators/03-minp-minimal-polynomial.md
source_hash: "e318c072"
translator: agent
reviewed_by: ""
---

Các toán tử trên $V$ tạo thành một không gian vectơ $\operatorname{End}(V)$ có số chiều $n^2$: trong một cơ sở, chúng là các ma trận cỡ $n \times n$. Vậy $n^2 + 1$ toán tử $I, T, T^2, \dots, T^{n^2}$ phụ thuộc tuyến tính. Một hệ thức phụ thuộc $a_0 I + a_1 T + \dots + a_{n^2} T^{n^2} = 0$ với một $a_i \neq 0$ nào đó là một đa thức khác không $p$ với $p(T) = 0$. Ta nói $p$ triệt tiêu $T$.

::: lemma lem:minp-killing (Các đa thức triệt tiêu T)
Cho $m$ là một đa thức chuẩn hóa có bậc nhỏ nhất trong các đa thức khác không triệt tiêu $T$. Khi đó một đa thức $p$ triệt tiêu $T$ đúng khi $m$ chia hết $p$. Nói riêng, $m$ là duy nhất.
:::

::: proof
Nếu $p = qm$ thì $p(T) = q(T) m(T) = 0$. Ngược lại, cho $p(T) = 0$ và thực hiện phép chia: $p = qm + r$ với $\deg r < \deg m$. Khi đó $r(T) = p(T) - q(T) m(T) = 0$, nên $r$ triệt tiêu $T$. Theo cách chọn $m$, $r = 0$. Nếu $m'$ là một đa thức chuẩn hóa thứ hai cùng bậc triệt tiêu $T$ thì $m \mid m'$, và hai đa thức chuẩn hóa cùng bậc với $m \mid m'$ thì bằng nhau.
:::

::: lean lem:minp-killing
:::

::: definition def:minp-minimal-polynomial (Đa thức tối tiểu)
**Đa thức tối tiểu** $m_T$ của $T$ là đa thức chuẩn hóa có bậc nhỏ nhất với $m_T(T) = 0$. Đa thức tối tiểu $m_A$ của một ma trận vuông $A$ được định nghĩa theo cùng cách.
:::

::: lean def:minp-minimal-polynomial
:::

Các ma trận đồng dạng có cùng đa thức tối tiểu, vì $p(S^{-1} A S) = S^{-1} p(A) S$. Vậy $m_T$ là đa thức tối tiểu của ma trận của $T$ trong một cơ sở bất kỳ. Bậc của $m_T$ ít nhất là $1$, vì $V \neq \{0\}$ nên $I \neq 0$.

::: theorem thm:minp-minimal-polynomial (Đa thức tối tiểu)
Cho $T$ là một toán tử trên một không gian hữu hạn chiều $V \neq \{0\}$ trên $F$.

1. Đa thức tối tiểu $m_T$ tồn tại, và một đa thức $p$ triệt tiêu $T$ đúng khi $m_T \mid p$.
2. Một vô hướng $\lambda$ thuộc $F$ là một trị riêng của $T$ đúng khi $m_T(\lambda) = 0$.
:::

::: proof
Phần 1 là phép đếm số chiều ở trên cùng với @lem:minp-killing. Với phần 2, cho $Tv = \lambda v$ với $v \neq 0$. Theo @prop:minp-eigen-poly, $0 = m_T(T) v = m_T(\lambda) v$, nên $m_T(\lambda) = 0$. Ngược lại, cho $m_T(\lambda) = 0$. Theo định lý về nghiệm và nhân tử, $m_T = (x - \lambda) q$ với $\deg q < \deg m_T$. Khi đó $q(T) \neq 0$, theo cách chọn $m_T$, nên $w = q(T) v \neq 0$ với một $v$ nào đó. Và $(T - \lambda I) w = m_T(T) v = 0$, nên $w$ là một vectơ riêng với trị riêng $\lambda$.
:::

::: lean thm:minp-minimal-polynomial
:::

Định lý cho các trị riêng mà không cần định thức. Đa thức đặc trưng cũng có các trị riêng là nghiệm, và Mục 5.4 chỉ ra rằng $m_T$ chia hết nó. Hai đa thức có thể khác nhau ở số mũ của các nhân tử.

::: example ex:minp-small (Đa thức tối tiểu của các ma trận nhỏ)
1. $m_I = x - 1$ và $m_0 = x$. Tổng quát hơn $m_{cI} = x - c$, và các ma trận vô hướng là các ma trận có đa thức tối tiểu bậc $1$.
2. $D = \operatorname{diag}(2, 2, 3)$ có $m_D = (x - 2)(x - 3)$. Tích này triệt tiêu $D$, vì nó bằng $0$ trên mỗi $e_i$. Không nhân tử bậc $1$ nào triệt tiêu $D$, vì $D$ không phải ma trận vô hướng. Đa thức đặc trưng của nó là $(x - 2)^2 (x - 3)$.
3. $A = \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{bmatrix}$ có cùng đa thức đặc trưng với $D$, nhưng $(A - 2I)(A - 3I) e_2 = (A - 3I) e_1 = -e_1 \neq 0$. Vậy $m_A = (x - 2)^2 (x - 3)$. Điều này chứng minh lại rằng $A$ và $D$ không đồng dạng.
4. Phép quay $R$ của $\mathbb{R}^2$ một góc vuông có $R^2 = -I$. Không đa thức bậc $1$ nào triệt tiêu $R$, nên $m_R = x^2 + 1$. Nó không có nghiệm thực, và $R$ không có trị riêng thực.
5. Phép dịch $N$ của @ex:minp-nilpotent-shift có $m_N = x^n$, vì $x^n$ triệt tiêu $N$ và các ước chuẩn hóa duy nhất của nó là các $x^k$.
:::

::: definition def:minp-nilpotent (Toán tử lũy linh)
Một toán tử $N$ là một **toán tử lũy linh** khi $N^k = 0$ với một $k \geq 1$ nào đó.
:::

::: lean def:minp-nilpotent
:::

Nếu $N^k = 0$ thì $m_N$ chia hết $x^k$, nên $m_N = x^j$ với một $j \leq k$ nào đó. Theo phần 2 của @thm:minp-minimal-polynomial, trị riêng duy nhất của $N$ là $0$. Mục tiếp theo chỉ ra rằng $j \leq n$, nên $N^n = 0$ với mọi $N$ lũy linh trên một không gian số chiều $n$. Phép dịch và phép lấy đạo hàm của @ex:minp-nilpotent-shift là lũy linh với $j = n$.

Các đa thức tối tiểu có thể có của $D = \operatorname{diag}(2, 2, 3)$ và của $A$ ở trên là các ước chuẩn hóa của $(x - 2)^2 (x - 3)$ có cả hai nghiệm $2$ và $3$ (@fig:minp-divisor-lattice). Mục 5.4 giải thích vì sao $m_T$ luôn nằm trong số các ước của $\chi_T$.

::: figure fig:minp-divisor-lattice {fig=a2-minp-divisor-lattice width=0.7}
Sáu ước chuẩn hóa của $(x - 2)^2 (x - 3)$, mỗi ước được nối với các ước hơn nó một nhân tử. Các ước triệt tiêu $D = \operatorname{diag}(2, 2, 3)$ là các bội của $m_D = (x - 2)(x - 3)$, được đánh dấu bằng vòng tròn. Mỗi ứng viên cho đa thức tối tiểu phải có cả hai nghiệm $2$ và $3$.
:::

## Dãy Krylov

Với một ma trận lớn, việc tìm kiếm qua các lũy thừa $I, A, A^2, \dots$ trong một không gian số chiều $n^2$ là chậm. Một vectơ duy nhất làm được việc này trong một không gian số chiều $n$. Với $v$ thuộc $V$, các vectơ
$$ v, \; Tv, \; T^2 v, \; T^3 v, \; \dots $$
tạo thành [dãy Krylov]{.idx} của $v$. Gọi $d$ là chỉ số đầu tiên mà $T^d v$ thuộc bao tuyến tính của $v, \dots, T^{d-1} v$. Chương 4 đã chỉ ra rằng bao tuyến tính này là không gian con bất biến nhỏ nhất chứa $v$ (@prop:inv-smallest-invariant). Hệ thức phụ thuộc $T^d v = c_0 v + c_1 Tv + \dots + c_{d-1} T^{d-1} v$ cho một đa thức chuẩn hóa
$$ m_{T,v}(x) = x^d - c_{d-1} x^{d-1} - \dots - c_1 x - c_0 $$
với $m_{T,v}(T) v = 0$. Lập luận của @lem:minp-killing, với $v$ thay cho toàn bộ $V$, cho thấy $m_{T,v}$ chia hết mọi đa thức $p$ với $p(T)v = 0$. Ta gọi $m_{T,v}$ là [đa thức tối tiểu của vectơ]{.idx} $v$. Vì $m_T(T) v = 0$ nên $m_{T,v}$ chia hết $m_T$. @fig:minp-krylov cho thấy một dãy Krylov trong $\mathbb{R}^3$.

::: figure fig:minp-krylov {fig=a2-minp-krylov width=0.6}
Dãy Krylov của $v = (1, 1, 0)$ với $A = \begin{bmatrix} 2 & 1 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{bmatrix}$. Các vectơ $v$, $Av = (3, 2, 0)$ và $A^2 v = (8, 4, 0)$ nằm trong mặt phẳng $z = 0$, và $A^2 v = 4Av - 4v$. Vậy $m_{A,v} = (x - 2)^2$.
:::

::: proposition prop:minp-lcm (Đa thức tối tiểu từ các vectơ) {lean="none: Mathlib có đa thức tối tiểu và bội chung nhỏ nhất, nhưng không có đa thức tối tiểu như bội chung nhỏ nhất của các đa thức tối tiểu của các vectơ trong một cơ sở"}
Nếu $v_1, \dots, v_n$ là một cơ sở của $V$ thì $m_T$ là bội chung nhỏ nhất của $m_{T,v_1}, \dots, m_{T,v_n}$: đa thức chuẩn hóa có bậc nhỏ nhất chia hết cho từng đa thức đó.
:::

::: proof
Gọi $L$ là bội chung nhỏ nhất. Mỗi $m_{T,v_i}$ chia hết $m_T$, nên $L \mid m_T$. Ngược lại, $L(T) v_i = 0$ với mỗi $i$, vì $m_{T, v_i} \mid L$. Một toán tử bằng không trên một cơ sở thì bằng không, nên $L(T) = 0$ và $m_T \mid L$. Cả hai đều chuẩn hóa, nên $L = m_T$.
:::

Thuật toán rút gọn mỗi vectơ mới của dãy theo các vectơ trước đó, như trong phép biến đổi hàng. Cùng với mỗi vectơ đã rút gọn, nó giữ đa thức đã sinh ra vectơ đó từ $v$. Vectơ đầu tiên rút gọn về $0$ cho hệ thức phụ thuộc, và đa thức của nó là $m_{T,v}$. Gói `examples/A2/minpoly` chạy thuật toán trên $\mathbb{Q}$. Với một bước nhân với $A$ trong không gian các ma trận, cùng đoạn mã đó đi qua $I, A, A^2, \dots$ và trả về trực tiếp $m_A$.

::: algorithm alg:minp-krylov (Đa thức tối tiểu của một vectơ)
1. đặt $w = v$, và bắt đầu với một danh sách rỗng các cặp (vectơ đã rút gọn, đa thức)
2. với $d = 0, 1, 2, \dots$
3. | rút gọn $w$ theo danh sách, và $x^d$ bằng cùng các bội của các đa thức đã lưu, được $r$ và $p$
4. | nếu $r = 0$, trả về $p$ chia cho hệ số cao nhất của nó
5. | thêm cặp $(r, p)$ vào danh sách, và thay $w$ bằng $Tw$
:::

```go file=examples/A2/minpoly/minpoly.go region=krylov
w := v
for d := 0; ; d++ {
    xd := make([]int64, d+1)
    xd[d] = 1 // w = T^d v comes from the polynomial x^d
    r, p := e.reduce(append([]*big.Rat(nil), w...), poly.New(xd...))
    piv := -1
    for j := range r {
        if r[j].Sign() != 0 {
            piv = j
            break
        }
    }
    if piv < 0 { // T^d v depends on the earlier vectors: p(T) v = 0
        return poly.Monic(p)
    }
    e.vecs, e.polys, e.pivot = append(e.vecs, r), append(e.polys, p), append(e.pivot, piv)
    w = step(w)
}
```

::: example ex:minp-krylov (Dãy Krylov tính bằng tay)
Lấy $A$ của @ex:minp-small, phần 3. Với $e_1$: $Ae_1 = 2e_1$, nên $m_{A,e_1} = x - 2$. Với $e_2$: $Ae_2 = (1, 2, 0)$ độc lập với $e_2$, và $A^2 e_2 = (4, 4, 0) = 4 Ae_2 - 4 e_2$. Vậy $m_{A, e_2} = x^2 - 4x + 4 = (x - 2)^2$. Với $e_3$: $m_{A, e_3} = x - 3$. Bội chung nhỏ nhất là $(x - 2)^2 (x - 3)$, như đã tìm trước đó.
:::

::: check chk:minp-minimal-polynomial
Tìm đa thức tối tiểu của phép chiếu $P = \begin{bmatrix} 1 & -2 \\ 0 & 0 \end{bmatrix}$, và của ma trận $\operatorname{diag}(1, -1, 1)$.
:::
