---
title: Hạt nhân và đối hạt nhân
source: content/F6-category-theory/09-abelian-categories/03-abc-kernels.md
source_hash: "5056be66"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa hạt nhân và đối hạt nhân của một cấu xạ trong một phạm trù có vật không, bằng các tính chất phổ dụng. Một hạt nhân là một bộ cân bằng với cấu xạ không, và nó là một đơn cấu. Trong một phạm trù tiền cộng tính, một cấu xạ là đơn cấu khi và chỉ khi hạt nhân của nó bằng không. Với các ma trận nguyên, dạng chuẩn Smith tính được cả hạt nhân lẫn đối hạt nhân.

## Định nghĩa

Hạt nhân của một đồng cấu $f \colon A \to B$ giữa các nhóm abel là một nhóm con $K$ cùng với phép nhúng $k \colon K \to A$, và $f \circ k = 0$. Mỗi đồng cấu $g \colon W \to A$ thỏa $f \circ g = 0$ đều nhận giá trị trong $K$, nên $g = k \circ u$ với đúng một $u \colon W \to K$. Tính chất này xác định $k$ sai khác một đẳng cấu mà không cần đến phần tử.

::: definition def:abc-kernel (Hạt nhân và đối hạt nhân)
Cho $\mathcal{C}$ là một phạm trù có một vật không, và cho $f \colon X \to Y$ là một cấu xạ. Một **hạt nhân của cấu xạ** $f$ là một cấu xạ $k \colon K \to X$ thỏa $f k = 0$, sao cho với mỗi cấu xạ $g \colon W \to X$ thỏa $f g = 0$ có đúng một $u \colon W \to K$ thỏa $g = k u$. Một **đối hạt nhân** của $f$ là một cấu xạ $c \colon Y \to C$ thỏa $c f = 0$, sao cho với mỗi $h \colon Y \to V$ thỏa $h f = 0$ có đúng một $v \colon C \to V$ thỏa $h = v c$.
:::

::: lean def:abc-kernel
:::

Ta viết $\ker f \to X$ cho một hạt nhân và $Y \to \operatorname{coker} f$ cho một đối hạt nhân, và ta cũng viết $\ker f$ và $\operatorname{coker} f$ cho các vật của chúng. Một hạt nhân của $f$ là một [[equalizer]] của $f$ và $0 \colon X \to Y$ (@def:lim-equalizer), vì $f g = 0 g$ nói rằng $f g = 0$. Trong $\mathsf{Ab}$ đây là @prop:lim-kernel-equalizer. Một đối hạt nhân là một [[coequalizer]] của $f$ và $0$. Vậy một hạt nhân là duy nhất sai khác một đẳng cấu duy nhất, giống như mọi [[categorical-limit|giới hạn]]. Một hạt nhân là một đơn cấu: nếu $k u = k u'$, thì $g = k u$ thỏa $f g = 0$, và tính duy nhất của $u$ cho $u = u'$. Theo đối ngẫu, một đối hạt nhân là một toàn cấu. Sau đây là bốn ví dụ.

1. *Môđun.* Trong $\mathsf{Ab}$ và trong $\mathsf{Mod}_R$, hạt nhân của $f$ là phép nhúng của môđun con $\{x : f(x) = 0\}$, và đối hạt nhân là ánh xạ thương $B \to B / \operatorname{im} f$ (@def:modh-quotient). Một đồng cấu $h \colon B \to V$ thỏa $h f = 0$ triệt tiêu trên $\operatorname{im} f$, nên nó phân tích qua thương theo đúng một cách.
2. *Nhóm.* Trong $\mathsf{Grp}$, hạt nhân của $f \colon G \to H$ là phép nhúng của [[group-kernel|hạt nhân]] thông thường. Đối hạt nhân là thương $H \to H / N$, trong đó $N$ là [[normal-closure|bao đóng chuẩn tắc]] của $f(G)$. Một đồng cấu triệt tiêu $f(G)$ thì triệt tiêu $N$. Ảnh $f(G)$ là một nhóm con không nhất thiết chuẩn tắc, nên $H/N$ có thể nhỏ hơn ta tưởng.
3. *Tập có điểm gốc.* Trong $\mathsf{Set}_\ast$, hạt nhân của $f \colon (X, x_0) \to (Y, y_0)$ là phép nhúng của nghịch ảnh $f^{-1}(y_0)$, với điểm gốc $x_0$. Đối hạt nhân là ánh xạ $Y \to Y / f(X)$ co $f(X)$ về điểm gốc và không động đến các điểm khác.
4. *Ma trận.* Trong $\mathrm{Mat}_K$, cho $A \colon m \to n$ là một ma trận cỡ $n \times m$ có hạng $r$. Một hạt nhân là ma trận cỡ $m \times (m - r)$ có các cột tạo thành một cơ sở của không gian null của $A$. Một đối hạt nhân là một ma trận cỡ $(n - r) \times n$ có các hàng tạo thành một cơ sở của không gian null của $A^{\mathsf{T}}$.

## Hạt nhân và đơn cấu

Trong $\mathsf{Ab}$, một đồng cấu là đơn ánh khi và chỉ khi hạt nhân của nó là $0$. Chứng minh dùng phép trừ: $f(x) = f(x')$ cho $f(x - x') = 0$. Một phạm trù không có phần tử để trừ, nhưng một phạm trù tiền cộng tính có hiệu của các cấu xạ.

::: proposition prop:abc-mono-kernel (Đơn cấu và hạt nhân)
Cho $\mathcal{C}$ là một phạm trù có một vật không, và cho $f \colon X \to Y$.

1. Nếu $f$ là một [[monomorphism]], thì $0 \to X$ là một hạt nhân của $f$.
2. Nếu $\mathcal{C}$ tiền cộng tính, thì các điều sau tương đương: $f$ là một đơn cấu; mỗi $g$ thỏa $f g = 0$ đều bằng $0$; cấu xạ $0 \to X$ là một hạt nhân của $f$.
:::

::: proof
Với phần 1, cho $g \colon W \to X$ thỏa $f g = 0$. Khi đó $f g = f 0$, nên $g = 0$ vì $f$ là đơn cấu. Vậy $g$ phân tích qua $0 \to X$, và cách phân tích $W \to 0$ là duy nhất. Vậy $0 \to X$ là một hạt nhân của $f$.

Với phần 2, phát biểu thứ nhất suy ra phát biểu thứ hai, như trong phần 1. Giả sử có phát biểu thứ hai, và cho $f g = f g'$. Khi đó $f (g - g') = f g - f g' = 0$ theo tính song tuyến tính, nên $g - g' = 0$ và $g = g'$. Vậy $f$ là đơn cấu. Phát biểu thứ hai và phát biểu thứ ba tương đương, vì một cấu xạ $g \colon W \to X$ phân tích qua $0 \to X$ khi và chỉ khi $g = 0$.
:::

::: lean prop:abc-mono-kernel
:::

Phần 2 sai khi không có cấu trúc tiền cộng tính. Trong $\mathsf{Set}_\ast$, cho $f \colon \{\ast, a, b\} \to \{\ast, c\}$ gửi $\ast$ tới $\ast$ và cả $a$ lẫn $b$ tới $c$. Nghịch ảnh của điểm gốc là $\{\ast\}$, nên hạt nhân của $f$ là $0$. Nhưng $f$ không đơn ánh, nên nó không phải là một đơn cấu. Đối ngẫu của @prop:abc-mono-kernel nói rằng trong một phạm trù tiền cộng tính, $f$ là một [[epimorphism]] khi và chỉ khi $Y \to 0$ là một đối hạt nhân của $f$. Trong $\mathsf{Ab}$, điều này nói rằng một toàn cấu là toàn ánh, vì $B / \operatorname{im} f = 0$.

## Tính hạt nhân của các ma trận nguyên

Một ma trận nguyên cỡ $n \times k$, gọi là $A$, là một đồng cấu $\mathbb{Z}^k \to \mathbb{Z}^n$. Hạt nhân của nó trong $\mathsf{Ab}$ là một nhóm con của $\mathbb{Z}^k$, và nhóm con này tự do (@thm:snf-submodule-free). Đối hạt nhân của nó là nhóm $\mathbb{Z}^n / A \mathbb{Z}^k$. [[smith-normal-form|Dạng chuẩn Smith]] $P A Q = D$ (@thm:snf-smith) tìm được cả hai. Ở đây $P$ và $Q$ là các ma trận nguyên khả nghịch, và $D$ có các phần tử đường chéo $d_1 \mid d_2 \mid \dots \mid d_r$, tất cả đều khác không, và các số không ở những chỗ khác.

::: algorithm alg:abc-kernel (Hạt nhân và đối hạt nhân của một ma trận nguyên) {lean="none: Mathlib chỉ chứng minh rằng dạng chuẩn Smith tồn tại mà không tính hai ma trận khả nghịch và ma trận đường chéo, và các bước còn lại đọc ra từ dạng này"}
1. tính $P$, $Q$ và $D = P A Q$ ở dạng chuẩn Smith, với hạng $r$
2. gọi $K$ là ma trận cỡ $k \times (k - r)$ gồm các cột $r + 1, \dots, k$ của $Q$
3. gọi $T$ là danh sách các $d_i$ với $d_i > 1$
4. trả về $K$ làm một cơ sở của $\ker A$, và $\operatorname{coker} A \cong \mathbb{Z}^{n - r} \oplus \bigoplus_{d \in T} \mathbb{Z}/d$
:::

Các cột ở bước 2 nằm trong hạt nhân, vì $A Q = P^{-1} D$ và cột $j$ của $D$ bằng không với $j > r$. Chúng sinh ra hạt nhân. Nếu $A x = 0$, viết $x = Q y$, khi đó $D y = P A x = 0$, nên $y_j = 0$ với $j \le r$. Chúng độc lập vì $Q$ khả nghịch. Với đối hạt nhân, $P$ đưa $A \mathbb{Z}^k = A Q \mathbb{Z}^k$ lên $D \mathbb{Z}^k$, nên $\mathbb{Z}^n / A \mathbb{Z}^k \cong \mathbb{Z}^n / D \mathbb{Z}^k$, chính là tổng ở bước 4. Chi phí là chi phí của dạng chuẩn Smith (@alg:snf-smith). Hàm `KernelCokernel` gọi gói `smith` của A4.

```go file=examples/F6/abelian/abelian.go region=kernel
s := smith.Smith[*big.Int](smith.Int{}, smith.Ints(a))
k := len(a[0])
var ker [][]*big.Int
for j := s.Rank; j < k; j++ { // A Q e_j = P^{-1} D e_j = 0
    v := make([]*big.Int, k)
    for i := range v {
        v[i] = s.Q[i][j]
    }
    ker = append(ker, v)
}
coker := smith.StructureOf(a) // Z^{n-r} ⊕ Z/d_1 ⊕ ... ⊕ Z/d_r
```

@fig:abc-kernel chạy thuật toán trên một ma trận cỡ $2 \times 3$.

::: figure fig:abc-kernel {fig=f6-abc-kernel width=0.95}
Hạt nhân và đối hạt nhân của ma trận nguyên $A$ có các hàng $(2, 4, 4)$ và $(-6, 6, 12)$, xem như một ánh xạ $\mathbb{Z}^3 \to \mathbb{Z}^2$, qua dạng chuẩn Smith của nó. Bên trái: các ma trận nguyên khả nghịch $P$ và $Q$ với $P A Q = D$, trong đó $D$ có các phần tử đường chéo $2$ và $6$ và cột thứ ba bằng không. Bên phải: dãy khớp $0 \to \mathbb{Z} \to \mathbb{Z}^3 \to \mathbb{Z}^2 \to \mathbb{Z}/2 \oplus \mathbb{Z}/6 \to 0$. Cột thứ ba $(-2, 4, -3)$ của $Q$ sinh ra hạt nhân, và đường chéo của $D$ cho đối hạt nhân. Chương trình kiểm tra $P A Q = D$, $\det P = 1$ và $\det Q = -1$. Nó kiểm tra rằng $A k = 0$ và các phần tử của $k$ có ƯCLN bằng $1$, và rằng $\mathbb{Z}^2 / A \mathbb{Z}^3$ có $12$ lớp, bằng ƯCLN của các định thức con cỡ $2 \times 2$ là $36$, $48$ và $24$ của $A$.
:::

Trên $\mathbb{Q}$, cùng ma trận đó có hạt nhân số chiều $1$ và đối hạt nhân $0$, vì hạng của nó là $2$. Trên $\mathbb{Z}$, đối hạt nhân $\mathbb{Z}/2 \oplus \mathbb{Z}/6$ ghi lại phần xoắn mà phép tính hữu tỉ bỏ sót. Hạt nhân trên $\mathbb{Z}$ là tập các điểm nguyên trên đường thẳng hạt nhân hữu tỉ, sinh bởi vectơ nguyên thủy $(-2, 4, -3)$.

::: check chk:abc-kernels
1. Tìm hạt nhân và đối hạt nhân của phép nhân với $4$ trên $\mathbb{Z}/12$.
2. Trong $\mathsf{Grp}$, tìm đối hạt nhân của phép nhúng nhóm thay phiên $A_3$ vào $S_3$.
3. Tìm hạt nhân và đối hạt nhân của ma trận nguyên $\left(\begin{smallmatrix} 2 & 4 \end{smallmatrix}\right)$ xem như một ánh xạ $\mathbb{Z}^2 \to \mathbb{Z}$.
:::
