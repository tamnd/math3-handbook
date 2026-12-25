---
title: "Hàm điều hòa trên một nhóm"
source: content/G17-geometric-group-theory/03-growth/05-grow-harmonic.md
source_hash: "4e8f9e1e"
translator: agent
reviewed_by: ""
---

Với một nhóm giải được, ta đã biết một đồng cấu đến $\mathbb{Z}$. Với một nhóm vô hạn bất kỳ có tăng trưởng đa thức, ta không biết đồng cấu nào như vậy, và ta phải tìm một đồng cấu. Ý tưởng của Kleiner là trước hết tìm một lớp hàm rộng hơn [@kleiner2010]. Một đồng cấu $f \colon G \to \mathbb{R}$ thỏa mãn $f(xs) + f(xs^{-1}) = 2f(x)$. Vậy $f(x)$ là trung bình cộng của các giá trị tại các đỉnh kề của $x$. Ta chỉ giữ lại tính chất này.

Từ đây trở đi, ta phải phân biệt bên trái và bên phải. Các đỉnh kề của $x$ là các $xs$, ở bên phải. Nhóm tác động lên các hàm từ bên trái, bởi $(g \cdot f)(x) = f(g^{-1}x)$.

::: definition def:grow-harmonic (Hàm điều hòa trên một nhóm)
Cho $S$ là một tập phần tử sinh hữu hạn đối xứng của $G$. Một **hàm điều hòa trên một nhóm** $G$ đối với $S$ là một hàm $f \colon G \to \mathbb{R}$ với
$$ f(x) = \frac{1}{|S|} \sum_{s \in S} f(xs) \qquad \text{với mọi } x \in G . $$ {#eq:grow-harmonic}
:::

Hàm $f$ là Lipschitz với hằng số $L$ nếu $|f(xs) - f(x)| \leq L$ với mọi $x \in G$ và $s \in S$. Khi đó $|f(x) - f(y)| \leq L \, d(x, y)$, nhờ đi dọc theo một đường trắc địa. Ta viết $\operatorname{Lip}(f)$ cho số $L$ nhỏ nhất như vậy, và đặt
$$ |\nabla f|^2(x) = \sum_{s \in S} |f(xs) - f(x)|^2 . $$ {#eq:grow-gradient}
Nếu $f$ là điều hòa, thì $g \cdot f$ cũng vậy, và $\operatorname{Lip}(g \cdot f) = \operatorname{Lip}(f)$. Lý do là $g^{-1}(xs) = (g^{-1}x)s$. Vậy $G$ tác động bằng các ánh xạ tuyến tính lên không gian các hàm Lipschitz điều hòa.

::: lemma lem:grow-maximum (Nguyên lý cực đại)
1. Một hàm điều hòa có giá trị lớn nhất là hàm hằng. Vậy một hàm điều hòa chỉ có hữu hạn giá trị là hàm hằng.
2. Cho $G$ vô hạn và $n \geq 1$. Nếu $f \colon B(n) \to \mathbb{R}$ thỏa mãn @eq:grow-harmonic với mọi $x \in B(n - 1)$, thì $f$ đạt giá trị lớn nhất của nó tại một phần tử có độ dài $n$.
:::

::: proof
Cho $f(x) = m$ là giá trị lớn nhất. Trung bình cộng của các số $f(xs) \leq m$ là $m$, nên tất cả chúng đều bằng $m$. Trong phần 1, ta đi tiếp từ $x$ dọc theo các cạnh và đến được mỗi phần tử. Trong phần 2, ta làm như vậy chừng nào còn ở trong $B(n - 1)$. Có một đường đi từ $x$ đến một phần tử nằm ngoài $B(n - 1)$. Phần tử đầu tiên trên đường đi này mà không thuộc $B(n - 1)$ có độ dài $n$, và $f$ có giá trị $m$ tại đó.
:::

::: example ex:grow-harmonic (Mặt phẳng và nhóm Heisenberg)
Cho $S = \{ x^{\pm 1}, y^{\pm 1} \}$ trong cả hai nhóm.

Trên $\mathbb{Z}^2$, các hàm $1$, $p$, $q$, $pq$ và $p^2 - q^2$ của $(p, q)$ là điều hòa (@fig:grow-harmonic). Ba hàm đầu là Lipschitz, còn hai hàm cuối thì không. Không có hàm Lipschitz điều hòa nào khác ngoài các tổ hợp $\alpha + \beta p + \gamma q$. Thật vậy, với $f$ điều hòa, hiệu $u(p, q) = f(p + 1, q) - f(p, q)$ là điều hòa, vì $\mathbb{Z}^2$ là abel. Nếu $f$ là Lipschitz, thì $u$ bị chặn, và trên $\mathbb{Z}^2$ một hàm điều hòa bị chặn là hàm hằng (@exr:grow-bounded-harmonic). Điều tương tự đúng với hướng kia. Vậy các hàm Lipschitz điều hòa tạo thành một không gian có số chiều $3$.

Trên $H(\mathbb{Z})$, bốn đỉnh kề của $(p, q, r)$ là $(p \pm 1, q, r)$ và $(p, q \pm 1, r \pm p)$. Vậy các hàm $p$, $q$ và $r$ là điều hòa. Nhưng $r$ không phải là Lipschitz, vì nó thay đổi một lượng $p$ dọc theo một cạnh.
:::

::: figure fig:grow-harmonic {fig=g17-grow-harmonic width=1.0}
Các hàm điều hòa trên $\mathbb{Z}^2$. (a) Các giá trị của $pq$. Tại $(2, 1)$, giá trị $2$ là trung bình cộng của bốn giá trị $3$, $1$, $4$ và $0$ xung quanh nó. (b) Hàm điều hòa trên $B(10)$ với các giá trị $1$, $0$, $-1$ trên mặt cầu khi $q > 0$, $q = 0$, $q < 0$, được tính bằng @alg:grow-harmonic. Màu xanh là dương và màu đỏ là âm, và dấu chấm càng lớn thì giá trị tuyệt đối càng lớn.
:::

## Toán tử lấy trung bình

Cho $\ell^2(G)$ là không gian Hilbert gồm các hàm $f \colon G \to \mathbb{C}$ với $\|f\|^2 = \sum |f(x)|^2 < \infty$. Với $g \in G$, đặt $(\rho(g)f)(x) = f(xg)$. Đây là một toán tử unita, $\rho(gh) = \rho(g)\rho(h)$, và toán tử liên hợp của $\rho(g)$ là $\rho(g^{-1})$. Đặt
$$ A = \frac{1}{|S|} \sum_{s \in S} \rho(s) , \qquad \Delta = 1 - A . $$
Vì $S$ đối xứng, $A$ và $\Delta$ là tự liên hợp. Từ $\|\rho(s)f - f\|^2 = 2\|f\|^2 - 2 \operatorname{Re} \langle f, \rho(s)f \rangle$ ta được
$$ \langle f, \Delta f \rangle = \frac{1}{2|S|} \sum_{s \in S} \| \rho(s)f - f \|^2 \geq 0 . $$ {#eq:grow-energy}
Vậy $\Delta$ là một toán tử dương. Một hàm là điều hòa nếu $\Delta f = 0$. Nhưng trong $\ell^2(G)$, điều này không cho điều gì mới.

::: lemma lem:grow-laplacian (Toán tử $\Delta$)
Cho $G$ vô hạn.

1. Toán tử $\Delta$ là đơn ánh trên $\ell^2(G)$.
2. Nếu $G$ có tăng trưởng dưới hàm mũ, thì với mỗi $\epsilon > 0$ có $f \in \ell^2(G)$ với $\|f\| = 1$ và $\langle f, \Delta f \rangle < \epsilon$.
:::

::: proof
*1.* Nếu $\Delta f = 0$, thì $\rho(s)f = f$ với mọi $s \in S$ theo @eq:grow-energy. Vậy $f$ là hàm hằng, và một hàm hằng trên một nhóm vô hạn chỉ nằm trong $\ell^2(G)$ nếu nó là $0$.

*2.* Cho $1_{B(n)}$ là hàm có giá trị $1$ trên $B(n)$ và $0$ ở những chỗ khác. Bình phương chuẩn của nó là $b(n)$. Hàm $\rho(s)1_{B(n)}$ ứng với tập $B(n)s^{-1}$, tập này nằm trong $B(n + 1)$ và cũng có $b(n)$ phần tử. Vậy có không quá $b(n + 1) - b(n)$ phần tử nằm trong $B(n)s^{-1}$ mà không nằm trong $B(n)$. Có đúng bấy nhiêu phần tử nằm trong $B(n)$ mà không nằm trong $B(n)s^{-1}$. Theo @eq:grow-energy, hàm $f = b(n)^{-1/2} \, 1_{B(n)}$ có
$$ \langle f, \Delta f \rangle \leq \frac{1}{2|S|} \cdot |S| \cdot \frac{2(b(n + 1) - b(n))}{b(n)} = \frac{b(n + 1)}{b(n)} - 1 . $$
Nếu số này ít nhất là $\epsilon$ với mọi $n$, thì $b(n) \geq (1 + \epsilon)^n$, và $G$ sẽ có tăng trưởng theo hàm mũ.
:::

## Sự tồn tại

Các hàm của phần 2 gần như điều hòa đối với chuẩn, nhưng chúng phẳng. Ta cần các hàm có độ dốc không nhỏ. Căn bậc hai của $\Delta$ tạo ra sự cân bằng, vì $\|\sqrt\Delta f\|^2 = \langle f, \Delta f \rangle$ là tổng bình phương của các độ dốc, sai khác thừa số $\frac{1}{2|S|}$ (@eq:grow-energy).

::: theorem thm:grow-harmonic-exists (Sự tồn tại của các hàm Lipschitz điều hòa)
Cho $G$ là một nhóm hữu hạn sinh vô hạn có tăng trưởng dưới hàm mũ, và $S$ là một tập phần tử sinh hữu hạn đối xứng. Khi đó có một hàm Lipschitz điều hòa $F \colon G \to \mathbb{R}$ không phải là hàm hằng.
:::

::: proof
*Bước 1: các hàm có độ dốc $1$ và $\Delta f$ nhỏ.* Theo @prop:gelf-square-root, có một toán tử dương $R$ trên $\ell^2(G)$ với $R^2 = \Delta$. Vậy $\|Rf\|^2 = \langle f, \Delta f \rangle$. Nếu $Rf = 0$, thì $\Delta f = 0$ và $f = 0$. Vậy $R$ là tự liên hợp và đơn ánh, và theo @prop:sptr-kernel-range, miền giá trị của nó trù mật. Ta khẳng định rằng với mỗi $k \geq 1$ có $f_k$ với
$$ \| R f_k \| = 1 , \qquad \| \Delta f_k \| \leq \frac1k . $$ {#eq:grow-sequence}
Giả sử không có hàm nào như vậy với một $k$ nào đó. Với $h = Rf \neq 0$ trong miền giá trị, điều này nói rằng $\|Rh\| = \|\Delta f\| > \frac1k \|h\|$. Miền giá trị trù mật và $R$ liên tục, nên $\|Rh\| \geq \frac1k \|h\|$ với mọi $h \in \ell^2(G)$. Khi đó $\langle h, \Delta h \rangle = \|Rh\|^2 \geq k^{-2} \|h\|^2$ với mọi $h$, trái với phần 2 của @lem:grow-laplacian.

*Bước 2: các hàm trên $G$.* Theo @eq:grow-energy, tổng của các số $\| \rho(s) f_k - f_k \|^2$ theo $s \in S$ là $2|S| \cdot \|Rf_k\|^2 = 2|S|$. Vậy với mỗi $k$, một trong các số đó ít nhất là $2$. Có một $s_0 \in S$ xuất hiện với vô hạn $k$, và ta chỉ giữ lại các $k$ này. Cho $v_k$ là vectơ đơn vị theo hướng của $\rho(s_0) f_k - f_k$, và đặt
$$ F_k(g) = \operatorname{Re} \langle v_k, \rho(g) f_k - f_k \rangle \qquad \text{với } g \in G . $$
Khi đó $F_k(1) = 0$ và $F_k(s_0) = \| \rho(s_0) f_k - f_k \| \geq \sqrt2$. Với $s \in S$, ta có
$$ F_k(gs) - F_k(g) = \operatorname{Re} \langle v_k, \rho(g) (\rho(s) f_k - f_k) \rangle . $$
Vì $\rho(g)$ là unita, môđun của số này không quá $\| \rho(s) f_k - f_k \| \leq \sqrt{2|S|}$. Trung bình cộng theo $s$ là $-\operatorname{Re} \langle v_k, \rho(g) \Delta f_k \rangle$, và môđun của nó không quá $\| \Delta f_k \| \leq \frac1k$.

*Bước 3: một giới hạn.* Với mỗi $g$, các số $F_k(g)$ bị chặn bởi $\sqrt{2|S|} \, |g|$. Cho $g_1, g_2, \dots$ là một danh sách các phần tử của $G$. Chọn một dãy con của $F_k$ hội tụ tại $g_1$, một dãy con của dãy này hội tụ tại $g_2$, và cứ như vậy. Dãy đường chéo hội tụ tại mỗi $g$ đến một số $F(g)$. Ba kết quả của Bước 2 vẫn đúng khi chuyển qua giới hạn. Vậy $\operatorname{Lip}(F) \leq \sqrt{2|S|}$, $F$ là điều hòa, $F(1) = 0$ và $F(s_0) \geq \sqrt2$.
:::

Mục tiếp theo cho thấy chỉ có ít hàm như vậy.

## Hàm điều hòa trên một hình cầu

Trên một hình cầu, ta có thể tính toán. Cho $G$ vô hạn, và chọn các giá trị tùy ý trên mặt cầu bán kính $n$. Có đúng một hàm trên $B(n)$ với các giá trị này mà điều hòa tại các điểm của $B(n - 1)$. Để thấy điều này, cho $E(f)$ là tổng của $|f(xs) - f(x)|^2$ theo mọi $x \in B(n - 1)$ và $s \in S$. Ở đây, một cạnh bên trong $B(n - 1)$ được tính một nửa cho mỗi hướng. Hàm $E$ là một hàm bậc hai của các giá trị bên trong, và nó nhỏ nhất tại nơi mọi đạo hàm riêng của nó bằng $0$. Điều kiện này chính là @eq:grow-harmonic. Giá trị nhỏ nhất tồn tại. Hiệu của hai nghiệm có các giá trị $0$ trên mặt cầu, nên hiệu này là $0$ theo @lem:grow-maximum.

::: algorithm alg:grow-harmonic (Mở rộng điều hòa)
*Đầu vào:* các phần tử của $B(n)$ trong một nhóm vô hạn cùng với các đỉnh kề của chúng, và các giá trị $f(x)$ với $|x| = n$. *Đầu ra:* hàm điều hòa trên $B(n)$ với các giá trị này.

1. Chọn các giá trị ban đầu với $|x| < n$. Tính $r(x) = \sum_s (f(xs) - f(x))$ với các $x$ này, và đặt $p = r$.
2. Chừng nào $\|r\|$ còn lớn hơn một cận cho trước, chuyển $f$ theo hướng $p$ đến nơi $E$ nhỏ nhất, và tính $r$ mới. Sau đó lấy một hướng $p$ mới theo quy tắc của [[conjugate-gradient|phương pháp gradient liên hợp]].
:::

Một vòng của bước 2 cần khoảng $|S| \, b(n - 1)$ phép tính.

```go file=examples/G17/growth/harmonic.go region=harmonic
// Extend changes f[0], ..., f[m-1] so that f is harmonic at these points.
// The other values stay. next[x] has the places of the points xs. It makes
// the sum of the squares (f(xs) - f(x))^2 least by conjugate gradients.
func Extend(next [][]int, m int, f []float64, eps float64) {
    slope := func(f []float64) []float64 {
        r := make([]float64, m)
        for x := range r {
            for _, y := range next[x] {
                r[x] += f[y] - f[x]
            }
        }
        return r
    }
    r := slope(f)
    p := make([]float64, len(f)) // the direction of a step, 0 on the sphere
    copy(p, r)
    for size := dot(r, r); size > eps*eps; {
        q := slope(p)
        step := -size / dot(q, p[:m])
        for x := range r {
            f[x] += step * p[x]
            r[x] += step * q[x]
        }
        last := size
        size = dot(r, r)
        for x := range r {
            p[x] = r[x] + size/last*p[x]
        }
    }
}
```

::: check chk:grow-harmonic
1. Hàm $p^2 + q^2$ có điều hòa trên $\mathbb{Z}^2$ không? Hàm $p^3 - 3pq^2$ thì sao?
2. Một nhóm hữu hạn có những hàm điều hòa nào?
3. Cho $u$ là hàm điều hòa trên $G$ và $g \in G$. Hàm $x \mapsto u(xg)$ có luôn điều hòa không?
:::
