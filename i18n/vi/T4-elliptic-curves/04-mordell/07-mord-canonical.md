---
title: Độ cao chính tắc
source: content/T4-elliptic-curves/04-mordell/07-mord-canonical.md
source_hash: "06c920dc"
translator: agent
reviewed_by: ""
---

Độ cao ngây thơ chỉ thỏa $h(2P) \approx 4h(P)$ sai khác một sai số bị chặn. Néron và Tate loại bỏ sai số này bằng một giới hạn. Kết quả là một độ cao nhân đôi đúng như một bình phương và không phụ thuộc vào mô hình.

## Giới hạn

Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$ ở dạng @eq:mord-integral. Các phần (b) và (c) của @thm:mord-height-lemmas cho một hằng số $c_E = \max(\kappa, \kappa'')$ với
$$ |h(2P) - 4h(P)| \leq c_E \quad \text{for all } P \in E(\mathbb{Q}) . $$ {#eq:mord-double-error}
Trên mọi mô hình Weierstrass khác với hệ số hữu tỉ, độ cao ngây thơ khác độ cao này một lượng bị chặn, như đã chứng tỏ trước @lem:mord-shape. Vậy @eq:mord-double-error đúng trên mọi mô hình, với một hằng số $c_E$ phụ thuộc vào mô hình.

::: definition def:mord-canonical (Độ cao chính tắc)
Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$ với độ cao ngây thơ $h$ của một mô hình Weierstrass. **Độ cao chính tắc** của $P \in E(\mathbb{Q})$ là
$$ \hat{h}(P) = \lim_{n \to \infty} \frac{h(2^nP)}{4^n} . $$
:::

Nó còn được gọi là độ cao Néron-Tate. Hai mô hình cho các độ cao ngây thơ khác nhau một lượng bị chặn, và phép chia cho $4^n$ loại bỏ lượng đó. Vậy $\hat{h}$ chỉ phụ thuộc vào đường cong sai khác một đẳng cấu trên $\mathbb{Q}$.

::: proposition prop:mord-canonical-quadratic (Độ cao chính tắc là một dạng toàn phương)
Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$, với $c_E$ như trong @eq:mord-double-error.

(a) Giới hạn $\hat{h}(P)$ tồn tại với mọi $P$, và $|\hat{h}(P) - h(P)| \leq c_E/3$.

(b) $\hat{h}(2P) = 4\hat{h}(P)$, $\hat{h}(-P) = \hat{h}(P)$ và $\hat{h}(P) \geq 0$.

(c) $\hat{h}(P) = 0$ khi và chỉ khi $P$ có cấp hữu hạn.

(d) $\hat{h}(P + Q) + \hat{h}(P - Q) = 2\hat{h}(P) + 2\hat{h}(Q)$ với mọi $P, Q$. Vậy $\hat{h}(nP) = n^2\hat{h}(P)$ với mọi số nguyên $n$, và $\langle P, Q \rangle = \hat{h}(P + Q) - \hat{h}(P) - \hat{h}(Q)$ là song tuyến tính.
:::

::: proof
*Phần (a).* Đặt $a_n = h(2^nP)/4^n$. Áp dụng @eq:mord-double-error cho $2^nP$ và chia cho $4^{n+1}$:
$$ |a_{n+1} - a_n| \leq \frac{c_E}{4^{n+1}} . $$
Với $m > n$, tổng các bước này cho $|a_m - a_n| \leq c_E(4^{-n-1} + 4^{-n-2} + \dots) = c_E/(3 \cdot 4^n)$. Vậy $(a_n)$ là một dãy Cauchy và hội tụ. Với $n = 0$ và $m \to \infty$, ta được $|\hat{h}(P) - h(P)| \leq c_E/3$.

*Phần (b).* Dãy ứng với $2P$ là $h(2^{n+1}P)/4^n = 4a_{n+1}$, nên $\hat{h}(2P) = 4\hat{h}(P)$. Các điểm $2^nP$ và $-2^nP$ có cùng $x$, nên $\hat{h}(-P) = \hat{h}(P)$. Mỗi $a_n \geq 0$, nên $\hat{h}(P) \geq 0$.

*Phần (c).* Nếu $P$ có cấp hữu hạn, các điểm $2^nP$ tạo thành một tập hữu hạn, nên $h(2^nP)$ bị chặn và $\hat{h}(P) = 0$. Ngược lại, cho $\hat{h}(P) = 0$. Theo (b), $\hat{h}(2^kP) = 0$ với mọi $k$, và theo (a), $h(2^kP) \leq c_E/3$. Chỉ có hữu hạn điểm có độ cao không quá $c_E/3$, theo @prop:mord-finite-height áp dụng cho $x$. Vậy $2^jP = 2^kP$ với một cặp $j < k$ nào đó, và $P$ có cấp hữu hạn.

*Phần (d).* Phần này cần một đẳng thức hình bình hành xấp xỉ cho độ cao ngây thơ: $h(P + Q) + h(P - Q) - 2h(P) - 2h(Q)$ bị chặn. Chứng minh của nó đếm chữ số như trong @thm:mord-height-lemmas, trong các công thức của $x(P + Q) + x(P - Q)$ và $x(P + Q)\,x(P - Q)$ theo $x(P)$ và $x(Q)$. Ta bỏ qua nó và dẫn tới [@silverman2009, Section VIII.9]. Thừa nhận luật này, thay $P$ và $Q$ bằng $2^nP$ và $2^nQ$, chia cho $4^n$ và cho $n \to \infty$. Sai số bị chặn biến mất, và luật chính xác suy ra. Quy nạp theo $n$ với $Q = P$ cho $\hat{h}(nP) = n^2\hat{h}(P)$. Tính song tuyến tính của cặp ghép suy ra từ luật chính xác bằng một lập luận đại số có trong cùng tài liệu đó.
:::

Theo (d), $\hat{h}$ mở rộng thành một dạng toàn phương nửa xác định dương trên $E(\mathbb{Q}) \otimes \mathbb{R} \cong \mathbb{R}^r$. Thực ra nó xác định dương ở đó, một kết quả sâu hơn mà ta không chứng minh [@silverman2009, Section VIII.9]. Nếu $P_1, \dots, P_r$ sinh ra $E(\mathbb{Q})$ theo môđulô phần xoắn, định thức của ma trận $(\tfrac12\langle P_i, P_j \rangle)$ là *regulator* của $E$. Thừa số $\tfrac12$ làm cho các phần tử đường chéo bằng $\hat{h}(P_i)$, nên với 37a regulator bằng $0.0511$. Nó đo thể tích của lưới các điểm hữu tỉ, và nó có mặt trong giả thuyết Birch và Swinnerton-Dyer.

Một số sách chia đôi độ cao ngây thơ, vì $x$ có bậc 2 như một hàm trên $E$. Độ cao chính tắc của họ bằng một nửa của ta, $0.0256$ với đường cong có chuẩn dẫn 37.

## Tính giới hạn

Dãy $h(2^nP)/4^n$ chỉ cần phép nhân đôi. Trong số học chính xác, số chữ số của $2^nP$ tăng như $4^n$, nên tại $n = 12$ tử số có khoảng 372 000 chữ số. Hai kỹ thuật giữ khối lượng tính toán nhỏ. Chỉ cần tọa độ $x$, và các dạng bậc bốn của @eq:mord-phi-psi nhân đôi nó. Với dạng Weierstrass đầy đủ, thế $X = 4x$ vào @eq:mord-phi-psi cho $x(2P) = \Phi(x, 1)/\Psi(x, 1)$ với
$$ \Phi = X^4 - b_4X^2Z^2 - 2b_6XZ^3 - b_8Z^4 , \qquad \Psi = 4X^3Z + b_2X^2Z^2 + 2b_4XZ^3 + b_6Z^4 . $$
Thứ hai, nhân tử chung của $\Phi(X, Z)$ và $\Psi(X, Z)$ chia hết định thức $R$ của ma trận Sylvester của chúng, theo @eq:mord-sylvester. Vậy ước chung lớn nhất được lấy với số nhỏ $R$, không bao giờ với hai giá trị khổng lồ.

::: algorithm alg:mord-canonical (Độ cao chính tắc bằng phép nhân đôi)
Đầu vào: các số nguyên $a_1, \dots, a_6$ của một phương trình Weierstrass, một điểm $P \neq O$, và một số bước $n$.
1. tính $\Phi$, $\Psi$ từ $b_2, b_4, b_6, b_8$, và định thức $R$
2. $X/Z \gets x(P)$ ở dạng tối giản, với $Z > 0$
3. với $k = 0, \dots, n$:
4. ghi lại $\log\max(|X|, Z)/4^k$; nếu $Z = 0$ thì từ đó trở đi ghi lại 0
5. $(X, Z) \gets (\Phi(X, Z), \Psi(X, Z))$, chia cho nhân tử chung của nó với $R$
6. trả về các giá trị đã ghi lại
:::

Theo chứng minh của (a), giá trị tại bước $k$ có sai số không quá $c_E/(3 \cdot 4^k)$ so với $\hat{h}(P)$.

```go file=examples/T4/height/canonical.go region=canonical
// Canonical lists h(2^k P)/4^k for k = 0, ..., n. These tend to the
// canonical height of P, and the error at step k is at most c_E/(3 * 4^k).
func Canonical(E *ellcurve.Curve[*big.Rat], P ellcurve.Point[*big.Rat], n int) ([]float64, error) {
    f, err := Duplication(E)
    if err != nil || !E.OnCurve(P) {
        return nil, ErrNotIntegral
    }
    out := make([]float64, 0, n+1)
    if P.Inf {
        return append(out, make([]float64, n+1)...), nil
    }
    R := f.Resultant()
    X, Z := new(big.Int).Set(P.X.Num()), new(big.Int).Set(P.X.Denom())
    scale := 1.0
    for k := 0; k <= n; k++ {
        if Z.Sign() == 0 { // 2^k P = O, so P has finite order
            out = append(out, 0)
            continue
        }
        h := LogAbs(Z)
        if X.Sign() != 0 && X.CmpAbs(Z) > 0 {
            h = LogAbs(X)
        }
        out = append(out, h/scale)
        X, Z = f.DoubleX(X, Z, R)
        scale *= 4
    }
    return out, nil
}
```

::: example ex:mord-canonical-37a (Độ cao chính tắc trên đường cong có chuẩn dẫn 37)
Với $y^2 + y = x^3 - x$, các đại lượng là $b_2 = 0$, $b_4 = -2$, $b_6 = 1$ và $b_8 = -1$, nên $\Phi = X^4 + 2X^2Z^2 - 2XZ^3 + Z^4$ và $\Psi = 4X^3Z - 4XZ^3 + Z^4$. Định thức của chúng là $R = 1369 = 37^2 = \Delta^2$. Với $P = (0, 0)$, các giá trị $h(2^nP)/4^n$ như sau, làm tròn đến sáu chữ số thập phân.

| $n$ | 0 | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 12 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $h(2^nP)/4^n$ | 0 | 0 | 0.043322 | 0.050295 | 0.051101 | 0.051101 | 0.051111 | 0.051111 | 0.051111 |

Vậy $\hat{h}(P) = 0.051111$ đến sáu chữ số thập phân, và với nhiều chữ số hơn thì được $0.0511114082$.
:::

Sự hội tụ không đều. Các giá trị ở gần $0.051101$ trong ba bước rồi tăng lên $0.051111$ (@fig:mord-canonical). Mỗi bước thêm số hạng sai số của @eq:mord-double-error chia cho $4^{n+1}$.

::: figure fig:mord-canonical {fig=t4-mord-canonical width=0.85}
Các giá trị $h(2^nP)/4^n$ với $P = (0, 0)$ trên $y^2 + y = x^3 - x$ và $0 \le n \le 12$, so với giới hạn $\hat{h}(P) = 0.0511114$. Từ $n = 4$ trở đi, mọi giá trị đều cách giới hạn không quá $1.1 \times 10^{-5}$.
:::

Phần (d) giải thích parabol của @fig:mord-height-growth: $h(nP) = \hat{h}(nP) + O(1) = 0.0511\,n^2 + O(1)$, với sai số bị chặn bởi $c_E/3$.

::: check chk:mord-canonical
1. Dùng @prop:mord-canonical-quadratic và bảng để tìm $\hat{h}(2P)$ và $\hat{h}(3P)$ trên đường cong có chuẩn dẫn 37.
2. Cho $T$ là một điểm cấp 2. Chứng tỏ $\hat{h}(T) = 0$ chỉ bằng phần (b), không dùng phần nào khác.
3. Nếu độ cao ngây thơ được chia đôi, giá trị $0.0511$ thay đổi ra sao?
:::
