---
title: SU(2) và SO(3)
source: content/G4-manifolds/12-lie-groups/07-lgp-su2-so3.md
source_hash: "a1f6130b"
translator: agent
reviewed_by: ""
---

Đồng nhất $\mathbb{R}^3$ với các quaternion thuần ảo $v = bi + cj + dk$, tức các quaternion có phần thực bằng $0$. Với một quaternion đơn vị $q$, ánh xạ $v \mapsto q v \bar{q}$ hóa ra là một phép quay. Lấy $q = i$. Khi đó $i \, i \, \bar{i} = i$, trong khi $i \, j \, \bar{i} = -ij i = -k i = -j$ và $i \, k \, \bar{i} = -iki = ji = -k$. Vậy $q = i$ cho phép quay một góc $\pi$ quanh trục $i$. Với $q = (1 + i)/\sqrt{2}$, cùng phép tính đó cho $j \mapsto k$ và $k \mapsto -j$, tức phép quay một góc $\pi/2$ quanh trục $i$. Góc quay bằng hai lần góc của $q$ tính từ $1$, và nửa góc này là nguồn gốc của mọi thứ trong mục này.

Với các quaternion thuần ảo $v$ và $w$, các quy tắc nhân @eq:lgp-hamilton cho
$$ vw = -\, v \cdot w + v \times w , $$ {#eq:lgp-pure-product}
trong đó tích vô hướng và tích có hướng là của $\mathbb{R}^3$. Đặc biệt $v^2 = -\lVert v \rVert^2$, và $vw = -wv$ khi $v \perp w$. Một quaternion $p$ là thuần ảo đúng khi $\bar{p} = -p$, và $\overline{pq} = \bar{q} \, \bar{p}$.

::: theorem thm:lgp-su2-so3 (Phủ kép của SO(3)) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Với một quaternion đơn vị $q \in S^3$, đặt $\rho(q)(v) = q v \bar{q}$ với $v$ thuần ảo.

1. $\rho(q) \in SO(3)$, và $q \mapsto \rho(q)$ là một đồng cấu nhóm Lie $\rho \colon S^3 \to SO(3)$.
2. Với một quaternion đơn vị thuần ảo $\mathbf{n}$ và $\theta \in \mathbb{R}$, $\rho(q)$ là phép quay $R(\mathbf{n}, \theta)$ với $q = \cos\frac{\theta}{2} + \sin\frac{\theta}{2} \, \mathbf{n}$.
3. $\rho$ là toàn ánh, và hạt nhân của nó là $\{1, -1\}$.
4. $d\rho_1(w) = 2\hat{w}$ với $w$ thuần ảo. Vậy $\rho$ là một vi phôi địa phương, và nó cảm sinh một vi phôi từ $S^3 / \{\pm 1\} = \mathbb{R}P^3$ lên $SO(3)$.
:::

::: proof
1. Nếu $v$ thuần ảo, thì $\overline{q v \bar{q}} = q \bar{v} \bar{q} = -q v \bar{q}$, nên $\rho(q)(v)$ thuần ảo, và $\rho(q)$ tuyến tính. Vì $|q v \bar{q}| = |q| \, |v| \, |\bar{q}| = |v|$, $\rho(q)$ là trực giao. Hơn nữa $\rho(pq)(v) = pq v \bar{q} \bar{p} = \rho(p) \rho(q) (v)$, và các phần tử của $\rho(q)$ là các đa thức bậc hai theo các tọa độ của $q$, nên $\rho$ là một đồng cấu trơn vào $O(3)$. Hàm $q \mapsto \det \rho(q)$ liên tục trên $S^3$ liên thông với các giá trị $\pm 1$, và nó bằng $1$ tại $q = 1$. Vậy $\rho(q) \in SO(3)$.
2. Viết $c = \cos\frac{\theta}{2}$ và $s = \sin\frac{\theta}{2}$. Vì $q$ giao hoán với $\mathbf{n}$, $\rho(q)(\mathbf{n}) = q \bar{q} \mathbf{n} = \mathbf{n}$. Cho $v \perp \mathbf{n}$ thuần ảo. Khi đó $v \mathbf{n} = -\mathbf{n} v$, nên $v \bar{q} = v(c - s\mathbf{n}) = (c + s\mathbf{n}) v = qv$. Do đó
$$ \rho(q)(v) = q^2 v = (c^2 - s^2 + 2cs \, \mathbf{n}) v = \cos\theta \, v + \sin\theta \, \mathbf{n} \times v , $$
theo @eq:lgp-pure-product với $\mathbf{n} \cdot v = 0$. Đây là phép quay một góc $\theta$ quanh $\mathbf{n}$ trong mặt phẳng $\mathbf{n}^{\perp}$.
3. Mỗi phép quay là một $R(\mathbf{n}, \theta)$ nào đó theo @lem:smf-axis, nên $\rho$ là toàn ánh theo 2. Nếu $\rho(q) = I$, thì $qv = vq$ với mọi $v$ thuần ảo. Với $q = a + bi + cj + dk$, hệ thức $qi = iq$ cho $c = d = 0$, và $qj = jq$ cho $b = 0$. Vậy $q = a = \pm 1$.
4. Với $w$ thuần ảo, đường cong $q(t) = (1 + tw)/|1 + tw|$ có $q(t) = 1 + tw + O(t^2)$, nên $\rho(q(t))(v) = v + t(wv - vw) + O(t^2) = v + 2t \, w \times v + O(t^2)$ theo @eq:lgp-pure-product. Vậy $d\rho_1(w) = 2\hat{w}$, là đơn ánh. Cả hai không gian đều có số chiều $3$, nên $d\rho_1$ là một đẳng cấu. Từ $\rho \circ L_q = L_{\rho(q)} \circ \rho$, $d\rho_q$ là một đẳng cấu với mọi $q$, và $\rho$ là một vi phôi địa phương theo @thm:tgt-inverse-function. Theo 3, $\rho(p) = \rho(q)$ đúng khi $p = \pm q$. Vậy $\rho$ cảm sinh một song ánh từ $\mathbb{R}P^3 = S^3/\{\pm 1\}$ lên $SO(3)$, song ánh này là một vi phôi địa phương, nên là một vi phôi.
:::

Đồng cấu $\rho$ là **phủ kép của SO(3)**, hay phủ kép spin. Trong các ma trận của @eq:lgp-quaternion-matrix, nó là một đồng cấu $SU(2) \to SO(3)$, và phần 4 nói rằng đạo hàm của nó gửi cơ sở $X_k$ của $\mathfrak{su}(2)$ trong @sec:lgp-lie-algebra tới $A_k$. Vậy đẳng cấu đại số Lie $\mathfrak{su}(2) \cong \mathfrak{so}(3)$ tìm được ở đó là đạo hàm của một ánh xạ giữa các nhóm mà không phải là đẳng cấu. Phần 4 cũng cho một chứng minh thứ hai của @prop:smf-so3-ball (@fig:lgp-su2 vẽ phủ này). Trong quả cầu bán kính $\pi$, điểm $\theta \mathbf{n}$ là $\rho(q)$ với $q = \cos\frac{\theta}{2} + \sin\frac{\theta}{2}\mathbf{n}$. Vậy quả cầu là ảnh của nửa trên đóng của $S^3$, nơi phần thực ít nhất bằng $0$, với các điểm biên được dán theo từng cặp.

::: figure fig:lgp-su2 {fig=g4-lgp-su2 width=1.0}
Phủ kép $\rho \colon S^3 \to SO(3)$. (a) Đường tròn lớn $q(\theta) = \cos\frac{\theta}{2} + \sin\frac{\theta}{2} k$ của $S^3$, vẽ trong ảnh qua phép chiếu nổi của $S^3$ từ điểm $-i$, với $q$ và $-q$ được đánh dấu cùng một màu. Cả hai đều cho cùng một phép quay. (b) Ánh xạ bình phương của một đường tròn: góc $\frac{\theta}{2}$ của $q$ trên đường tròn trong so với góc $\theta$ của $\rho(q)$ trên đường tròn ngoài. Khi $\theta$ chạy một vòng quanh đường tròn ngoài, điểm trong chỉ chạy nửa vòng, từ $1$ đến $-1$.
:::

Phép quay $R(\mathbf{n}, \theta)$ trở về $I$ tại $\theta = 2\pi$, nhưng phép nâng $q(\theta) = \cos\frac{\theta}{2} + \sin\frac{\theta}{2}\mathbf{n}$ của nó đến $-1$. Nó cần $\theta = 4\pi$ để trở về $1$. Đây là gốc rễ của spin trong cơ học lượng tử, nơi các trạng thái của một electron sống trên $SU(2)$ chứ không phải trên $SO(3)$.

## Tính phủ kép

Ma trận của $\rho(q)$ với $q = a + bi + cj + dk$ đến từ @eq:lgp-pure-product bằng cách khai triển $q e_j \bar{q}$ với $e_1, e_2, e_3 = i, j, k$:
$$ \rho(q) = \begin{pmatrix} a^2 + b^2 - c^2 - d^2 & 2(bc - ad) & 2(bd + ac) \\ 2(bc + ad) & a^2 - b^2 + c^2 - d^2 & 2(cd - ab) \\ 2(bd - ac) & 2(cd + ab) & a^2 - b^2 - c^2 + d^2 \end{pmatrix} . $$ {#eq:lgp-rotation-matrix}
Các phần tử là bậc hai, nên $q$ và $-q$ cho cùng một ma trận, như phần 3 nói. Vì lý do này các chương trình đồ họa lưu các phép quay dưới dạng quaternion đơn vị: một tích các phép quay tốn một tích quaternion, và sai số làm tròn được khử bằng cách chia cho $|q|$.

::: algorithm alg:lgp-su2-so3 (Phép quay của một quaternion đơn vị)
Đầu vào: một quaternion đơn vị $q = a + bi + cj + dk$.

1. Với $j = 1, 2, 3$, gọi $e_j$ là phần tử thứ $j$ trong $i, j, k$.
2. Tính $v = q e_j \bar{q}$ bằng hai tích Hamilton.
3. Đặt các tọa độ $i, j, k$ của $v$ vào cột $j$.

Đầu ra: ma trận @eq:lgp-rotation-matrix của $\rho(q)$.
:::

```go file=examples/G4/liegroup/liegroup.go region=su2so3
// Quat is the quaternion a + b i + c j + d k.
type Quat [4]float64

// QMul returns the Hamilton product pq, with i^2 = j^2 = k^2 = ijk = -1.
func QMul(p, q Quat) Quat {
    return Quat{
        p[0]*q[0] - p[1]*q[1] - p[2]*q[2] - p[3]*q[3],
        p[0]*q[1] + p[1]*q[0] + p[2]*q[3] - p[3]*q[2],
        p[0]*q[2] - p[1]*q[3] + p[2]*q[0] + p[3]*q[1],
        p[0]*q[3] + p[1]*q[2] - p[2]*q[1] + p[3]*q[0],
    }
}

// Conj returns the conjugate a - b i - c j - d k.
func Conj(q Quat) Quat { return Quat{q[0], -q[1], -q[2], -q[3]} }

// RotationOf returns the matrix of the map v -> q v q* on the pure quaternions, for a unit quaternion q. Its
// column j is q e_j q*, where e_1, e_2, e_3 are i, j, k.
func RotationOf(q Quat) Mat {
    r := Zero(3)
    for j := 0; j < 3; j++ {
        var e Quat
        e[j+1] = 1
        v := QMul(QMul(q, e), Conj(q))
        for i := 0; i < 3; i++ {
            r[i][j] = v[i+1]
        }
    }
    return r
}
```

Các phép thử kiểm tra, với các quaternion đơn vị ngẫu nhiên, rằng `RotationOf(q)` trực giao với định thức $1$, rằng $q$ và $-q$ cho cùng một ma trận, và rằng $\rho(pq) = \rho(p) \rho(q)$. Với một trục và một góc, chúng cũng so sánh `RotationOf` của $\cos\frac{\theta}{2} + \sin\frac{\theta}{2}\mathbf{n}$ với @eq:lgp-rodrigues cho $\theta\mathbf{n}$, tức là phần 2 của @thm:lgp-su2-so3 trong số học dấu phẩy động.

## Một vòng lặp không co lại được

Đặt $\gamma(t) = R(e_3, t)$ với $t \in [0, 2\pi]$, một vòng lặp trong $SO(3)$ tại $I$, và gọi $\gamma^2$ là vòng lặp $R(e_3, t)$ với $t \in [0, 4\pi]$, chạy hai vòng. Để so sánh chúng, ta nâng các đường đi qua $\rho$. Với $g \in SO(3)$, chọn $q_g$ với $\rho(q_g) = g$, và đặt
$$ V_g = \{ A \in SO(3) : \operatorname{tr}(g^{-1}A) > -1 \} , $$
tức các phép quay $g \, R(\mathbf{n}, \theta)$ với $|\theta| < \pi$. Trên $V_I$ ta viết ra một nghịch đảo của $\rho$. Với $A \in V_I$, đặt $s(A) = a + bi + cj + dk$, trong đó
$$ a = \tfrac{1}{2}\sqrt{1 + \operatorname{tr} A} , \qquad (b, c, d) = \frac{(A_{32} - A_{23}, \; A_{13} - A_{31}, \; A_{21} - A_{12})}{4a} . $$ {#eq:lgp-section}
Vì $\operatorname{tr} A > -1$ trên $V_I$, nên $a > 0$ ở đó, và $s$ liên tục. Với $q = a + bi + cj + dk$ trong $S^3$, @eq:lgp-rotation-matrix cho $\operatorname{tr} \rho(q) = 3a^2 - b^2 - c^2 - d^2 = 4a^2 - 1$. Các phần tử của nó cũng cho $\rho(q)_{32} - \rho(q)_{23} = 4ab$, $\rho(q)_{13} - \rho(q)_{31} = 4ac$ và $\rho(q)_{21} - \rho(q)_{12} = 4ad$. Vậy nếu $\rho(q) = A \in V_I$, thì $a \ne 0$, và $s(A)$ bằng $q$ nếu $a > 0$ và bằng $-q$ nếu $a < 0$. Vì $\rho$ là toàn ánh, $\rho \circ s$ là ánh xạ đồng nhất của $V_I$, và $\rho^{-1}(V_I)$ là hợp rời của $s(V_I)$, nơi $a > 0$, và $-s(V_I)$, nơi $a < 0$. Vì $\rho(q_g q) = g \rho(q)$, nghịch ảnh $\rho^{-1}(V_g)$ là $q_g \rho^{-1}(V_I)$, hợp rời của các tập mở $\pm q_g \, s(V_I)$. Trên mỗi tập đó, $\rho$ là một song ánh liên tục lên $V_g$ với nghịch đảo liên tục $A \mapsto \pm q_g \, s(g^{-1}A)$.

::: lemma lem:lgp-lifting (Nâng qua phủ kép) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $K$ là $[a, b]$ hoặc một hình chữ nhật $[a, b] \times [c, d]$, cho $f \colon K \to SO(3)$ liên tục, cho $k_0$ là một đỉnh của $K$, và cho $\rho(q_0) = f(k_0)$. Khi đó có đúng một ánh xạ liên tục $\tilde{f} \colon K \to S^3$ với $\rho \circ \tilde{f} = f$ và $\tilde{f}(k_0) = q_0$.
:::

::: proof
Tính duy nhất: nếu $\tilde{f}_1$ và $\tilde{f}_2$ là hai phép nâng như vậy, thì $\tilde{f}_2(k) = \pm \tilde{f}_1(k)$ tại mỗi $k$ theo phần 3 của @thm:lgp-su2-so3. Các tập nơi $\tilde{f}_2 = \tilde{f}_1$ và nơi $\tilde{f}_2 = -\tilde{f}_1$ là đóng, rời nhau và phủ $K$. Vì $K$ liên thông và tập thứ nhất chứa $k_0$, nó là toàn bộ $K$. Sự tồn tại: các tập $f^{-1}(V_g)$ tạo thành một phủ mở của tập compact $K$. Phủ này có một số Lebesgue $\lambda > 0$: mỗi quả cầu trong $K$ bán kính $\lambda$ nằm trong một phần tử của phủ. Nếu không, có các $k_m \in K$ sao cho quả cầu bán kính $1/m$ tâm $k_m$ không nằm trong phần tử nào. Một dãy con hội tụ tới một $k$ nào đó, điểm này nằm trong một phần tử $f^{-1}(V_g)$ cùng với một quả cầu bán kính $r$, và quả cầu này chứa quả cầu tâm $k_m$ khi $1/m < r/2$ và $|k_m - k| < r/2$. Bây giờ cắt $K$ thành các khoảng nhỏ hoặc các hình vuông nhỏ có đường kính nhỏ hơn $\lambda$, và lấy chúng theo thứ tự, từng hàng một từ đỉnh $k_0$. Mỗi mảnh $Q$ có $f(Q) \subseteq V_g$ với một $g$ nào đó, và giao với hợp của các mảnh trước đó theo một tập liên thông, hoặc chỉ tại $k_0$ với mảnh đầu tiên. Trên $Q$ đặt $\tilde{f} = \pm q_g \, s(g^{-1} f)$, với dấu sao cho nó khớp với phép nâng trước đó tại một điểm của tập giao. Theo tính duy nhất trên tập liên thông đó, nó khớp trên toàn bộ tập này, và các mảnh ghép lại thành một phép nâng liên tục.
:::

::: proposition prop:lgp-loop (Vòng lặp các phép quay đến $2\pi$) {lean="none: chứng minh cần bổ đề nâng qua phủ kép, mà thư viện này chưa phát biểu"}
1. Vòng lặp $\gamma$ không đồng luân với vòng lặp hằng tại $I$ tương đối với các đầu mút của nó.
2. Vòng lặp $\gamma^2$ đồng luân với vòng lặp hằng tại $I$ tương đối với các đầu mút của nó.
:::

::: proof
1. Theo @thm:lgp-su2-so3, phép nâng của $\gamma$ với $\tilde{\gamma}(0) = 1$ là $\tilde{\gamma}(t) = \cos\frac{t}{2} + \sin\frac{t}{2} k$, và $\tilde{\gamma}(2\pi) = -1$. Giả sử $H \colon [0, 2\pi] \times [0, 1] \to SO(3)$ là một đồng luân (@def:fsp-homotopy) từ $\gamma$ đến vòng lặp hằng tương đối với $\{0, 2\pi\}$, nghĩa là $H(0, u) = H(2\pi, u) = I$ với mọi $u$. Nâng nó theo @lem:lgp-lifting với $\tilde{H}(0, 0) = 1$. Trên cạnh $t = 0$, $H = I$, nên $\tilde{H}(0, u) \in \{\pm 1\}$, và nó là hằng số $1$, vì cạnh này liên thông. Trên cạnh $u = 0$, $\tilde{H}$ nâng $\gamma$ từ $1$, nên nó là $\tilde{\gamma}$, và $\tilde{H}(2\pi, 0) = -1$. Tương tự, $\tilde{H}(2\pi, u) = -1$ với mọi $u$. Trên cạnh $u = 1$, $\tilde{H}$ nâng vòng lặp hằng từ $1$, nên nó là hằng số $1$ theo tính duy nhất, và $\tilde{H}(2\pi, 1) = 1$. Điều này mâu thuẫn với $\tilde{H}(2\pi, 1) = -1$.
2. Phép nâng của $\gamma^2$ từ $1$ là $\tilde{\delta}(t) = \cos\frac{t}{2} + \sin\frac{t}{2} k$ với $t \in [0, 4\pi]$, một đường tròn lớn khép kín không đi qua điểm $i$. Một bản đồ chiếu nổi $\sigma$ của @sec:smf-examples, hợp với một phép quay của $\mathbb{R}^4$ đưa $i$ tới cực bắc, biến $S^3 \setminus \{i\}$ đồng phôi lên $\mathbb{R}^3$. Đồng luân đường thẳng $G(t, u) = (1 - u)\,\sigma(\tilde{\delta}(t)) + u\,\sigma(1)$ trong $\mathbb{R}^3$ nối $\sigma \circ \tilde{\delta}$ với hằng $\sigma(1)$. Các đầu mút của nó luôn cố định, vì $\tilde{\delta}(0) = \tilde{\delta}(4\pi) = 1$ cho $G(0, u) = G(4\pi, u) = \sigma(1)$. Khi đó $\rho \circ \sigma^{-1} \circ G$ là đồng luân ta cần trong $SO(3)$, với giá trị $I$ tại cả hai đầu.
:::

Theo ngôn ngữ của G5, nhóm cơ bản của $SO(3)$ có hai phần tử, và $\gamma$ là phần tử không tầm thường. Mẹo thắt lưng minh họa phần 2 bằng một chiếc thắt lưng. Giữ cố định một đầu của thắt lưng và xoay đầu kia một góc $2\pi$ quanh đường thẳng dọc theo thắt lưng: chỗ xoắn không thể gỡ ra bằng cách di chuyển đầu tự do xung quanh mà không xoay nó. Xoay một góc $4\pi$ thì chỗ xoắn gỡ ra được. Các mặt cắt ngang của thắt lưng tạo thành một đường đi trong $SO(3)$ xuất phát từ $I$, và các chuyển động của đầu tự do tạo thành một đồng luân. @fig:lgp-belt vẽ đồng luân trong chứng minh dưới dạng một chiếc thắt lưng.

::: figure fig:lgp-belt {fig=g4-lgp-belt width=1.0}
Mẹo thắt lưng. (a) Hai chiếc thắt lưng có một đầu cố định và đầu kia được xoay quanh đường thẳng dọc theo thắt lưng, một góc $2\pi$ và một góc $4\pi$. Mặt cắt ngang ở độ cao $t$ được xoay bởi $R(e_3, 2\pi t)$ hoặc $R(e_3, 4\pi t)$. (b) Ba giai đoạn của đồng luân trong phần 2 của @prop:lgp-loop, áp dụng cho thắt lưng $4\pi$. Ở mỗi giai đoạn, mặt cắt ngang ở độ cao $t$ được xoay bởi phép quay $\rho \circ \sigma^{-1} \circ G$, và ở giai đoạn cuối thắt lưng nằm phẳng.
:::

::: check chk:lgp-su2-so3
1. Tìm phép quay $\rho(q)$ với $q = (1 + j)/\sqrt{2}$, và kiểm tra nó bằng @eq:lgp-rotation-matrix.
2. Những quaternion đơn vị nào cho phép quay một góc $\pi$ quanh $\mathbf{n}$? Những quaternion nào cho ánh xạ đồng nhất?
3. Cho $q = \cos\frac{\theta}{2} + \sin\frac{\theta}{2}\mathbf{n}$. Chứng minh rằng $q = \exp(\frac{\theta}{2}\mathbf{n})$, trong đó $\exp$ là ánh xạ mũ của $S^3 = SU(2)$, và rằng $\rho(\exp(\frac{\theta}{2}\mathbf{n})) = \exp(\theta\hat{\mathbf{n}})$, như phần 1 của @thm:lgp-homomorphism dự đoán.
:::
