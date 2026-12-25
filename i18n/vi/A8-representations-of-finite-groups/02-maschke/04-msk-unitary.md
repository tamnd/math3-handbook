---
title: "Tích trong bất biến"
source: content/A8-representations-of-finite-groups/02-maschke/04-msk-unitary.md
source_hash: "9b90555b"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{C}$ và $\mathbb{R}$ có một chứng minh thứ hai cho định lý Maschke. Chứng minh này lấy trung bình một tích trong thay vì một phép chiếu, và nó cho nhiều hơn: mọi biểu diễn của một nhóm hữu hạn đều có một **tích trong bất biến**.

::: theorem thm:msk-invariant-inner-product (Tích trong bất biến)
Cho $V$ là một biểu diễn hữu hạn chiều của một nhóm hữu hạn $G$ trên $\mathbb{C}$, và cho $\langle \cdot , \cdot \rangle$ là một tích trong bất kỳ trên $V$ (A2, @def:cip-hermitian-inner-product). Khi đó
$$ \langle u, v \rangle_G = \frac{1}{|G|}\sum_{g \in G} \langle \rho(g)u, \rho(g)v \rangle $$ {#eq:msk-invariant-inner-product}
là một tích trong trên $V$, và $\langle \rho(h)u, \rho(h)v \rangle_G = \langle u, v \rangle_G$ với mọi $h \in G$ và $u, v \in V$.
:::

::: proof
Mỗi số hạng tuyến tính theo $v$ và đối xứng liên hợp, nên trung bình của chúng cũng vậy. Với $v \neq 0$, mỗi $\rho(g)v$ khác $0$, nên mỗi số hạng $\langle \rho(g)v, \rho(g)v \rangle$ đều dương, và $\langle v, v \rangle_G > 0$. Với $h \in G$,
$$ \langle \rho(h)u, \rho(h)v \rangle_G = \frac{1}{|G|}\sum_{g \in G} \langle \rho(gh)u, \rho(gh)v \rangle = \langle u, v \rangle_G , $$
vì $gh$ chạy khắp $G$ khi $g$ chạy khắp nhóm này.
:::

::: lean thm:msk-invariant-inner-product
:::

Cùng chứng minh ấy trên $\mathbb{R}$ cho một tích trong thực bất biến.

::: definition def:msk-unitary (Biểu diễn unita)
Một **biểu diễn unita** của $G$ là một biểu diễn $\rho$ trên một không gian tích trong phức $V$ sao cho mỗi $\rho(g)$ là một toán tử unita (A2, @def:cip-unitary), tức là $\langle \rho(g)u, \rho(g)v \rangle = \langle u, v \rangle$. Một biểu diễn ma trận là unita khi $\rho(g)^*\rho(g) = I$ với mọi $g$.
:::

::: lean def:msk-unitary
:::

Theo @thm:msk-invariant-inner-product, mọi biểu diễn trên $\mathbb{C}$ đều unita đối với $\langle \cdot , \cdot \rangle_G$. Trong một cơ sở trực chuẩn đối với $\langle \cdot , \cdot \rangle_G$, các ma trận là unita, theo A2, @thm:cip-unitary-equivalent. Quá trình Gram-Schmidt (A2, @alg:cip-gram-schmidt) tìm ra một cơ sở như vậy. Vậy mọi biểu diễn ma trận của một nhóm hữu hạn trên $\mathbb{C}$ đều tương đương với một biểu diễn unita.

::: corollary cor:msk-unitary-complement (Phần bù trực giao)
Cho $V$ là một biểu diễn unita và $W$ là một biểu diễn con. Khi đó phần bù trực giao $W^{\perp}$ là một biểu diễn con, và $V = W \oplus W^{\perp}$.
:::

::: proof
Lấy $u \in W^{\perp}$, $w \in W$ và $g \in G$. Khi đó $\rho(g)^{-1}w \in W$, nên $\langle w, \rho(g)u \rangle = \langle \rho(g)^{-1}w, u \rangle = 0$, ở đây ta dùng việc $\rho(g)^{-1}$ là unita. Vậy $\rho(g)u \in W^{\perp}$. Đẳng thức $V = W \oplus W^{\perp}$ đúng trong mọi không gian tích trong.
:::

::: lean cor:msk-unitary-complement
:::

## Làm cho tam giác thành unita

Các ma trận nguyên của tam giác trong cơ sở $v_1, v_2$ không trực giao. Ma trận $\rho(r) = \begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}$ biến $(0, 1)$ thành $(-1, -1)$, một vectơ dài hơn. Lấy trung bình $\rho(g)^{\mathsf{T}}\rho(g)$ trên sáu ma trận cho ma trận của $\langle \cdot , \cdot \rangle_G$ ứng với tích trong chuẩn $u^*v$:
$$ H = \frac{1}{6}\sum_{g} \rho(g)^{\mathsf{T}}\rho(g) = \begin{pmatrix} 4/3 & -2/3 \\ -2/3 & 4/3 \end{pmatrix}, \qquad \langle u, v \rangle_G = u^* H v . $$
@fig:msk-ellipse cho thấy đường tròn đơn vị, bị $\rho(r)$ làm dịch chuyển, và elip $x^{\mathsf{T}}Hx = 4/3$, được cả sáu ma trận giữ nguyên.

::: figure fig:msk-ellipse {fig=a8-msk-ellipse width=0.95}
Mặt phẳng của tam giác trong tọa độ theo $v_1, v_2$. Bên trái: đường tròn đơn vị và, nét đứt, ảnh của nó qua $\rho(r)$. Bên phải: elip $x^{\mathsf{T}}Hx = 4/3$, được cả sáu ma trận giữ nguyên.
:::

Để có các ma trận unita, viết $H = LL^*$ với $L$ tam giác dưới, $L = \begin{pmatrix} 2/\sqrt{3} & 0 \\ -1/\sqrt{3} & 1 \end{pmatrix}$, và đặt $P = L^*$. Khi đó $u^*Hv = (Pu)^*(Pv)$, nên $P$ chuyển $\langle \cdot , \cdot \rangle_G$ thành tích trong chuẩn, và $U(g) = P\rho(g)P^{-1}$ là unita. Với phép quay $r$, cách này cho
$$ U(r) = \begin{pmatrix} -1/2 & -\sqrt{3}/2 \\ \sqrt{3}/2 & -1/2 \end{pmatrix} , $$
là phép quay một góc $120^\circ$.

## Trị riêng

::: proposition prop:msk-diagonalizable (Chéo hóa được với các căn của đơn vị)
Cho $\rho$ là một biểu diễn của $G$ trên $\mathbb{C}$, và cho $g \in G$ có cấp $n$. Khi đó $\rho(g)$ chéo hóa được, và các trị riêng của nó là các căn bậc $n$ của đơn vị.
:::

::: proof
Vì $\rho(g)^n = \rho(g^n) = I$, đa thức tối tiểu của $\rho(g)$ chia hết $x^n - 1$. Đa thức này có $n$ nghiệm phân biệt $e^{2\pi i j/n}$ trong $\mathbb{C}$. Vậy đa thức tối tiểu tách thành nhân tử với các nghiệm phân biệt, và $\rho(g)$ chéo hóa được theo A2, @thm:minp-diagonalizable. Mỗi trị riêng là một nghiệm của đa thức tối tiểu, nên nó là một căn bậc $n$ của đơn vị.
:::

::: lean prop:msk-diagonalizable
:::

@fig:msk-eigen cho thấy các trị riêng của $24$ ma trận hoán vị của $S_4$ trên $\mathbb{C}^4$, mỗi kiểu chu trình một khung. Mỗi vết là số điểm bất động: với một $3$-chu trình, $1 + 1 + \omega + \omega^2 = 1$. Phép trượt $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ không chéo hóa được, nên trên $\mathbb{C}$ nó không là $\rho(g)$ với bất kỳ nhóm hữu hạn nào.

::: figure fig:msk-eigen {fig=a8-msk-eigen width=0.95}
Các trị riêng của các ma trận hoán vị của $S_4$ trên đường tròn đơn vị, với phần tử đơn vị, một phép chuyển vị, một tích của hai phép chuyển vị rời nhau, một $3$-chu trình và một $4$-chu trình. Các số nhỏ là bội. Mọi trị riêng đều là căn của đơn vị.
:::

## Thủ thuật unita

Chứng minh của @thm:msk-invariant-inner-product chỉ cần một cách lấy trung bình trên $G$ không thay đổi khi ta dịch chuyển bởi $h$. Với một nhóm compact như đường tròn hay $SU(2)$, một tích phân bất biến đóng vai trò này, và Weyl đã dùng nó năm 1925 để chứng minh rằng các biểu diễn liên tục của những nhóm như vậy là hoàn toàn khả quy. Sau đó ông chuyển sang $SL_2(\mathbb{C})$ và các nhóm phức khác, mà các biểu diễn chỉnh hình của chúng được xác định bởi hạn chế của chúng lên một nhóm con compact. Bước chuyển này là **thủ thuật unita**. @exr:msk-weyl-compact xét nhóm đường tròn.

## Tính một dạng unita

::: algorithm alg:msk-unitarize (Dạng unita)
Đầu vào: các ma trận $\rho(g)$ trên $\mathbb{C}$ với mọi $g \in G$. Đầu ra: $H$, một ma trận khả nghịch $P$ và các ma trận unita $U(g) = P\rho(g)P^{-1}$.

1. Đặt $H = \frac{1}{|G|}\sum_g \rho(g)^*\rho(g)$.
2. Phân tích $H = LL^*$ với $L$ tam giác dưới và có đường chéo dương.
3. Đặt $P = L^*$, và trả về $H$, $P$ và $U(g) = P\rho(g)P^{-1}$.
:::

Ma trận $H$ là Hermite và xác định dương theo @thm:msk-invariant-inner-product, nên bước 2 là phân tích Cholesky của A1, @thm:cholesky. Chứng minh ở đó dành cho các ma trận đối xứng thực, và nó vẫn đúng cho các ma trận Hermite khi thêm các liên hợp. Tính bất biến nói rằng $\rho(g)^*H\rho(g) = H$, và khi đó $U(g)^*U(g) = P^{-*}\rho(g)^*H\rho(g)P^{-1} = P^{-*}HP^{-1} = I$. Chi phí là $|G|$ phép nhân ma trận, một phép phân tích và thêm $2|G|$ phép nhân.

```go file=examples/A8/maschke/maschke.go region=unitarize
H = make(CMat, n)
for i := range H {
    H[i] = make([]complex128, n)
}
for _, M := range mats {
    MM := cmul(Adjoint(M), M)
    for i := range H {
        for j := range H[i] {
            H[i][j] += MM[i][j] / complex(float64(len(mats)), 0)
        }
    }
}
L := make(CMat, n) // Cholesky: H = L L*, L lower triangular
for i := range L {
    L[i] = make([]complex128, n)
}
for j := 0; j < n; j++ {
    s := H[j][j]
    for k := 0; k < j; k++ {
        s -= L[j][k] * cmplx.Conj(L[j][k])
    }
    L[j][j] = complex(math.Sqrt(real(s)), 0)
    for i := j + 1; i < n; i++ {
        t := H[i][j]
        for k := 0; k < j; k++ {
            t -= L[i][k] * cmplx.Conj(L[j][k])
        }
        L[i][j] = t / L[j][j]
    }
}
P = Adjoint(L)
Pinv := upperInverse(P)
for _, M := range mats {
    U = append(U, cmul(cmul(P, M), Pinv))
}
```

Phép kiểm thử chạy thuật toán này trên sáu ma trận của tam giác. Nó tìm được $H$ như trên với sai số $10^{-12}$, kiểm tra $U(g)^*U(g) = I$ với sai số $10^{-12}$, và kiểm tra rằng $U(r)$ là phép quay một góc $120^\circ$.

::: check chk:msk-unitary
1. Cho $C_2 = \{1, g\}$ tác động lên $\mathbb{C}^2$ bởi $\rho(g) = \begin{pmatrix} 1 & 1 \\ 0 & -1 \end{pmatrix}$. Tìm $H = \frac{1}{2}(I + \rho(g)^*\rho(g))$.
2. Nếu $g$ có cấp $6$ thì $\rho(g)$ có thể có những trị riêng nào?
3. Trên $\mathbb{R}$, vì sao phép trượt $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ không là $\rho(g)$ của một biểu diễn trực giao?
:::
