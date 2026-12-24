---
title: "Phân tích các biểu diễn"
source: content/A8-representations-of-finite-groups/03-characters-orthogonality/04-chor-decompose.md
source_hash: "db15e522"
translator: agent
reviewed_by: ""
---

Nhờ @cor:chor-multiplicity, việc phân tích một biểu diễn trở thành một phép tính: lấy tích trong với các đặc trưng bất khả quy. Mục này làm điều đó cho các tác động của $S_4$, với các lớp và cỡ của chúng từ Mục 3.1.

## Năm đặc trưng bất khả quy của $S_4$

Nhóm $S_4$ có hai đặc trưng tuyến tính $1$ và $\operatorname{sgn}$. Ánh xạ $S_4 \to S_3$ của @exr:rgal-lift-s4 nâng mặt phẳng của tam giác thành một đặc trưng $\chi_2$ bậc $2$. Biểu diễn chuẩn cho $\chi_3$, và tích của nó với $\operatorname{sgn}$ cho $\chi_3' = \operatorname{sgn} \cdot \chi_3$.

| lớp | $1$ | $(1\ 2)$ | $(1\ 2)(3\ 4)$ | $(1\ 2\ 3)$ | $(1\ 2\ 3\ 4)$ |
|---|---|---|---|---|---|
| cỡ | $1$ | $6$ | $3$ | $8$ | $6$ |
| $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $\operatorname{sgn}$ | $1$ | $-1$ | $1$ | $1$ | $-1$ |
| $\chi_2$ | $2$ | $0$ | $2$ | $-1$ | $0$ |
| $\chi_3$ | $3$ | $1$ | $-1$ | $0$ | $-1$ |
| $\chi_3'$ | $3$ | $-1$ | $-1$ | $0$ | $1$ |

Mỗi hàng có chuẩn $1$. Chẳng hạn, $\langle \chi_2, \chi_2 \rangle = \frac{1}{24}(4 + 0 + 3 \cdot 4 + 8 \cdot 1 + 0) = 1$. Vậy theo @thm:chor-irreducibility cả năm đặc trưng đều bất khả quy, và chúng đôi một khác nhau, nên năm biểu diễn đôi một không tương đương. @cor:chor-regular dưới đây chỉ ra rằng $S_4$ không có biểu diễn bất khả quy nào khác. Các phép quay của hình lập phương tạo thành $S_4$ (@sec:rgal-examples), và chúng tác động trên $\mathbb{R}^3$ với các vết $3, -1, -1, 0, 1$. Vậy tác động này là $\chi_3'$, chứ không phải $\chi_3$.

## Điểm, cạnh và mặt

Trên bốn điểm, $\pi = 4, 2, 0, 1, 0$. Khi đó $\langle \pi, \pi \rangle = \frac{1}{24}(16 + 6 \cdot 4 + 0 + 8 \cdot 1 + 0) = 2$, nên $\pi$ là tổng của hai đặc trưng bất khả quy, và $\pi = 1 + \chi_3$.

Nhóm $S_4$ cũng là nhóm mọi phép đối xứng của một tứ diện đều có các đỉnh $1, 2, 3, 4$. Nó tác động lên sáu cạnh $\{i, j\}$. Một phép chuyển vị $(1\ 2)$ giữ cố định các cạnh $\{1, 2\}$ và $\{3, 4\}$, và $(1\ 2)(3\ 4)$ cũng vậy. Một $3$-chu trình hay một $4$-chu trình không giữ cố định cạnh nào. Vậy đặc trưng trên các cạnh là $\varepsilon = 6, 2, 2, 0, 0$, và
$$ \langle \varepsilon, \varepsilon \rangle = \tfrac{1}{24}(36 + 6 \cdot 4 + 3 \cdot 4) = 3. $$
Vậy $\varepsilon$ là tổng của ba đặc trưng bất khả quy phân biệt. Các tích trong với các hàng của bảng là $1, 0, 1, 1, 0$. Chẳng hạn, $\langle \varepsilon, \chi_2 \rangle = \frac{1}{24}(12 + 0 + 3 \cdot 2 \cdot 2 + 0 + 0) = 1$. Vậy $\varepsilon = 1 + \chi_2 + \chi_3$, và số chiều khớp nhau: $6 = 1 + 2 + 3$.

Có thể thấy ba phần này trong không gian $\mathbb{C}^6$ các hàm trên các cạnh (@fig:chor-decompose). Các hàm $F(\{i, j\}) = f(i) + f(j)$, với $f$ là một hàm trên các điểm, tạo thành một bản sao của $\mathbb{C}^4 = 1 + \chi_3$. Các hàm nhận giá trị bằng nhau trên các cạnh đối nhau tạo thành một bản sao của biểu diễn hoán vị trên ba cặp cạnh đối nhau, với đặc trưng $3, 1, 3, 0, 1 = 1 + \chi_2$. Hai bản sao giao nhau ở các hàm hằng, và $4 + 3 - 1 = 6$.

::: figure fig:chor-decompose {fig=a8-chor-decompose width=0.95}
Các hàm trên sáu cạnh của một tứ diện tách thành $1 + 2 + 3$. Bên trái: một hàm hằng. Ở giữa: một hàm nhận giá trị bằng nhau trên các cạnh đối nhau và có tổng bằng $0$, thuộc phần $\chi_2$. Bên phải: hàm $\{i, j\} \mapsto f(i) + f(j)$ với $f = (1, 1, -1, -1)$, thuộc phần $\chi_3$. Các số trên các cạnh là các giá trị.
:::

Các phép quay của hình lập phương hoán vị ba cặp mặt đối nhau của nó. Qua đẳng cấu với $S_4$, năm lớp là phần tử đơn vị, các phép quay nửa vòng quanh các trục qua cạnh, các phép quay nửa vòng quanh các trục qua mặt, các phép quay một phần ba vòng và các phép quay một phần tư vòng. Một trục qua cạnh nối trung điểm của hai cạnh đối nhau. Các phần tử của các lớp này giữ cố định $3, 1, 3, 0, 1$ cặp mặt. Đây lại là đặc trưng $1 + \chi_2$. Hạt nhân của tác động lên các cặp mặt gồm $1$ và ba phép quay nửa vòng quanh trục qua mặt, nên tác động này là một ánh xạ $S_4 \to S_3$ có hạt nhân $V_4$, như trong @exr:rgal-lift-s4.

Các bình phương của Mục 3.2 tách theo cùng cách. Với $S_3$, bình phương đối xứng $3, 1, 0$ của mặt phẳng có các tích trong $1, 0, 1$ với $1$, $\operatorname{sgn}$ và mặt phẳng, nên nó là $1 + \chi$. Trong các tọa độ mà ở đó $S_3$ tác động bằng các phép quay và phép phản xạ, đường thẳng bất biến được sinh bởi $x^2 + y^2$. Với $S_4$, bình phương đối xứng $6, 2, 2, 0, 0$ của biểu diễn chuẩn là đặc trưng trên các cạnh $1 + \chi_2 + \chi_3$. Bình phương ngoài $3, -1, -1, 0, 1$ là $\chi_3'$.

Một nhóm cũng tác động lên chính nó bằng phép liên hợp, $g \cdot x = gxg^{-1}$. Phần tử $g$ giữ cố định $x$ khi chúng giao hoán, nên đặc trưng hoán vị $\kappa$ này là $g \mapsto |C_G(g)|$, cấp của tâm hóa tử. Với $S_3$, nó bằng $6, 2, 3$ trên các lớp của $1$, $(1\ 2)$ và $(1\ 2\ 3)$. Khi đó
$$ \langle \kappa, 1 \rangle = \tfrac{1}{6}(6 + 6 + 6) = 3, \quad \langle \kappa, \operatorname{sgn} \rangle = \tfrac{1}{6}(6 - 6 + 6) = 1, \quad \langle \kappa, \chi \rangle = \tfrac{1}{6}(12 + 0 - 6) = 1, $$
nên $\kappa = 3 \cdot 1 + \operatorname{sgn} + \chi$, có bậc $3 + 1 + 2 = 6$. Các quỹ đạo giải thích điều này. Mỗi quỹ đạo là một lớp và cho một biểu diễn hoán vị riêng. Lớp $\{1\}$ cho $1$. Lớp $\{r, r^2\}$, có hai phần tử bị các phép phản xạ đổi chỗ cho nhau, cho $1 + \operatorname{sgn}$. Ba phép phản xạ bị hoán vị như ba điểm, nên chúng cho $1 + \chi$.

## Đặc trưng chính quy

::: corollary cor:chor-regular (Đặc trưng chính quy)
Gọi $\chi_{\mathrm{reg}}$ là đặc trưng của biểu diễn chính quy. Với mỗi đặc trưng bất khả quy $\chi$, $\langle \chi_{\mathrm{reg}}, \chi \rangle = \chi(1)$. Vậy $\operatorname{Irr}(G)$ hữu hạn, $\chi_{\mathrm{reg}} = \sum_{\chi \in \operatorname{Irr}(G)}\chi(1)\chi$, và $|G| = \sum_{\chi \in \operatorname{Irr}(G)}\chi(1)^2$.
:::

::: proof
**Đặc trưng chính quy** bằng $|G|$ tại $1$ và bằng $0$ ở mọi chỗ khác (Mục 3.1). Vậy $\langle \chi_{\mathrm{reg}}, \chi \rangle = \frac{1}{|G|}|G|\overline{\chi(1)} = \chi(1)$. Theo @cor:chor-multiplicity, mỗi biểu diễn bất khả quy xuất hiện trong biểu diễn chính quy $\chi(1) \ge 1$ lần. Một biểu diễn bậc $|G|$ có nhiều nhất $|G|$ hạng tử bất khả quy, nên chỉ có hữu hạn đặc trưng bất khả quy. Phép phân tích cho $\chi_{\mathrm{reg}} = \sum_\chi \chi(1)\chi$, và giá trị của nó tại $1$ cho $|G| = \sum_\chi \chi(1)^2$.
:::

::: lean cor:chor-regular
:::

Với $S_4$, $1 + 1 + 4 + 9 + 9 = 24$. Vậy năm đặc trưng của bảng là toàn bộ $\operatorname{Irr}(S_4)$: một đặc trưng thứ sáu sẽ cộng thêm ít nhất $1$ vào tổng. A6, @thm:artw-sum-of-squares, đã cho cùng tổng này từ cấu trúc của $\mathbb{C}[G]$. Ở đây nó đến từ một tích trong duy nhất.

## Tính toán chính xác

Theo @prop:chor-basic, các giá trị của một đặc trưng nằm trong $\mathbb{Q}(\zeta_m)$, trong đó $m$ là số mũ của $G$ và $\zeta_m = e^{2\pi i/m}$. Gói `examples/A8/characters` lưu một giá trị như vậy dưới dạng một đa thức theo $\zeta_m$ có bậc nhỏ hơn $m$ với hệ số hữu tỉ, và so sánh hai giá trị qua các số dư của chúng theo modulo đa thức chia đường tròn $\Phi_m$. Đa thức này bất khả quy trên $\mathbb{Q}$. A4, Chương 6 chứng minh điều này khi $m$ là một lũy thừa của số nguyên tố, và A5, Chương 7 chứng minh nó với mọi $m$. Vậy hai giá trị bằng nhau đúng khi các số dư của chúng bằng nhau. Phép liên hợp phức biến $\zeta_m^k$ thành $\zeta_m^{-k}$.

::: algorithm alg:chor-inner (Tích trong của các hàm lớp)
Đầu vào: các lớp của $G$ cùng cỡ của chúng, và hai hàm lớp $\varphi$, $\psi$ nhận giá trị trong $\mathbb{Q}(\zeta_m)$. Đầu ra: $\langle \varphi, \psi \rangle$.

1. Bắt đầu với $s = 0$.
2. Với mỗi lớp $C$, cộng $|C|\,\varphi(C)\overline{\psi(C)}$ vào $s$.
3. Trả về $s/|G|$.
:::

```go file=examples/A8/characters/characters.go region=inner
m := phi[0].M
s := Int(m, 0)
for c, size := range cl.Size {
    s = s.Add(phi[c].Mul(psi[c].Conj()).Scale(big.NewRat(int64(size), 1)))
}
return s.Scale(big.NewRat(1, int64(len(cl.G.Elems))))
```

::: algorithm alg:chor-decompose (Phân tích một đặc trưng)
Đầu vào: một đặc trưng $\chi$ và một danh sách các đặc trưng bất khả quy $\psi_1, \dots, \psi_k$. Đầu ra: các bội $a_i = \langle \chi, \psi_i \rangle$, hoặc thất bại.

1. Với mỗi $i$, tính $a_i$ bằng @alg:chor-inner. Thất bại nếu $a_i$ không phải là một số nguyên lớn hơn hoặc bằng $0$.
2. Thất bại nếu $\chi - \sum_i a_i\psi_i$ khác $0$, vì khi đó danh sách thiếu một đặc trưng bất khả quy của $\chi$.
3. Trả về $a_1, \dots, a_k$.
:::

```go file=examples/A8/characters/characters.go region=decompose
mult := make([]int64, len(irr))
rest := append([]Cyc(nil), chi...)
for i, psi := range irr {
    r, ok := Inner(cl, chi, psi).Rational()
    if !ok || !r.IsInt() || r.Sign() < 0 {
        return nil, false
    }
    mult[i] = r.Num().Int64()
    for c := range rest {
        rest[c] = rest[c].Sub(psi[c].Scale(r))
    }
}
for _, v := range rest {
    if !Equal(v, Int(v.M, 0)) {
        return mult, false
    }
}
return mult, true
```

Các phép kiểm thử dựng $S_4$ dưới dạng các hoán vị của $4$ điểm, $6$ cạnh và $3$ cách chia thành cặp của nó, rồi tính các lớp. Chúng kiểm tra rằng năm đặc trưng của bảng là trực chuẩn, rằng các cạnh cho các bội $1, 0, 1, 1, 0$, và rằng đặc trưng chính quy cho $1, 1, 2, 3, 3$. Chúng cũng kiểm tra các đặc trưng của $A_4$ và $C_4$ với giá trị trong $\mathbb{Q}(\zeta_3)$ và $\mathbb{Q}(i)$.

::: check chk:chor-decompose
1. Phân tích đặc trưng hoán vị của $S_4$ trên ba cách chia $\{1, 2, 3, 4\}$ thành hai cặp.
2. Vì sao $\langle \chi, \chi \rangle$ phải là một số nguyên với mọi đặc trưng $\chi$?
3. Một nhóm có các đặc trưng bất khả quy bậc $1, 1, 1, 3$. Cấp của nó bằng bao nhiêu?
:::
