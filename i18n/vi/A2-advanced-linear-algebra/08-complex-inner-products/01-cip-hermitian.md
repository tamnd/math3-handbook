---
title: Tích trong Hermite
source: content/A2-advanced-linear-algebra/08-complex-inner-products/01-cip-hermitian.md
source_hash: "bcbf6536"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{R}^n$ độ dài của một vectơ đến từ tích vô hướng. Trong $\mathbb{C}^n$ cùng công thức đó thất bại ngay. Vectơ $(1, i)$ cho $1 \cdot 1 + i \cdot i = 0$, và vectơ $(1, 2i)$ cho $1 - 4 = -3$, nên "bình phương độ dài" có thể bằng 0 hoặc âm. Với một số phức, bình phương khoảng cách tới 0 không phải là $z^2$ mà là $|z|^2 = \overline{z} z$. Vậy tích cho độ dài trong $\mathbb{C}^n$ phải lấy liên hợp các phần tử của một trong hai vectơ. Mục này tìm các quy tắc của tích đó và biến chúng thành một định nghĩa.

## Tích trong của $\mathbb{C}^n$

Với $z$ và $w$ trong $\mathbb{C}^n$ đặt
$$ \langle z, w \rangle = \overline{z_1} w_1 + \overline{z_2} w_2 + \dots + \overline{z_n} w_n . $$ {#eq:cip-standard}
Khi đó $\langle z, z \rangle = |z_1|^2 + \dots + |z_n|^2$, dương với $z \neq 0$. Phép liên hợp nằm ở vectơ thứ nhất, nên tích này tuyến tính theo vị trí thứ hai. Đổi chỗ hai vectơ thì mỗi số hạng bị lấy liên hợp, nên $\langle w, z \rangle = \overline{\langle z, w \rangle}$.

::: example ex:cip-c2 (Một phép tính trong $\mathbb{C}^2$)
Lấy $z = (1 + i, 1 + 2i)$ và $w = (3, 1 - i)$. Liên hợp của các phần tử của $z$ là $1 - i$ và $1 - 2i$, nên
$$ \langle z, w \rangle = (1 - i) \cdot 3 + (1 - 2i)(1 - i) = (3 - 3i) + (-1 - 3i) = 2 - 6i . $$
Theo thứ tự kia, $\langle w, z \rangle = 3(1 + i) + (1 + i)(1 + 2i) = (3 + 3i) + (-1 + 3i) = 2 + 6i$, là liên hợp của $\langle z, w \rangle$. Độ dài của $z$ đến từ $\langle z, z \rangle = |1 + i|^2 + |1 + 2i|^2 = 2 + 5 = 7$, nên $\lVert z \rVert = \sqrt 7$.
:::

@fig:cip-c2-vector vẽ $z$ thành hai mũi tên, mỗi mũi tên trong mặt phẳng của một phần tử, cùng với $iz$. Đọc trong $\mathbb{R}^4$, các vectơ $z$ và $iz$ vuông góc. Nhưng $\langle z, iz \rangle = i\langle z, z \rangle = 7i$: tích trong phức xem $iz$ là một bội của $z$.

::: figure fig:cip-c2-vector {fig=a2-cip-c2-vector width=0.9}
Vectơ $z = (1 + i, 1 + 2i)$ của $\mathbb{C}^2$ được vẽ thành hai mũi tên (tô màu), mỗi mũi tên trong mặt phẳng phức của một phần tử. Các mũi tên nét đứt cho thấy $iz = (-1 + i, -2 + i)$: mỗi mũi tên quay một phần tư vòng và giữ nguyên độ dài. Đọc trong $\mathbb{R}^4$, $z$ và $iz$ vuông góc, nhưng $\langle z, iz \rangle = 7i$.
:::

Ở dạng ma trận, viết $z^*$ cho hàng $(\overline{z_1}, \dots, \overline{z_n})$. Khi đó $\langle z, w \rangle = z^* w$, một hàng nhân một cột. Điều này thay cho công thức $\mathbf{u} \cdot \mathbf{v} = \mathbf{u}^{\mathsf T}\mathbf{v}$ của A1.

## Định nghĩa

Ta lấy ba tính chất của @eq:cip-standard làm định nghĩa.

::: definition def:cip-hermitian-inner-product (Tích trong Hermite)
Cho $V$ là một không gian vectơ trên $\mathbb{C}$. Một **tích trong Hermite** trên $V$ gán cho mỗi cặp vectơ $u$, $v$ của $V$ một số phức $\langle u, v \rangle$ sao cho với mọi $u$, $v$, $w$ trong $V$ và mọi số phức $c$:

1. $\langle u, v + w \rangle = \langle u, v \rangle + \langle u, w \rangle$ và $\langle u, cv \rangle = c\langle u, v \rangle$ (tuyến tính theo vị trí thứ hai);
2. $\langle v, u \rangle = \overline{\langle u, v \rangle}$ (đối xứng liên hợp);
3. $\langle v, v \rangle \ge 0$, và $\langle v, v \rangle = 0$ chỉ khi $v = 0$ (tính dương).

Một **không gian tích trong phức** là một không gian vectơ trên $\mathbb{C}$ cùng với một tích trong Hermite. Độ dài của $v$ là $\lVert v \rVert = \sqrt{\langle v, v \rangle}$, và $u$ và $v$ trực giao khi $\langle u, v \rangle = 0$.
:::

::: lean def:cip-hermitian-inner-product
:::

Quy tắc 2 với $u = v$ cho $\langle v, v \rangle = \overline{\langle v, v \rangle}$, nên $\langle v, v \rangle$ là số thực, và quy tắc 3 có nghĩa. Quy tắc 1 và 2 cùng nhau cho cách tích hoạt động ở vị trí thứ nhất:
$$ \langle u + w, v \rangle = \langle u, v \rangle + \langle w, v \rangle, \qquad \langle cu, v \rangle = \overline{c}\,\langle u, v \rangle . $$ {#eq:cip-first-slot}
Với công thức thứ hai, $\langle cu, v \rangle = \overline{\langle v, cu \rangle} = \overline{c}\,\overline{\langle v, u \rangle} = \overline{c}\langle u, v \rangle$. Một ánh xạ có hai tính chất này là [tuyến tính liên hợp]{.idx}. Một hàm của hai vectơ tuyến tính theo một vị trí và tuyến tính liên hợp theo vị trí kia là [nửa song tuyến tính]{.idx}.

Khi mọi vectơ và mọi vô hướng đều thực, phép liên hợp không làm gì cả. Khi đó ba quy tắc là các quy tắc của một [[inner-product|tích trong]] thực (@def:inner-product, A1). Vậy mọi chứng minh trong chương này không dùng $i$ cũng đúng trên $\mathbb{R}$.

::: check chk:cip-first-slot
Cho $\langle u, v \rangle = 2 + i$. Tìm $\langle iu, v \rangle$, $\langle u, iv \rangle$ và $\langle v, u \rangle$.
:::

## Chuyển vị liên hợp

Với ma trận, hàng $z^*$ gồm các liên hợp có một dạng tổng quát.

::: definition def:cip-conjugate-transpose (Chuyển vị liên hợp)
**Chuyển vị liên hợp** của một ma trận phức $A$ cỡ $m \times n$ là ma trận $A^*$ cỡ $n \times m$ với các phần tử $(A^*)_{jk} = \overline{a_{kj}}$. Nó là chuyển vị của $A$ với mỗi phần tử được lấy liên hợp.
:::

::: lean def:cip-conjugate-transpose
:::

Chẳng hạn,
$$ A = \begin{pmatrix} 1 & i \\ 2 - i & 3 \end{pmatrix}, \qquad A^* = \begin{pmatrix} 1 & 2 + i \\ -i & 3 \end{pmatrix} . $$
Với một ma trận thực, $A^* = A^{\mathsf T}$. Các quy tắc của phép chuyển vị chuyển sang được, nhưng một vô hướng đi ra ngoài thì bị lấy liên hợp:
$$ (A + B)^* = A^* + B^*, \quad (cA)^* = \overline{c}A^*, \quad (AB)^* = B^*A^*, \quad (A^*)^* = A . $$
Chuyển vị liên hợp chuyển một ma trận từ vị trí này sang vị trí kia của tích trong. Với $A$ cỡ $m \times n$, $z$ trong $\mathbb{C}^n$ và $w$ trong $\mathbb{C}^m$,
$$ \langle Az, w \rangle = (Az)^* w = z^* A^* w = \langle z, A^*w \rangle . $$ {#eq:cip-move}
@sec:cip-adjoint biến @eq:cip-move thành toán tử liên hợp của một ánh xạ tuyến tính.

## Thêm các tích trong khác

::: example ex:cip-weighted (Một tích có trọng số)
Cho $p_1, \dots, p_n$ là các số thực dương. Khi đó $\langle z, w \rangle_p = p_1\overline{z_1}w_1 + \dots + p_n\overline{z_n}w_n$ là một tích trong Hermite trên $\mathbb{C}^n$. Quy tắc 2 cần mỗi $p_k$ là số thực, và quy tắc 3 cần mỗi $p_k$ dương.
:::

::: example ex:cip-functions (Các hàm phức trên một đường tròn)
Cho $V$ là không gian các hàm liên tục $f : [0, 2\pi] \to \mathbb{C}$ với $f(0) = f(2\pi)$. Một hàm như vậy là $f = g + ih$ với $g$ và $h$ thực liên tục, và tích phân của nó là $\int f = \int g + i\int h$. Đặt
$$ \langle f, g \rangle = \frac{1}{2\pi}\int_0^{2\pi} \overline{f(x)}\,g(x)\,dx . $$ {#eq:cip-integral}
Quy tắc 1 và 2 suy ra từ các quy tắc của tích phân. Với quy tắc 3, $\langle f, f \rangle = \frac{1}{2\pi}\int_0^{2\pi} |f(x)|^2\,dx$, và lập luận của A1 cho một hàm liên tục chỉ ra rằng đại lượng này dương khi $f \neq 0$. Các hàm $e_k(x) = e^{ikx}$ với các số nguyên $k$ nằm trong $V$. Với $j \neq k$,
$$ \langle e_j, e_k \rangle = \frac{1}{2\pi}\int_0^{2\pi} e^{-ijx}e^{ikx}\,dx = \frac{1}{2\pi}\left[\frac{e^{i(k - j)x}}{i(k - j)}\right]_0^{2\pi} = 0, $$
vì $e^{2\pi i(k - j)} = 1$. Với $j = k$ hàm dưới dấu tích phân bằng 1, nên $\langle e_k, e_k \rangle = 1$. Các hàm $e_k$ trực chuẩn, và @sec:cip-fourier xây dựng trên sự kiện này.
:::

## Thứ tự kia của các vị trí

Nhiều sách, trong đó có Axler [@axler2024] và Halmos [@halmos1958], đặt phép liên hợp ở vectơ thứ hai. Tích $(u, v)$ của họ tuyến tính theo vị trí thứ nhất, và $(u, v) = \langle v, u \rangle$. Ta chọn tích tuyến tính theo vị trí thứ hai, vì ba lý do. Vật lý viết $\langle u | v \rangle$ với phép liên hợp ở bên trái, theo Dirac [@dirac1939]. Thư viện Lean Mathlib dùng cùng thứ tự này. Và $\langle z, w \rangle = z^*w$ đọc từ trái sang phải.

::: pitfall pit:cip-order (Trộn lẫn hai thứ tự)
Trong một cuốn sách dùng thứ tự kia, $(cu, v) = c\,(u, v)$. Nếu chép nguyên văn, nó sẽ nói $\langle cu, v \rangle = c\langle u, v \rangle$, điều này sai với $c = i$. Trước khi chép một công thức, hãy viết lại mỗi $(x, y)$ thành $\langle y, x \rangle$.
:::

## Tính tích trong

Gói Go `cmat` của cuốn sách này lưu các vectơ phức dưới dạng các slice `complex128`. Hàm `Inner` tính @eq:cip-standard, với phép liên hợp ở đối số thứ nhất.

```go file=examples/A2/cmat/cmat.go region=inner
var s complex128
for k := range u {
    s += cmplx.Conj(u[k]) * v[k]
}
return s
```

Các kiểm thử của gói kiểm tra @ex:cip-c2, các quy tắc tuyến tính và @eq:cip-move trên dữ liệu ngẫu nhiên.
