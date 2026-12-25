---
title: Định lý de Rham
source: content/G4-manifolds/10-de-rham/07-drc-de-rham-theorem.md
source_hash: "ae23203d"
translator: agent
reviewed_by: ""
---

Trên mặt xuyến, một $1$-dạng đóng $\omega$ có một lớp được xác định bởi hai số $\int_a \omega$ và $\int_b \omega$ (@prop:drc-torus). Các vòng $a$ và $b$ không phụ thuộc vào dạng nào. Chúng là hai chu trình độc lập của mặt xuyến, tức các đường cong đóng không là biên. Định lý de Rham nói rằng điều này đúng trên mọi đa tạp. Các nhóm de Rham đối ngẫu với các nhóm dựng từ các chu trình, vốn chỉ phụ thuộc vào tôpô.

## Tích phân trên các xích

N2 đã tích phân các dạng trên các hình lập phương kỳ dị và các xích lập phương (@def:singular-cube) và chứng minh định lý Stokes cho chúng (@thm:stokes-cube). Các định nghĩa đó cũng dùng được trên một đa tạp $M$. Một $k$-lập phương kỳ dị trơn trong $M$ là một ánh xạ trơn $c \colon [0, 1]^k \to M$, và một $k$-xích là một tổng hình thức của các hình lập phương như vậy với hệ số thực. Tích phân của một $k$-dạng trên một hình lập phương là $\int_c \omega = \int_{[0,1]^k} c^*\omega$, và biên $\partial c$ là tổng đan dấu của các mặt. Vì $c^*$ giao hoán với $d$, định lý Stokes cho các hình lập phương cho ta
$$ \int_c d\eta = \int_{\partial c} \eta $$ {#eq:drc-chain-stokes}
với mỗi xích $c$ trong $M$. Một xích $z$ là một chu trình nếu $\partial z = 0$ và là một biên nếu $z = \partial c$. Trong lý thuyết lập phương, ta còn lấy thương theo các hình lập phương suy biến, tức những hình lập phương không phụ thuộc vào một trong các biến của chúng. Tích phân trên chúng bằng $0$.

Cho $\omega$ đóng và $z$ là một chu trình. Theo @eq:drc-chain-stokes, $\int_z (\omega + d\eta) = \int_z \omega + \int_{\partial z} \eta = \int_z \omega$, và $\int_{z + \partial c} \omega = \int_z \omega + \int_c d\omega = \int_z \omega$. Vậy tích phân chỉ phụ thuộc vào lớp $[\omega]$ và vào lớp của $z$ trong đồng điều kỳ dị trơn $H_k(M; \mathbb{R})$, tức các chu trình modulo các biên. Các tích phân $\int_z \omega$ trên các chu trình là các chu kỳ của $\omega$ (@fig:drc-chains).

::: figure fig:drc-chains {fig=g4-drc-chains width=1.0}
Các chu kỳ trên mặt xuyến. (a) Mặt xuyến với hai chu trình $a$ và $b$ và một vòng thứ ba $a + b$ quấn một lần theo mỗi hướng, mỗi vòng được vẽ ở một vị trí đồng điều. (b) Hình vuông $[0, 2\pi]^2$ của các góc, trong đó các vòng là các đoạn thẳng. Với dạng đóng $\omega = (2 + \cos\theta) \, d\theta - d\varphi$, các chu kỳ là $4\pi$ trên $a$, $-2\pi$ trên $b$, và tổng của chúng $2\pi$ trên $a + b$.
:::

## Ánh xạ de Rham

Phép ghép cặp cho ánh xạ de Rham
$$ I \colon H^k(M) \to \operatorname{Hom}\big( H_k(M; \mathbb{R}), \mathbb{R} \big), \qquad I[\omega](z) = \int_z \omega . $$ {#eq:drc-de-rham-map}
Trên $S^1$, đồng điều $H_1$ được sinh bởi đường tròn, và $I$ là đẳng cấu @eq:drc-circle. Trên $T^2$, nó được sinh bởi $a$ và $b$, và $I$ là đẳng cấu của @prop:drc-torus. Chứng minh cho trường hợp tổng quát dùng các phủ trong đó mọi mảnh và mọi phần giao của chúng đều đơn giản như một quả cầu.

::: definition def:drc-good-cover (Phủ tốt)
Một **phủ tốt** của một đa tạp $M$ có số chiều $n$ là một phủ mở $\{U_\alpha\}$ của $M$ trong đó mỗi giao hữu hạn khác rỗng $U_{\alpha_1} \cap \dots \cap U_{\alpha_r}$ vi phôi với $\mathbb{R}^n$.
:::

::: lean def:drc-good-cover
:::

Mỗi đa tạp đều có một phủ tốt. Hãy chọn một mêtric Riemann, và phủ $M$ bằng các quả cầu nhỏ lồi trắc địa. Một giao của các quả cầu như vậy lại lồi trắc địa, và một tập mở lồi trắc địa vi phôi với $\mathbb{R}^n$ [@bott1982, Theorem 5.1]. Một đa tạp compact có một phủ tốt hữu hạn. Đường tròn có phủ tốt gồm ba cung, nhưng không có phủ tốt gồm hai cung, vì hai cung gặp nhau theo hai mảnh.

::: theorem thm:drc-de-rham (Định lý de Rham) {lean="none: Mathlib không có đối đồng điều de Rham"}
Với mỗi đa tạp $M$ và mỗi $k$, ánh xạ de Rham @eq:drc-de-rham-map là một đẳng cấu. Nó biến tích ngoài @eq:drc-wedge thành tích cup của đối đồng điều kỳ dị.
:::

Đây là **định lý de Rham**. Ta không chứng minh nó [@lee2013, Chapter 18]. Ý tưởng là quy nạp theo số tập mở của một phủ tốt. Cả hai vế đều có một dãy Mayer-Vietoris, và $I$ giao hoán với hai dãy sai khác một dấu. Cả hai vế đều là $\mathbb{R}$ ở bậc $0$ và là $0$ ở các bậc cao hơn đối với $\mathbb{R}^n$, theo @thm:drc-poincare-lemma ở vế trái và theo một cách dựng nón ở vế phải. Bổ đề năm của đại số đồng điều chuyển đẳng cấu từ $U$, $V$ và $U \cap V$ sang $U \cup V$.

Cũng phép quy nạp đó với Mayer-Vietoris chứng minh một phần của định lý. Nếu $M$ có một phủ tốt hữu hạn, thì mỗi $H^k(M)$ có số chiều hữu hạn, vì @eq:drc-mayer-vietoris cho $\dim H^k(U \cup V) \le \dim H^k(U) + \dim H^k(V) + \dim H^{k-1}(U \cap V)$. Vậy một đa tạp compact có các số Betti hữu hạn. Đồng điều kỳ dị được định nghĩa bằng các ánh xạ liên tục và như nhau đối với các không gian đồng phôi. Vậy theo @thm:drc-de-rham, các số Betti của các đa tạp compact là các bất biến tôpô: các đa tạp đồng phôi có cùng các số Betti, ngay cả khi chúng có các cấu trúc trơn khác nhau.

## Đối ngẫu Poincaré

Các số Betti trong @fig:drc-betti-table đối xứng đối với các đa tạp định hướng được: $1, 0, 1$ với $S^2$, $1, 2, 1$ với $T^2$, và $1, 0, 0, 1$ với $SO(3)$. Tích ngoài giải thích điều này.

::: proposition prop:drc-poincare-duality (Đối ngẫu Poincaré) {lean="none: phát biểu dùng đối đồng điều de Rham, mà Mathlib không có"}
Cho $M$ là một đa tạp định hướng liên thông compact có số chiều $n$ và không có biên. Khi đó phép ghép cặp
$$ H^k(M) \times H^{n-k}(M) \to \mathbb{R}, \qquad \big( [\omega], [\eta] \big) \mapsto \int_M \omega \wedge \eta $$ {#eq:drc-poincare-pairing}
xác định tốt và không suy biến. Vậy $b_k(M) = b_{n-k}(M)$ với mỗi $k$.
:::

Phép ghép cặp xác định tốt theo @eq:drc-wedge và @prop:stk-exact-zero. Việc nó không suy biến là **đối ngẫu Poincaré**, mà ta không chứng minh [@bott1982, Section 5]. Chứng minh dùng Mayer-Vietoris trên một phủ tốt, như với @thm:drc-de-rham, với các dạng có giá compact trên các tập mở. Trên $S^2$, nó ghép cặp hằng số $1$ với dạng diện tích. Trên $T^2$, $\int_{T^2} d\theta \wedge d\varphi = 4\pi^2$, trong khi $d\theta \wedge d\theta = 0$, nên $[d\theta]$ ghép cặp với $[d\varphi]$. Với $\mathbb{R}P^2$, đối ngẫu không đúng, vì $b_0 = 1$ và $b_2 = 0$. Định hướng là cần thiết.

Nếu $n$ lẻ, các số hạng $(-1)^k b_k$ và $(-1)^{n-k} b_{n-k}$ của @eq:drc-euler-characteristic triệt tiêu nhau, nên $\chi(M) = 0$ với mỗi đa tạp định hướng được compact có số chiều lẻ. Với $\mathbb{R}P^3$ và $T^3$, điều này phù hợp với các giá trị ở trên.

## Tính số Betti bằng máy tính

Định lý de Rham cũng cho một cách hữu hạn để tìm các số Betti. Cho $M$ được tam giác phân, như các mặt của G3. Các xích đơn hình có các đơn hình làm cơ sở, và các ánh xạ biên là các ma trận nguyên. Đồng điều của chúng trên $\mathbb{R}$ là đồng điều kỳ dị [@hatcher2002, Theorem 2.27]. Vậy $b_k(M)$ là số chiều của các chu trình modulo các biên ở bậc $k$, điều mà hạng và số khuyết cho ta biết.

::: algorithm alg:drc-betti (Số Betti từ các ma trận biên)
Đầu vào: các đơn hình cao nhất của một phức đơn hình hữu hạn có số chiều $d$; một trường, là trường các số hữu tỉ hoặc các số nguyên modulo $2$.

1. Liệt kê mọi mặt của các đơn hình, và sắp xếp các $k$-đơn hình với mỗi $k$. Gọi $n_k$ là số lượng của chúng.
2. Với $1 \le k \le d$, dựng ma trận biên $\partial_k$, với phần tử $(-1)^i$ ở hàng của mặt không chứa đỉnh $v_i$.
3. Tính $r_k = \operatorname{rank} \partial_k$ trên trường đó bằng phép khử Gauss, với $r_0 = r_{d+1} = 0$.

Đầu ra: $b_k = n_k - r_k - r_{k+1}$ với $0 \le k \le d$.
:::

```go file=examples/G4/cohomology/cohomology.go region=betti
// Boundary is the matrix of the boundary map from the k-chains to the (k-1)-chains, for k >= 1. The column of the
// k-simplex [v0, ..., vk] has the entry (-1)^i in the row of the face without vi, and 0 elsewhere.
func (c Complex) Boundary(k int) [][]int {
    row := map[string]int{}
    for i, f := range c.Faces[k-1] {
        row[key(f)] = i
    }
    m := make([][]int, len(c.Faces[k-1]))
    for i := range m {
        m[i] = make([]int, len(c.Faces[k]))
    }
    for j, s := range c.Faces[k] {
        for i := range s {
            face := append(append(Simplex(nil), s[:i]...), s[i+1:]...)
            m[row[key(face)]][j] = 1 - 2*(i%2)
        }
    }
    return m
}

// Betti returns b_0, ..., b_d over the field of the rank function: b_k = n_k - r_k - r_(k+1), where n_k is the
// number of k-simplices, r_k is the rank of the boundary matrix of degree k, and r_0 = r_(d+1) = 0.
func (c Complex) Betti(rank func([][]int) int) []int {
    d := len(c.Faces) - 1
    r := make([]int, d+2)
    for k := 1; k <= d; k++ {
        r[k] = rank(c.Boundary(k))
    }
    b := make([]int, d+1)
    for k := 0; k <= d; k++ {
        b[k] = len(c.Faces[k]) - r[k] - r[k+1]
    }
    return b
}
```

Công thức ở đầu ra chính là hạng và số khuyết: các chu trình có số chiều $n_k - r_k$, và các biên có số chiều $r_{k+1}$. Trên $\mathbb{Q}$, các phép thử cho $1, 0, 1$ với tứ diện, $1, 2, 1$ với một mặt xuyến có $9$ đỉnh, $1, 1, 0$ với một chai Klein có $16$ đỉnh, và $1, 0, 0$ với $\mathbb{R}P^2$ có $6$ đỉnh. Đây là các số Betti de Rham. Trên các số nguyên modulo $2$, hai bộ số cuối trở thành $1, 2, 1$ và $1, 1, 1$. Các ma trận biên của các mặt không định hướng được có các phần tử triệt tiêu nhau modulo $2$, và hạng giảm xuống. Đối đồng điều de Rham làm việc trên $\mathbb{R}$, nên nó không thấy sự khác biệt này.

::: check chk:drc-de-rham-theorem
1. Hãy tìm các chu kỳ của $\omega = (2 + \cos\theta) \, d\theta - d\varphi$ của @fig:drc-chains trên $a$, $b$ và $a + b$.
2. Vì sao phủ của $S^2$ bởi hai tập $S^2 \setminus \{N\}$ và $S^2 \setminus \{S\}$ không là một phủ tốt?
3. Một đa tạp định hướng liên thông compact có số chiều $4$ có $b_1 = 0$ và $b_2 = 5$. Hãy tìm $b_3$, $b_4$ và $\chi$.
:::
