---
title: Chuẩn và cơ sở trực chuẩn
source: content/A2-advanced-linear-algebra/08-complex-inner-products/02-cip-orthonormal.md
source_hash: "94a8a592"
translator: agent
reviewed_by: ""
---

Định lý Pythagore, bất đẳng thức Cauchy-Schwarz và cơ sở trực chuẩn chuyển sang từ A1 với vài chỗ sửa nhỏ, và các chỗ sửa đều đến từ một công thức. Với các vectơ $u$ và $v$, các quy tắc của @def:cip-hermitian-inner-product cho
$$ \lVert u + v \rVert^2 = \langle u + v, u + v \rangle = \lVert u \rVert^2 + \langle u, v \rangle + \langle v, u \rangle + \lVert v \rVert^2 = \lVert u \rVert^2 + 2\operatorname{Re}\langle u, v \rangle + \lVert v \rVert^2 , $$ {#eq:cip-expand}
vì $a + \overline{a} = 2\operatorname{Re} a$. Chỉ phần thực của $\langle u, v \rangle$ xuất hiện, và thay đổi này chạy suốt mục.

## Độ dài và định lý Pythagore

Độ dài thỏa $\lVert cv \rVert = |c|\,\lVert v \rVert$ với mọi số phức $c$, vì $\langle cv, cv \rangle = \overline{c}c\langle v, v \rangle = |c|^2\lVert v \rVert^2$. Nói riêng $\lVert iv \rVert = \lVert v \rVert$, như @fig:cip-c2-vector đã cho thấy.

Nếu $u$ và $v$ trực giao thì @eq:cip-expand cho $\lVert u + v \rVert^2 = \lVert u \rVert^2 + \lVert v \rVert^2$. Trên $\mathbb{R}$ chiều ngược lại cũng đúng, nhưng trên $\mathbb{C}$ thì sai. Trong $\mathbb{C}^1$ lấy $u = 1$ và $v = i$. Khi đó $\lVert u + v \rVert^2 = |1 + i|^2 = 2 = \lVert u \rVert^2 + \lVert v \rVert^2$, nhưng $\langle u, v \rangle = \overline{1}\,i = i \neq 0$. Định lý Pythagore chỉ thấy phần thực của $\langle u, v \rangle$.

Phân tích trực giao của A1 chuyển sang được với hệ số ở đúng vị trí. Cho $e \neq 0$ và đặt $c = \langle e, v \rangle / \lVert e \rVert^2$. Khi đó
$$ \langle e, v - ce \rangle = \langle e, v \rangle - c\,\lVert e \rVert^2 = 0 , $$
nên $v = ce + w$ với $w = v - ce$ trực giao với $e$. Vectơ mà ta chiếu nằm ở vị trí tuyến tính.

## Bất đẳng thức Cauchy-Schwarz

::: theorem thm:cip-cauchy-schwarz (Cauchy-Schwarz)
Với mọi vectơ $u$ và $v$ của một không gian tích trong phức,
$$ |\langle u, v \rangle| \le \lVert u \rVert\,\lVert v \rVert . $$
Dấu bằng xảy ra khi và chỉ khi một trong hai vectơ $u$ và $v$ là bội của vectơ kia.
:::

::: proof
Nếu $u = 0$, cả hai vế bằng 0, và $u = 0 \cdot v$. Cho $u \neq 0$. Viết $v = cu + w$ như trên, với $c = \langle u, v \rangle / \lVert u \rVert^2$ và $w$ trực giao với $u$. Các vectơ $cu$ và $w$ trực giao, nên định lý Pythagore cho
$$ \lVert v \rVert^2 = |c|^2\lVert u \rVert^2 + \lVert w \rVert^2 \ge |c|^2\lVert u \rVert^2 = \frac{|\langle u, v \rangle|^2}{\lVert u \rVert^2} . $$
Nhân với $\lVert u \rVert^2$ và lấy căn bậc hai. Dấu bằng xảy ra khi và chỉ khi $w = 0$, tức là $v = cu$ là một bội của $u$.
:::

::: lean thm:cip-cauchy-schwarz
:::

Đây là chứng minh của A1 (@thm:orth-cauchy-schwarz) với $|c|^2$ thay cho $c^2$. Theo @eq:cip-expand và $\operatorname{Re} a \le |a|$,
$$ \lVert u + v \rVert^2 \le \lVert u \rVert^2 + 2|\langle u, v \rangle| + \lVert v \rVert^2 \le \lVert u \rVert^2 + 2\lVert u \rVert\,\lVert v \rVert + \lVert v \rVert^2 = (\lVert u \rVert + \lVert v \rVert)^2 , $$
đây là bất đẳng thức tam giác.

## Đẳng thức phân cực

Độ dài của vài vectơ cho lại tích trong. Trên $\mathbb{R}$ hai độ dài là đủ (@exr:cip-polarization-real). Trên $\mathbb{C}$ ta cần bốn, mỗi độ dài cho một lũy thừa của $i$.

::: proposition prop:cip-polarization (Đẳng thức phân cực)
Với mọi vectơ $u$ và $v$ của một không gian tích trong phức,
$$ \langle u, v \rangle = \frac14 \sum_{k=0}^{3} i^k\,\lVert i^k u + v \rVert^2 = \frac14\left( \lVert u + v \rVert^2 - \lVert v - u \rVert^2 + i\lVert iu + v \rVert^2 - i\lVert v - iu \rVert^2 \right) . $$
:::

::: proof
Đặt $a = \langle u, v \rangle$. Theo @eq:cip-expand và @eq:cip-first-slot, $\lVert i^k u + v \rVert^2 = \lVert u \rVert^2 + \lVert v \rVert^2 + i^{-k}a + i^k\overline{a}$. Nhân với $i^k$ và cộng theo $k = 0, 1, 2, 3$. Vì $\sum_k i^k = 0$ và $\sum_k i^{2k} = 0$, chỉ còn lại $\sum_k a = 4a$.
:::

::: lean prop:cip-polarization
:::

Đẳng thức này có một ứng dụng mà @sec:cip-unitary cần. Cho $T$ là một ánh xạ tuyến tính với $\lVert Tv \rVert = \lVert v \rVert$ với mọi $v$. Khi đó $\lVert T(i^k u + v) \rVert = \lVert i^k u + v \rVert$, nên đẳng thức phân cực cho $\langle Tu, Tv \rangle = \langle u, v \rangle$. Một ánh xạ tuyến tính giữ nguyên độ dài thì giữ nguyên tích trong.

## Cơ sở trực chuẩn và tọa độ

Một danh sách $e_1, \dots, e_m$ là trực chuẩn khi $\langle e_j, e_k \rangle$ bằng 1 với $j = k$ và bằng 0 với $j \neq k$. Như trong A1, một danh sách trực chuẩn thì độc lập tuyến tính. Nếu $\sum_k c_ke_k = 0$ thì $0 = \langle e_j, \sum_k c_ke_k \rangle = c_j$ với mọi $j$.

Cho $e_1, \dots, e_n$ là một [[orthonormal-basis|cơ sở trực chuẩn]] của $V$, và viết $v = \sum_k c_ke_k$. Tích trong với $e_j$ lấy ra một hệ số, $\langle e_j, v \rangle = c_j$, nên
$$ v = \sum_{k=1}^{n} \langle e_k, v \rangle\,e_k . $$ {#eq:cip-coordinates}
Các tọa độ của $v$ là các tích trong $\langle e_k, v \rangle$, với vectơ cơ sở ở vị trí thứ nhất. Tích trong của hai vectơ và độ dài suy ra từ các tọa độ:
$$ \langle u, v \rangle = \sum_{k=1}^{n} \overline{\langle e_k, u \rangle}\,\langle e_k, v \rangle, \qquad \lVert v \rVert^2 = \sum_{k=1}^{n} |\langle e_k, v \rangle|^2 . $$ {#eq:cip-parseval}
Công thức thứ hai là [đẳng thức Parseval]{.idx}. Với công thức thứ nhất, khai triển cả hai vectơ theo @eq:cip-coordinates. Vậy trong các tọa độ trực chuẩn, mọi không gian tích trong phức số chiều $n$ đều giống $\mathbb{C}^n$ với @eq:cip-standard.

::: check chk:cip-coordinates
Trong $\mathbb{C}^2$ các vectơ $e_1 = (1, i)/\sqrt2$ và $e_2 = (1, -i)/\sqrt2$ trực chuẩn. Tìm các tọa độ của $v = (1, 0)$ trong cơ sở này.
:::

## Phép chiếu và bất đẳng thức Bessel

Cho $U$ là một không gian con với một cơ sở trực chuẩn $e_1, \dots, e_m$. Hình chiếu trực giao của $v$ lên $U$ là
$$ P_Uv = \sum_{k=1}^{m} \langle e_k, v \rangle\,e_k . $$ {#eq:cip-projection}
Mỗi $\langle e_j, v - P_Uv \rangle$ bằng 0, nên $v - P_Uv$ trực giao với $U$. Như trong A1 (@thm:best-approximation), $P_Uv$ là điểm của $U$ gần $v$ nhất.

::: proposition prop:cip-bessel (Bất đẳng thức Bessel)
Cho $e_1, \dots, e_m$ là một danh sách trực chuẩn trong một không gian tích trong phức $V$. Với mọi $v$ trong $V$,
$$ \sum_{k=1}^{m} |\langle e_k, v \rangle|^2 \le \lVert v \rVert^2 , $$
với dấu bằng khi và chỉ khi $v$ nằm trong bao tuyến tính của $e_1, \dots, e_m$.
:::

::: proof
Cho $U$ là bao tuyến tính của danh sách. Theo định lý Pythagore, $\lVert v \rVert^2 = \lVert P_Uv \rVert^2 + \lVert v - P_Uv \rVert^2$, và $\lVert P_Uv \rVert^2 = \sum_k |\langle e_k, v \rangle|^2$ theo @eq:cip-parseval trong $U$. Dấu bằng xảy ra khi và chỉ khi $v = P_Uv$.
:::

::: lean prop:cip-bessel
:::

Bất đẳng thức Bessel quan trọng trong các không gian hàm, nơi không có phần hữu hạn nào của danh sách $e_k$ của @ex:cip-functions là một cơ sở. @sec:cip-fourier dùng nó ở đó.

## Gram-Schmidt trên $\mathbb{C}$

[[gram-schmidt|Quá trình Gram-Schmidt]] của A1 (@alg:gram-schmidt) giữ nguyên các bước của nó trên $\mathbb{C}$. Mỗi hệ số có vectơ cơ sở mới ở vị trí thứ nhất, như trong @eq:cip-projection.

::: algorithm alg:cip-gram-schmidt (Gram-Schmidt trên $\mathbb{C}$)
1. đầu vào: các vectơ độc lập tuyến tính $a_1, \dots, a_n$ của một không gian tích trong phức
2. với $j = 1, \dots, n$:
3. | $w_j \leftarrow a_j$
4. | với $k = 1, \dots, j - 1$:
5. | | $r_{kj} \leftarrow \langle q_k, a_j \rangle$
6. | | $w_j \leftarrow w_j - r_{kj}q_k$
7. | $r_{jj} \leftarrow \lVert w_j \rVert$
8. | $q_j \leftarrow w_j / r_{jj}$
9. trả về $q_1, \dots, q_n$ và các số $r_{kj}$
:::

Bước 6 trừ đi hình chiếu của $a_j$ lên bao tuyến tính của $q_1, \dots, q_{j-1}$. Với các cột $a_j$ trong $A$, các $q_j$ trong $Q$ và các $r_{kj}$ trong ma trận tam giác trên $R$, ta có $A = QR$ và $Q^*Q = I$, phân tích QR phức.

::: example ex:cip-gram-schmidt (Hai vectơ của $\mathbb{C}^3$)
Lấy $a_1 = (1, i, 0)$ và $a_2 = (0, 1, 1)$. Trước hết, $\lVert a_1 \rVert^2 = 1 + |i|^2 = 2$, nên $q_1 = (1, i, 0)/\sqrt2$. Tiếp theo,
$$ r_{12} = \langle q_1, a_2 \rangle = \frac{1}{\sqrt2}\left(\overline{1} \cdot 0 + \overline{i} \cdot 1 + 0 \cdot 1\right) = \frac{-i}{\sqrt2} . $$
Khi đó $w_2 = a_2 - r_{12}q_1 = (0, 1, 1) + \tfrac{i}{2}(1, i, 0) = (\tfrac{i}{2}, \tfrac12, 1)$. Bình phương độ dài của nó là $\tfrac14 + \tfrac14 + 1 = \tfrac32$, nên $r_{22} = \sqrt{3/2}$ và $q_2 = (i, 1, 2)/\sqrt6$. Để kiểm tra, $\langle q_1, q_2 \rangle$ là một bội của $\overline{1} \cdot i + \overline{i} \cdot 1 = i - i = 0$.
:::

::: pitfall pit:cip-gram-schmidt-order (Hệ số theo thứ tự sai)
Hệ số $\langle a_j, q_k \rangle$ là liên hợp của số đúng. Trong @ex:cip-gram-schmidt nó cho $w' = a_2 - \tfrac{i}{\sqrt2}q_1 = (-\tfrac{i}{2}, \tfrac32, 1)$, và $\langle q_1, w' \rangle = -\sqrt2\,i \neq 0$. Lỗi này bị che khuất khi các hệ số là số thực, nên hãy kiểm thử mã trên dữ liệu phức.
:::

Gói Go `cqr` chạy quá trình cải biên: ngay khi biết $q_j$, nó bỏ phần dọc theo $q_j$ khỏi mọi cột về sau. Trong dấu phẩy động cách này mất ít tính trực giao hơn.

```go file=examples/A2/cqr/cqr.go region=gram-schmidt
for j := 0; j < n; j++ {
    v := cols[j] // a_j less its parts along q_0, ..., q_{j-1}
    size := cmat.Norm(v)
    if size <= tol*colNorm(a, j) {
        return nil, nil, ErrDependent
    }
    r[j][j] = complex(size, 0)
    qs[j] = make([]complex128, m)
    for i := range v {
        qs[j][i] = v[i] / complex(size, 0)
    }
    for k := j + 1; k < n; k++ { // remove the part along q_j
        c := cmat.Inner(qs[j], cols[k]) // <q_j, a_k>: q_j in the first slot
        r[j][k] = c
        for i := range cols[k] {
            cols[k][i] -= c * qs[j][i]
        }
    }
}
```

Các kiểm thử kiểm tra @ex:cip-gram-schmidt, $A = QR$ và $Q^*Q = I$ trên dữ liệu ngẫu nhiên, và lỗi khi có một cột phụ thuộc.
