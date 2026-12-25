---
title: Đại số nhóm của các nhóm cyclic
source: content/A6-modules/10-semisimple-modules/05-ssm-cyclic.md
source_hash: "67c98fe8"
translator: agent
reviewed_by: ""
---

## Khi nào đại số nhóm là nửa đơn?

Cho $C_n = \langle g \rangle$ là nhóm cyclic cấp $n$, và $k$ là một trường. Theo Chương 1, $k[C_n] \cong k[x]/(x^n - 1)$, với $g \mapsto x$ (@def:lmod-group-algebra). Một $k[C_n]$-môđun là một không gian vectơ $V$ cùng với một toán tử $A$, tức là tác động của $g$, sao cho $A^n = I$ (@prop:lmod-group-action). Các môđun con của nó là các không gian con bất biến theo $A$. Vậy các kết quả về toán tử áp dụng được.

::: theorem thm:ssm-cyclic-group (Đại số nhóm của một nhóm cyclic) {lean="none: thư viện này chỉ có một chiều của phần 1, chưa có sự phân tích trên các số hữu tỉ"}
Cho $k$ là một trường và $n \geq 1$.

1. $k[C_n]$ là một môđun nửa đơn trên chính nó khi và chỉ khi $\operatorname{char} k$ không chia hết $n$.
2. Nếu $\operatorname{char} k \nmid n$ thì mỗi $k[C_n]$-môđun hữu hạn chiều trên $k$ đều nửa đơn.
3. Trên $\mathbb{Q}$, $\mathbb{Q}[C_n] \cong \prod_{d \mid n} \mathbb{Q}[x]/(\Phi_d)$. Các nhân tử là các trường có số chiều $\varphi(d)$, và chúng là các $\mathbb{Q}[C_n]$-môđun đơn, đôi một không đẳng cấu.
:::

Ở đây $\Phi_d$ là đa thức chia đường tròn, tích của các $x - \zeta$ trên các căn của đơn vị phức $\zeta$ có cấp đúng bằng $d$. Chứng minh nhắc lại các sự kiện về nó mà ta cần.

::: proof
1. Đặt $f = x^n - 1$. Phép nhân với $x$ trên $k[x]/(f)$ là một toán tử có đa thức tối tiểu là $f$, vì $(f)$ là linh hóa tử của môđun $k[x]/(f)$ (@prop:canf-annihilator-minpoly). Các môđun con của nó trên $k[x]$ và trên $k[C_n]$ là như nhau. Vậy theo @thm:ssm-operator, $k[C_n]$ nửa đơn khi và chỉ khi $f$ không có nhân tử bình phương.

Nếu $\operatorname{char} k \nmid n$ thì $n \neq 0$ trong $k$, và $f' = n x^{n-1}$. Từ $x f' - n f = n$ ta được $\gcd(f, f') = 1$. Một nhân tử bình phương $q^2$ của $f$ sẽ làm $q$ chia hết $f'$ (@lem:irrt-squarefree), nên $f$ không có nhân tử nào như vậy. Nếu $\operatorname{char} k = p$ chia hết $n = pm$ thì $x^n - 1 = (x^m - 1)^p$, vì lũy thừa bậc $p$ là cộng tính trong đặc số $p$. Vậy $x^m - 1$ là một nhân tử bình phương của $f$.

2. Cho $V$ là một môđun như vậy, và $A$ là tác động của $g$. Vì $A^n = I$, đa thức tối tiểu $m_A$ chia hết $x^n - 1$. Theo phần 1, nó không có nhân tử bình phương, nên $V_A$ nửa đơn theo @thm:ssm-operator. Các $k[C_n]$-môđun con của $V$ chính là các $k[x]$-môđun con của nó.

3. Mỗi nghiệm phức của $x^n - 1$ có một cấp $d$ với $d \mid n$. Nhóm các nghiệm theo cấp của chúng cho $x^n - 1 = \prod_{d \mid n} \Phi_d$, và $\deg \Phi_d = \varphi(d)$. Các $\Phi_d$ có hệ số hữu tỉ và bất khả quy trên $\mathbb{Q}$ (@thm:cycl-irreducible). Chúng phân biệt, nên chúng đôi một nguyên tố cùng nhau. Định lý phần dư Trung Hoa (@thm:rcrt-crt) cho đẳng cấu vành. Mỗi nhân tử $\mathbb{Q}[x]/(\Phi_d)$ là một trường, và là một $\mathbb{Q}[x]$-môđun đơn. Linh hóa tử của nó là $(\Phi_d)$, nên không có hai nhân tử nào đẳng cấu.
:::

Chứng minh của phần 1 cho biết nhiều hơn: các $k[x]/(q)$, với $q$ chạy qua các nhân tử bất khả quy của $x^n - 1$, là các hạng tử đơn của $k[C_n]$. @fig:ssm-cyclic cho thấy chúng với $n = 6$, trường hợp ở phần mở đầu:
$$ x^6 - 1 = (x - 1)(x + 1)(x^2 + x + 1)(x^2 - x + 1) , $$ {#eq:ssm-x6}
nên $\mathbb{Q}[C_6] \cong \mathbb{Q} \times \mathbb{Q} \times \mathbb{Q}(\omega) \times \mathbb{Q}(\omega)$, với $\omega = e^{2\pi i/3}$. Nhân tử cuối cùng là $\mathbb{Q}[x]/(\Phi_6)$, và $\Phi_6$ có nghiệm $-\omega$, phần tử này cũng sinh ra $\mathbb{Q}(\omega)$. Các trường thì bằng nhau, nhưng các môđun không đẳng cấu: $g$ tác động trên nhân tử thứ ba với $g^3 = 1$, và trên nhân tử thứ tư với $g^3 = -1$.

::: figure fig:ssm-cyclic {fig=a6-ssm-cyclic width=0.75}
Sáu nghiệm của $x^6 - 1$ trên đường tròn đơn vị, được nhóm theo cấp $d$ của chúng. Nghiệm $1$ của $\Phi_1$ và nghiệm $-1$ của $\Phi_2$, mỗi nghiệm cho một hạng tử có số chiều $1$. Các nghiệm $\omega, \omega^2$ của $\Phi_3$ và $-\omega, -\omega^2$ của $\Phi_6$, mỗi cặp cho một hạng tử có số chiều $2$.
:::

Trên $\mathbb{C}$, đa thức $x^n - 1$ có $n$ nghiệm phân biệt $\zeta^j$, với $\zeta = e^{2\pi i/n}$. Vậy $\mathbb{C}[C_n] \cong \mathbb{C}^n$, và các môđun đơn là các đường thẳng trên đó $g$ tác động như $\zeta^j$. Các đường thẳng này có thể viết ra tường minh. Với $0 \leq j < n$, đặt
$$ e_j = \frac{1}{n} \sum_{t=0}^{n-1} \zeta^{-jt} g^t . $$ {#eq:ssm-fourier}
Một phép dịch chỉ số $t$ cho $g e_j = \zeta^j e_j$. Vậy $g^t e_l = \zeta^{lt} e_l$, và $e_j e_l = \frac{1}{n} \sum_t \zeta^{(l - j)t} e_l = \delta_{jl} e_l$. Tổng $\sum_j \zeta^{-jt}$ bằng $n$ khi $t = 0$ và bằng $0$ trong các trường hợp khác, nên $\sum_j e_j = 1$. Vậy $\mathbb{C}[C_n] = \bigoplus_j \mathbb{C} e_j$, và các tọa độ của một phần tử trong cơ sở $e_j$ là biến đổi Fourier rời rạc của nó. Với $n = 2$, hai lũy đẳng là $(1 + g)/2$ và $(1 - g)/2$. Trên $\mathbb{F}_p$ với $p \nmid n$, A4 đã tìm ra các nhân tử: $\Phi_d$ tách thành $\varphi(d)/e$ nhân tử bất khả quy có bậc $e$ bằng cấp của $p$ modulo $d$ (@prop:irrt-cyclotomic-mod-q). Chẳng hạn, $x^7 - 1 = (x + 1)(x^3 + x + 1)(x^3 + x^2 + 1)$ trên $\mathbb{F}_2$, nên $\mathbb{F}_2[C_7] \cong \mathbb{F}_2 \times \mathbb{F}_8 \times \mathbb{F}_8$.

::: algorithm alg:ssm-cyclic (Các hạng tử đơn của đại số nhóm của một nhóm cyclic) {lean="none: chứng minh rằng phương pháp đúng cần các nhân tử của x^n - 1 theo các đa thức chia đường tròn trên trường số hữu tỉ và trên các trường hữu hạn, một lập luận dài mà Lean chưa có"}
Đầu vào: $n \geq 1$, và $p = 0$ cho trường $\mathbb{Q}$ hoặc một số nguyên tố $p$ cho $\mathbb{F}_p$. Đầu ra: số chiều của các hạng tử đơn của $k[C_n]$, hoặc “không nửa đơn”.

1. nếu $p > 0$ và $p \mid n$: trả về “không nửa đơn”
2. nếu $p = 0$: trả về danh sách các $\varphi(d) = \deg \Phi_d$ với $d \mid n$
3. phân tích $x^n - 1$ thành nhân tử trên $\mathbb{F}_p$, và trả về bậc của các nhân tử
:::

Hàm `Dims` trong `examples/A6/semisimple` làm theo thuật toán. Nó tìm $\Phi_d$ bằng phép chia của A4 (`irreducible.Cyclotomic`), và phân tích thành nhân tử trên $\mathbb{F}_p$ bằng phép tìm kiếm của A4 (`irreducible.FactorFp`):

```go file=examples/A6/semisimple/semisimple.go region=cyclic
if p > 0 && n%p == 0 {
    return nil, false // x^n - 1 = (x^(n/p) - 1)^p has a square factor
}
if p == 0 {
    for d := 1; d <= n; d++ {
        if n%d == 0 {
            dims = append(dims, irreducible.Cyclotomic(d).Deg()) // phi(d)
        }
    }
    return dims, true
}
f := fpoly.Monomial(p, 1, n).Sub(fpoly.New(p, 1))
for _, g := range irreducible.FactorFp(f) {
    dims = append(dims, g.Deg())
}
return dims, true
```

Các phép thử kiểm tra số chiều trên $\mathbb{Q}$ với $n \leq 30$, và kiểm tra bậc trên $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_5$ so với cấp của $p$.

## Trường hợp nhỏ nhất không thỏa

::: proposition prop:ssm-f2-c2 (Đại số nhóm của $C_2$ trên $\mathbb{F}_2$) {lean="none: danh sách mọi môđun con cần đại số nhóm như một kiểu cụ thể và một phép xét trường hợp, một phép tính dài mà Lean chưa có"}
Vành $\mathbb{F}_2[C_2] = \{0, 1, g, 1 + g\}$, xem như một môđun trên chính nó, có đúng ba môđun con: $0$, $L = \{0, 1 + g\}$ và toàn bộ vành. Vậy $L$ không có phần bù, và $\mathbb{F}_2[C_2]$ không nửa đơn.
:::

::: proof
Một môđun con chứa $1$ hoặc $g$ thì chứa $g \cdot g = 1$, nên nó là toàn bộ vành. Vậy một môđun con thực sự nằm trong $\{0, 1 + g\}$, và $L$ là một môđun con, vì $g(1 + g) = g + 1$. Một phần bù của $L$ sẽ là một môđun con $N$ với $N \cap L = 0$ và $N \neq 0$, và không có môđun con nào như vậy.
:::

Theo ngôn ngữ của định lý, $x^2 - 1 = (x + 1)^2$ trên $\mathbb{F}_2$, và $\mathbb{F}_2[C_2] \cong \mathbb{F}_2[x]/((x + 1)^2)$. Tác động của $g$ trên cơ sở $1, g$ là ma trận $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, với đường thẳng bất biến duy nhất là đường thẳng sinh bởi $1 + g$ (@fig:ssm-not-semisimple). Nó đồng dạng với khối Jordan $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, vì $g$ tác động với $(g - 1)^2 = 0$ và $g \neq 1$.

::: figure fig:ssm-not-semisimple {fig=a6-ssm-not-semisimple width=0.8}
Bên trái: bốn phần tử của $\mathbb{F}_2[C_2]$. Phép nhân với $g$ hoán đổi $1$ và $g$, và giữ cố định $0$ và $1 + g$. Bên phải: ba môđun con, tạo thành một dây chuyền. Môđun con ở giữa, $L = \{0, 1 + g\}$, là môđun đơn, và nó không có phần bù.
:::

Với một nhóm hữu hạn $G$ bất kỳ, định lý Maschke nói rằng $k[G]$ nửa đơn khi $\operatorname{char} k$ không chia hết $|G|$ [@maschke1899]. Phần 1 của @thm:ssm-cyclic-group là trường hợp của một nhóm cyclic, cùng với điều ngược lại. A8 chứng minh định lý cho mỗi nhóm hữu hạn, và @exr:ssm-maschke1899 đưa ra bước chính.

::: check chk:ssm-cyclic
1. Viết $\mathbb{C}[C_3]$ và $\mathbb{Q}[C_3]$ thành tích của các trường.
2. $\mathbb{F}_3[C_3]$ có nửa đơn không? Còn $\mathbb{F}_2[C_3]$ thì sao?
3. Tìm số chiều của các hạng tử đơn của $\mathbb{Q}[C_8]$.
:::
