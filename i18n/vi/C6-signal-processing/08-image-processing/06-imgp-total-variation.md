---
title: "Giữ lại các cạnh"
source: content/C6-signal-processing/08-image-processing/06-imgp-total-variation.md
source_hash: "2b1faccc"
translator: agent
reviewed_by: ""
---

Nhiễu có các hiệu lớn ở khắp nơi, còn một bức ảnh gồm vài vật thể chỉ có chúng trên các đường viền. Vậy ta tìm một ảnh gần với dữ liệu và có tổng độ lớn của các hiệu nhỏ.

::: definition def:imgp-total-variation (Biến phân toàn phần rời rạc)
Với một ảnh $u$ có $M$ hàng và $N$ cột, cho $(Du)[i, j] \in \mathbb{R}^2$ là cặp các sai phân tiến
$$ \big( u[i, j+1] - u[i, j], \; u[i+1, j] - u[i, j] \big) . $$
Sai phân thứ nhất là $0$ ở cột cuối và sai phân thứ hai là $0$ ở hàng cuối. **Biến phân toàn phần rời rạc** của $u$ là
$$ \operatorname{TV}(u) = \sum_{i=0}^{M-1} \sum_{j=0}^{N-1} |(Du)[i, j]| . $$ {#eq:imgp-tv}
:::

::: lean def:imgp-total-variation
:::

Với một hàng, đây là tổng của các số $|u[j+1] - u[j]|$, như trong @def:bv-variation. Một bước nhảy có độ cao $h$ có biến phân $h$, và mọi đoạn dốc đơn điệu giữa hai đầu ấy cũng vậy. Vì thế thước đo này không ưu tiên đoạn dốc. Một tổng các bình phương thì ưu tiên nó: một đoạn dốc gồm $n$ phần bằng nhau có $n \cdot (\frac hn)^2 = \frac{h^2}{n}$.

**Khử nhiễu bằng biến phân toàn phần** cho $f$ với tham số $\lambda > 0$ là bài toán
$$ \min_u \; \tfrac12 \lVert u - f \rVert^2 + \lambda \operatorname{TV}(u) . $$ {#eq:imgp-rof}
Rudin, Osher và Fatemi đề xuất nó năm 1992, ở dạng có một ràng buộc [@rudinosherfatemi1992]. Đối ngẫu biến nó thành một bài toán trơn.

Cho $D^{\mathsf T}$ là chuyển vị của ánh xạ tuyến tính $D \colon \mathbb{R}^{M \times N} \to (\mathbb{R}^2)^{M \times N}$. Ta gọi một trường $p$ gồm các vectơ $p[i,j] \in \mathbb{R}^2$ là *chấp nhận được* nếu $|p[i, j]| \le 1$ với mọi $i, j$.

::: theorem thm:imgp-chambolle (Đối ngẫu của khử nhiễu bằng biến phân toàn phần) {lean="none: the dual of total variation denoising needs convex duality for a problem in finite dimension with the projection onto a product of discs, which Mathlib does not give in this form"}
Cho $f$ là một ảnh và $\lambda > 0$.

1. Bài toán @eq:imgp-rof có đúng một nghiệm $u^*$. Nghiệm đó là $u^* = f - \lambda D^{\mathsf T} p^*$, trong đó $p^*$ là một trường chấp nhận được bất kỳ có giá trị nhỏ nhất của
$$ F(p) = \tfrac12 \lVert f - \lambda D^{\mathsf T} p \rVert^2 . $$ {#eq:imgp-dual}
2. Vậy $u^* = f - P(f)$, trong đó $P$ là phép chiếu trực giao lên tập lồi compact $\{ \lambda D^{\mathsf T} p : p \text{ chấp nhận được} \}$.
3. Nếu $u = f - \lambda D^{\mathsf T} p$ với một $p$ chấp nhận được, và $p[i,j] \cdot (Du)[i,j] = |(Du)[i,j]|$ với mọi $i, j$, thì $u = u^*$.
:::

::: proof
Hàm mục tiêu trong @eq:imgp-rof liên tục, lồi ngặt, và tiến đến $\infty$ khi $\lVert u \rVert \to \infty$. Vậy nó có đúng một điểm cực tiểu $u^*$. Ta áp dụng @thm:ldual-fenchel cho $\frac12 \lVert u - f \rVert^2 + g(Du)$ với $g(z) = \lambda \sum |z[i,j]|$. Hàm liên hợp của số hạng thứ nhất là $\frac12 \lVert w \rVert^2 + \langle w, f \rangle$. Hàm liên hợp $g^*(y)$ là $0$ nếu mọi $|y[i,j]| \le \lambda$, và là $\infty$ trong trường hợp còn lại. Ta viết $y = -\lambda p$. Bài toán đối ngẫu là làm cho
$$ -\tfrac12 \lVert \lambda D^{\mathsf T} p \rVert^2 + \langle \lambda D^{\mathsf T} p, f \rangle = \tfrac12 \lVert f \rVert^2 - \tfrac12 \lVert f - \lambda D^{\mathsf T} p \rVert^2 $$
lớn nhất trên các $p$ chấp nhận được. Các trường chấp nhận được lập thành một tập compact, nên có một điểm cực đại $p^*$, và nó là một điểm cực tiểu của $F$. Với mọi $p^*$ như vậy, điều kiện thứ nhất trong @eq:ldual-fenchel-kkt là $-\lambda D^{\mathsf T} p^* = u^* - f$. Đó là phần 1.

Tập trong phần 2 là ảnh của một tập lồi compact qua một ánh xạ tuyến tính, nên nó compact và lồi. Theo phần 1, $\lambda D^{\mathsf T} p^*$ là điểm của tập này gần $f$ nhất.

Với phần 3, cho $v$ là một ảnh bất kỳ. Theo bất đẳng thức Cauchy-Schwarz trong $\mathbb{R}^2$, $\operatorname{TV}(v) \ge \sum p[i,j] \cdot (Dv)[i,j] = \langle D^{\mathsf T} p, v \rangle$, với dấu bằng khi $v = u$. Vậy $\lambda \operatorname{TV}(v) \ge \lambda \operatorname{TV}(u) + \langle f - u, v - u \rangle$. Cộng thêm đẳng thức $\frac12 \lVert v - f \rVert^2 = \frac12 \lVert u - f \rVert^2 + \langle u - f, v - u \rangle + \frac12 \lVert v - u \rVert^2$. Tổng thu được nói rằng giá trị của hàm mục tiêu tại $v$ ít nhất bằng giá trị của nó tại $u$.
:::

Trung bình của ảnh được giữ nguyên: $D$ đưa các ảnh hằng về $0$, nên các phần tử của $D^{\mathsf T} p$ có tổng $0$.

::: example ex:imgp-step (Một bước nhảy không có nhiễu)
Cho $f = (0, 0, 0, 0, 4, 4, 4, 4)$ là một hàng và $\lambda = 2$. Ta đoán rằng nghiệm là một bước nhảy ở cùng vị trí. Với một hàng, các thành phần thứ hai của $p$ không quan trọng, và ta liệt kê các thành phần thứ nhất. Trường $p = (\frac14, \frac12, \frac34, 1, \frac34, \frac12, \frac14, 0)$ là chấp nhận được. Phần tử cuối của nó là $0$, vì không có hiệu nào ứng với nó. Với $p[-1] = 0$, $(D^{\mathsf T} p)[j] = p[j-1] - p[j]$ là $-\frac14$ ở nửa bên trái và $\frac14$ ở nửa bên phải. Vậy
$$ u = f - 2 D^{\mathsf T} p = (0.5, 0.5, 0.5, 0.5, 3.5, 3.5, 3.5, 3.5) . $$
Hiệu khác không duy nhất của nó là $3$, tại vị trí có $p = 1$. Theo phần 3 của @thm:imgp-chambolle, đây là nghiệm. Bước nhảy giữ nguyên vị trí và mất $1$ trong độ cao $4$ của nó.
:::

Cũng trường này dùng được cho một bước nhảy có độ cao $h$ với $m_1$ phần tử ở bên trái và $m_2$ phần tử ở bên phải. Nếu $\lambda (\frac{1}{m_1} + \frac{1}{m_2}) \le h$, phía trái tăng thêm $\frac{\lambda}{m_1}$ và phía phải giảm đi $\frac{\lambda}{m_2}$. Với $\lambda$ lớn hơn, chính trường đó nhân với $\frac{h}{\lambda} \big( \frac{1}{m_1} + \frac{1}{m_2} \big)^{-1} < 1$ là chấp nhận được và cho ảnh hằng bằng trung bình. Vậy theo phần 3, ảnh hằng này là nghiệm.

## Tính nghiệm

Hàm $F$ lồi và trơn, với gradient $-\lambda D u$ khi $u = f - \lambda D^{\mathsf T} p$. Gradient này có hằng số Lipschitz $\lambda^2 \lVert D \rVert^2 \le 8 \lambda^2$, vì $\lVert D \rVert \le \sqrt 8$ (@exr:imgp-gradient-norm). Phép chiếu lên tập các trường chấp nhận được chia mỗi vectơ dài hơn $1$ cho độ dài của nó. Vậy @def:prox-fista áp dụng được với bước $\frac{1}{8\lambda^2}$.

::: algorithm alg:imgp-chambolle (Khử nhiễu bằng biến phân toàn phần)
Đầu vào: một ảnh $f$ có $m$ hàng và $n$ cột, tham số $\lambda$ viết là `l`, và `steps`, số các bước. `Diff` là $D$ và `DiffT` là $D^{\mathsf T}$. Các trường $p$ và $q$ bắt đầu từ $0$.

```go file=examples/C6/imaging/variation.go region=chambolle
primal := func(x, y Image) Image { // u = f - l D^T p
    v := DiffT(x, y)
    return New(m, n, func(i, j int) float64 { return f[i][j] - l*v[i][j] })
}
t := 1.0
for step := 0; step < steps; step++ {
    dx, dy := Diff(primal(qx, qy))
    next := (1 + math.Sqrt(1+4*t*t)) / 2
    for i := range px {
        for j := range px[i] {
            x := qx[i][j] + dx[i][j]/(8*l)
            y := qy[i][j] + dy[i][j]/(8*l)
            r := math.Max(1, math.Hypot(x, y))
            x, y = x/r, y/r // the projection onto the unit disc
            qx[i][j] = x + (t-1)/next*(x-px[i][j])
            qy[i][j] = y + (t-1)/next*(y-py[i][j])
            px[i][j], py[i][j] = x, y
        }
    }
    t = next
}
return primal(px, py)
```
:::

Cho $p_k$ là trường sau $k$ bước và $u_k = f - \lambda D^{\mathsf T} p_k$. Điểm bắt đầu $p_0 = 0$ có khoảng cách đến $p^*$ không vượt quá $\sqrt{MN}$, nên @thm:prox-fista-rate cho
$$ F(p_k) - F(p^*) \le \frac{16 \, \lambda^2 M N}{(k+1)^2} , \qquad \lVert u_k - u^* \rVert \le \frac{\sqrt{32} \, \lambda \sqrt{MN}}{k + 1} . $$ {#eq:imgp-rate}
Cận thứ hai suy ra từ cận thứ nhất. Vì $u^* = f - P(f)$, ta có $\langle u^*, u_k - u^* \rangle \ge 0$, nên $\frac12 \lVert u_k - u^* \rVert^2 \le \frac12 \lVert u_k \rVert^2 - \frac12 \lVert u^* \rVert^2$. Với bước nhảy của @ex:imgp-step, căn của sai số bình phương trung bình là $0.157$ sau $10$ bước và $0.0026$ sau $50$ bước. Cận cho $1.03$ và $0.222$.

@fig:imgp-total-variation cho thấy phương pháp này trên một bức ảnh có hai hình, mỗi hình chỉ có một mức xám.

::: figure fig:imgp-total-variation {fig=c6-imgp-total-variation width=0.9}
Một hình tròn có giá trị $1$ và một góc có giá trị $0.5$ với nhiễu $0.2$, bộ lọc Gauss có độ rộng $0.8$, và khử nhiễu bằng biến phân toàn phần với $\lambda = 0.2$.
:::

Căn của sai số bình phương trung bình là $0.101$ với bộ lọc Gauss. Độ rộng $0.8$ là tốt nhất trong tám độ rộng từ $0.6$ đến $2$. Khử nhiễu bằng biến phân toàn phần có sai số $0.044$. Biến phân toàn phần giảm từ $1510$ của bức ảnh có nhiễu xuống $164$, còn bức ảnh sạch có $163$. Nhưng một bức ảnh có độ sáng thay đổi dần sẽ bị các bậc thang nhỏ, và các hoa văn nhỏ mất đi cùng với nhiễu.

::: check chk:imgp-total-variation
1. Tính $\operatorname{TV}$ của một ảnh bằng $0$ trừ một điểm ảnh ở bên trong có giá trị $1$.
2. Nghiệm của @eq:imgp-rof là gì nếu $f$ là hằng?
3. Một bước nhảy có $m_1 = 10$, $m_2 = 40$ và độ cao $1$. Nó thấp đi bao nhiêu khi $\lambda = 2$?
:::
