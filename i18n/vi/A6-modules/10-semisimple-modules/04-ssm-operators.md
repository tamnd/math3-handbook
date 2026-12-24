---
title: Toán tử nửa đơn
source: content/A6-modules/10-semisimple-modules/04-ssm-operators.md
source_hash: "0ffff617"
translator: agent
reviewed_by: ""
---

## Môđun của một toán tử

Cho $V$ là một không gian vectơ hữu hạn chiều trên một trường $k$, và $A$ là một toán tử trên $V$. Môđun $V_A$ trên $k[x]$ có $x \cdot v = Av$ (@def:canf-module-of-operator). Các môđun con của nó là các không gian con $A$-bất biến (@prop:canf-submodules-invariant). Vậy $V_A$ là nửa đơn đúng khi mỗi không gian con bất biến có một phần bù bất biến, theo @thm:ssm-equivalent. A2 gọi một toán tử như vậy là nửa đơn, và định nghĩa nó qua đa thức tối tiểu (@def:minp-semisimple). Hai định nghĩa này trùng nhau.

::: theorem thm:ssm-operator (Toán tử nửa đơn)
Cho $A$ là một toán tử trên một không gian $V \neq 0$ hữu hạn chiều trên một trường $k$, với đa thức tối tiểu $m_A$. Khi đó $V_A$ là một $k[x]$-môđun nửa đơn đúng khi $m_A$ là tích của các đa thức monic bất khả quy phân biệt.
:::

::: proof
Theo @thm:snf-elementary, $V_A \cong \bigoplus_{j} k[x]/(p_j^{e_j})$, với mỗi $p_j$ monic bất khả quy và $e_j \geq 1$. Đa thức $m_A$ sinh ra linh hóa tử của $V_A$ (@prop:canf-annihilator-minpoly), nên nó là nhân tử bất biến cuối cùng. Theo phần 2 của @thm:snf-elementary, số mũ của $p$ trong nó là $e_j$ lớn nhất với $p_j = p$. Vậy $m_A$ là tích của các đa thức bất khả quy phân biệt đúng khi mọi $e_j = 1$.

Nếu mọi $e_j = 1$ thì $V_A$ là tổng trực tiếp của các môđun đơn $k[x]/(p_j)$, nên nó nửa đơn. Giả sử có một $e = e_j \geq 2$, với $p = p_j$. Hạng tử $U = k[x]/(p^e)$ là một môđun con của $V_A$. Các môđun con của nó là các $(p^i)/(p^e)$ với $0 \leq i \leq e$, lập thành một dây chuyền, theo phép tương ứng của @thm:modh-isomorphism-theorems. Môđun con đơn duy nhất là $(p^{e-1})/(p^e)$, không phải toàn bộ $U$. Vậy $U$ không nửa đơn, và $V_A$ cũng không, theo @prop:ssm-sub-quotient.
:::

::: lean thm:ssm-operator
:::

Trên $\mathbb{C}$, mỗi đa thức bất khả quy có bậc $1$. Vậy $V_A$ là nửa đơn đúng khi $A$ chéo hóa được (@prop:canf-diagonalizable). Trên $\mathbb{R}$, phép quay một góc vuông có $m_A = x^2 + 1$, nên nó nửa đơn, dù nó không có vectơ riêng nào.

::: example ex:ssm-jordan (Một ma trận chéo và một khối Jordan)
Cho $D = \operatorname{diag}(2, 3)$ và $J = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ trên $\mathbb{Q}$. Các không gian con bất biến của $D$ là $0$, hai trục và $\mathbb{Q}^2$, và hai trục là phần bù của nhau. Vậy $V_D \cong \mathbb{Q}[x]/(x - 2) \oplus \mathbb{Q}[x]/(x - 3)$ là nửa đơn. Với $J$, một đường thẳng $\mathbb{Q}v$ là bất biến đúng khi $v$ là một vectơ riêng, và các vectơ riêng của $J$ nằm trên trục thứ nhất. Vậy các không gian con bất biến của $J$ là $0$, $\mathbb{Q}e_1$ và $\mathbb{Q}^2$, và $\mathbb{Q}e_1$ không có phần bù bất biến. Ở đây $V_J \cong \mathbb{Q}[x]/((x - 2)^2)$ và $m_J = (x - 2)^2$ (@fig:ssm-operators).
:::

::: figure fig:ssm-operators {fig=a6-ssm-operators width=0.95}
Trái: $D = \operatorname{diag}(2, 3)$ đưa mỗi điểm của hình vuông đơn vị tới một điểm của một hình chữ nhật, và hai đường thẳng bất biến, tức là hai trục, có màu nhấn. Mỗi trục là một phần bù của trục kia. Phải: khối Jordan $J$ làm trượt hình vuông. Đường thẳng bất biến duy nhất của nó là trục thứ nhất, và các đường thẳng khác qua $0$ đều bị dịch chuyển, nên trục thứ nhất không có phần bù bất biến.
:::

## Một phép thử với số học chính xác

Chứng minh trên cho ta một phép thử không cần phân tích thành nhân tử. Ta làm việc trên $\mathbb{Q}$. Một đa thức khác hằng $p$ có đạo hàm $p' \neq 0$ với bậc nhỏ hơn, nên một đa thức bất khả quy $p$ có $\gcd(p, p') = 1$. Viết $m = p_1^{e_1} \cdots p_r^{e_r}$ với các $p_i$ monic bất khả quy phân biệt. Quy tắc tích cho
$$ m' = \sum_{i=1}^r e_i p_i' \, p_i^{e_i - 1} \prod_{j \neq i} p_j^{e_j} . $$ {#eq:ssm-derivative}
Ở đây $p_i^{e_i - 1}$ chia hết mỗi số hạng. Số hạng thứ $i$ không chia hết cho $p_i^{e_i}$, vì $e_i \neq 0$ trong $\mathbb{Q}$ và $p_i \nmid p_i'$, trong khi mọi số hạng khác đều chia hết cho nó. Vậy $\gcd(m, m') = p_1^{e_1 - 1} \cdots p_r^{e_r - 1}$, và $m / \gcd(m, m') = p_1 \cdots p_r$ là phần không có nhân tử bình phương của $m$. Đây là @prop:minp-squarefree của A2, kèm thêm phần không có nhân tử bình phương.

::: algorithm alg:ssm-test (Kiểm tra tính nửa đơn của một toán tử)
Đầu vào: một ma trận cỡ $n \times n$, ký hiệu là $A$, trên $\mathbb{Q}$, $n \geq 1$. Đầu ra: $m_A$, phần không có nhân tử bình phương $r$ của nó, và $V_A$ có nửa đơn hay không.

1. $m \gets$ nhân tử bất biến cuối cùng của $A$, chính là $m_A$
2. $g \gets \gcd(m, m')$, chuẩn hóa thành monic, bằng thuật toán Euclid
3. $r \gets m / g$
4. trả về $m$, $r$, và $g = 1$ hay không
:::

::: lean alg:ssm-test
:::

Các nhân tử bất biến đến từ dạng Smith của $xI - A$ trên $\mathbb{Q}[x]$, ma trận trình bày $V_A$ (@thm:canf-presentation). Hàm `Test` trong `examples/A6/semisimple` làm theo thuật toán này, với các nhân tử bất biến của gói `canonical` của A4:

```go file=examples/A6/semisimple/semisimple.go region=test
m = Monic(ds[len(ds)-1]) // the minimal polynomial is the last invariant factor
g := GCD(m, Deriv(m))
r, _ = qx.DivMod(m, g)
return m, r, g.Deg() == 0
```

Với $J$ của @ex:ssm-jordan, hàm cho $m = (x - 2)^2$, $g = x - 2$ và $r = x - 2$, nên $V_J$ không nửa đơn. Với $A = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$, hàm cho $m = x^2 + 1$ và $g = 1$. Với ma trận khối $\operatorname{diag}(J, 5)$, hàm cho $m = (x - 2)^2 (x - 5)$ và $r = (x - 2)(x - 5)$. Các phép thử của gói kiểm tra các trường hợp này.

::: pitfall pit:ssm-derivative-char-p (Phép thử cần đặc số $0$ hoặc một trường hữu hạn)
Lập luận sau @eq:ssm-derivative dùng $e_i \neq 0$ và $p_i' \neq 0$. Cả hai đều có thể sai trong đặc số $p$. Cho $K = \mathbb{F}_p(t)$ và $m = x^p - t$. Đa thức này bất khả quy trên $K$, nên ma trận đồng hành $A$ của $m$ cho một môđun đơn $V_A \cong K[x]/(m)$. Nhưng $m' = p x^{p-1} = 0$, nên $\gcd(m, m') = m$, và phép thử của @alg:ssm-test, chạy trên $K$, sẽ nói rằng $V_A$ không nửa đơn. Trên một trường hữu hạn, mỗi $p_i$ bất khả quy có $p_i' \neq 0$. Khi đó $g = 1$ đúng khi $m$ không có nhân tử bình phương, nên câu trả lời của phép thử là đúng. Phần $r$ có thể sai khi $\operatorname{char} k$ chia hết một $e_i$ nào đó.
:::

Trên $\mathbb{R}$, các đa thức bất khả quy có bậc $1$ hoặc $2$. Một đa thức thực bậc $2$ có các nghiệm $a \pm bi$, $b \neq 0$, cho môđun đơn $\mathbb{R}[x]/((x - a)^2 + b^2)$. Trong cơ sở $1, (x - a)/b$, toán tử $x$ có ma trận $\begin{bmatrix} a & -b \\ b & a \end{bmatrix}$, một phép quay rồi đến một phép co giãn. Vậy một toán tử thực là nửa đơn đúng khi nó đồng dạng với một ma trận chéo khối với các khối $(c)$ và các khối dạng này.

::: check chk:ssm-operators
1. $V_A$ có nửa đơn không, với $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$ trên $\mathbb{Q}$?
2. Cho $N \neq 0$ lũy linh. Chứng minh rằng $V_N$ không nửa đơn.
3. Cho $A$ là một ma trận thực với $A^2 = -I$. $V_A$ có nửa đơn trên $\mathbb{R}$ không?
:::
