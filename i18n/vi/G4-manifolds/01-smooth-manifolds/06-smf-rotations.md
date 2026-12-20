---
title: Nhóm các phép quay
source: content/G4-manifolds/01-smooth-manifolds/06-smf-rotations.md
source_hash: "0c9d0937"
translator: agent
reviewed_by: ""
---

Các phép quay của không gian tạo thành nhóm $SO(3)$ gồm các ma trận $A$ cỡ $3 \times 3$ với $A^{\mathsf T} A = I$ và $\det A = 1$. Mỗi $A$ như vậy là một [[orthogonal-matrix|ma trận trực giao]], và tích và nghịch đảo của các phép quay là phép quay (@prop:orth-matrix-group). Ta cho $SO(3)$ tôpô con của $\mathbb{R}^9$. Khi đó nó Hausdorff và đếm được thứ hai, và nó compact: nó đóng, vì là tập không điểm của các hàm liên tục, và bị chặn, vì mỗi cột là một vectơ đơn vị. Mục này tìm các bản đồ của nó. Trước hết ta mô tả mỗi phép quay bằng một trục và một góc.

## Trục và góc

Với một vectơ $\mathbf{w} = (w^1, w^2, w^3)$, cho
$$ \hat{\mathbf{w}} = \begin{pmatrix} 0 & -w^3 & w^2 \\ w^3 & 0 & -w^1 \\ -w^2 & w^1 & 0 \end{pmatrix} , \qquad \hat{\mathbf{w}} \mathbf{v} = \mathbf{w} \times \mathbf{v} . $$
Mỗi ma trận phản xứng cỡ $3 \times 3$ là $\hat{\mathbf{w}}$ với đúng một $\mathbf{w}$. Với một vectơ đơn vị $\mathbf{n}$ và một góc $\theta$, cho $K = \hat{\mathbf{n}}$ và
$$ R(\mathbf{n}, \theta) = I + \sin\theta \, K + (1 - \cos\theta) \, K^2 . $$ {#eq:smf-rodrigues}
Đây là công thức Rodrigues. Ta kiểm tra rằng $R(\mathbf{n}, \theta)$ quay không gian một góc $\theta$ quanh $\mathbf{n}$. Vì $K\mathbf{n} = \mathbf{n} \times \mathbf{n} = \mathbf{0}$, nó giữ nguyên $\mathbf{n}$. Với một vectơ đơn vị $\mathbf{a} \perp \mathbf{n}$, cho $\mathbf{b} = \mathbf{n} \times \mathbf{a}$. Khi đó $K\mathbf{a} = \mathbf{b}$ và $K^2\mathbf{a} = \mathbf{n} \times \mathbf{b} = -\mathbf{a}$, nên $R(\mathbf{n}, \theta)\mathbf{a} = \cos\theta \, \mathbf{a} + \sin\theta \, \mathbf{b}$. Tương tự, $R(\mathbf{n}, \theta)\mathbf{b} = -\sin\theta \, \mathbf{a} + \cos\theta \, \mathbf{b}$. Trong cơ sở trực chuẩn $\mathbf{a}, \mathbf{b}, \mathbf{n}$, ma trận là phép quay một góc $\theta$ trong mặt phẳng của $\mathbf{a}$ và $\mathbf{b}$, với trục thứ ba đứng yên. Vậy $R(\mathbf{n}, \theta) \in SO(3)$, và vết của nó là $1 + 2\cos\theta$.

::: lemma lem:smf-axis (Mỗi phép quay có một trục)
Mỗi $A \in SO(3)$ bằng $R(\mathbf{n}, \theta)$ với một vectơ đơn vị $\mathbf{n}$ và một góc $\theta \in [0, \pi]$. Góc được xác định bởi $\operatorname{tr} A = 1 + 2\cos\theta$. Với $0 < \theta < \pi$, trục $\mathbf{n}$ được xác định bởi $A - A^{\mathsf T} = 2\sin\theta \, \hat{\mathbf{n}}$. Với $\theta = \pi$, nó được xác định sai khác dấu bởi $A = 2\mathbf{n}\mathbf{n}^{\mathsf T} - I$, và với $\theta = 0$, $A = I$ với mọi $\mathbf{n}$.
:::

::: proof
Trước hết, $1$ là một trị riêng của $A$. Thật vậy, theo các quy tắc của [[determinant|định thức]],
$$ \det(A - I) = \det(A - A A^{\mathsf T}) = \det A \, \det(I - A^{\mathsf T}) = \det(I - A) = -\det(A - I) , $$
vì $I - A$ có cỡ $3 \times 3$. Vậy $\det(A - I) = 0$. Cho $\mathbf{n}$ là một vectơ đơn vị với $A\mathbf{n} = \mathbf{n}$. Khi đó $A$ đưa mặt phẳng $\mathbf{n}^\perp$ vào chính nó, vì nó giữ nguyên tích trong. Trong một cơ sở trực chuẩn $\mathbf{a}, \mathbf{b} = \mathbf{n} \times \mathbf{a}$ của mặt phẳng, ma trận của nó trực giao với định thức $\det A = 1$. Vậy nó là ma trận của một phép quay mặt phẳng một góc $\theta \in (-\pi, \pi]$ nào đó. Nếu $\theta < 0$, thay $\mathbf{n}$ bởi $-\mathbf{n}$ và $\mathbf{b}$ bởi $-\mathbf{b}$, điều này đổi $\theta$ thành $-\theta$. Bây giờ $A$ và $R(\mathbf{n}, \theta)$ trùng nhau trên cơ sở $\mathbf{a}, \mathbf{b}, \mathbf{n}$, nên chúng bằng nhau.

Vết cho ta $\cos\theta$, và do đó cho $\theta \in [0, \pi]$. Từ @eq:smf-rodrigues, $A - A^{\mathsf T} = 2\sin\theta \, K$, vì $K$ phản xứng và $K^2$ đối xứng. Với $\theta = \pi$, $A = I + 2K^2$, và $K^2 = \mathbf{n}\mathbf{n}^{\mathsf T} - I$ vì $K^2\mathbf{v} = \mathbf{n} \times (\mathbf{n} \times \mathbf{v}) = (\mathbf{n} \cdot \mathbf{v})\mathbf{n} - \mathbf{v}$. Ma trận $\mathbf{n}\mathbf{n}^{\mathsf T}$ xác định $\mathbf{n}$ sai khác dấu.
:::

## Quả cầu bán kính $\pi$

Bổ đề gợi ý một hình ảnh. Đưa phép quay $R(\mathbf{n}, \theta)$ tới vectơ $\theta\mathbf{n}$, có độ dài $\theta \le \pi$. Mỗi phép quay có góc nhỏ hơn $\pi$ nhận được một điểm của quả cầu mở bán kính $\pi$, và mỗi phép quay có góc $\pi$ nhận được hai điểm đối nhau của mặt cầu biên.

::: proposition prop:smf-so3-ball (Nhóm các phép quay như một quả cầu)
Cho $\bar B$ là quả cầu đóng bán kính $\pi$ trong $\mathbb{R}^3$, và định nghĩa $F \colon \bar B \to SO(3)$ bởi $F(\mathbf{v}) = R(\mathbf{v}/\lVert \mathbf{v} \rVert, \lVert \mathbf{v} \rVert)$ và $F(\mathbf{0}) = I$.

1. $F$ liên tục và toàn ánh, và $F(\mathbf{v}) = F(\mathbf{w})$ với $\mathbf{v} \ne \mathbf{w}$ khi và chỉ khi $\lVert \mathbf{v} \rVert = \pi$ và $\mathbf{w} = -\mathbf{v}$.
2. $F$ cho một phép đồng phôi từ thương $\bar B/{\sim}$, thương dán mỗi điểm của mặt cầu biên với điểm đối của nó, lên $SO(3)$.
3. $\bar B/{\sim}$ đồng phôi với $\mathbb{R}P^3$. Vậy $SO(3)$ đồng phôi với $\mathbb{R}P^3$.
:::

::: proof
1. Với $\mathbf{v} = \theta\mathbf{n}$, @eq:smf-rodrigues trở thành
$$ F(\mathbf{v}) = I + \frac{\sin \lVert \mathbf{v} \rVert}{\lVert \mathbf{v} \rVert} \, \hat{\mathbf{v}} + \frac{1 - \cos \lVert \mathbf{v} \rVert}{\lVert \mathbf{v} \rVert^2} \, \hat{\mathbf{v}}^2 . $$
Hai hệ số thác triển thành các hàm liên tục tại $\mathbf{v} = \mathbf{0}$, với các giá trị $1$ và $1/2$. Vậy $F$ liên tục. Nó là toàn ánh theo @lem:smf-axis. Nếu $F(\mathbf{v}) = F(\mathbf{w})$, các vết cho $\lVert \mathbf{v} \rVert = \lVert \mathbf{w} \rVert$. Khi độ dài chung này nằm trong $(0, \pi)$, các phần phản xứng cho $\mathbf{v}/\lVert \mathbf{v} \rVert = \mathbf{w}/\lVert \mathbf{w} \rVert$, nên $\mathbf{v} = \mathbf{w}$. Khi nó bằng $\pi$, các trục trùng nhau sai khác dấu. Và $R(\mathbf{n}, \pi) = 2\mathbf{n}\mathbf{n}^{\mathsf T} - I = R(-\mathbf{n}, \pi)$.

2. Theo phần 1, $F$ hằng trên các lớp của $\sim$, nên nó cho một song ánh liên tục từ $\bar B/{\sim}$ lên $SO(3)$. Thương compact, vì là một ảnh của $\bar B$, và $SO(3)$ Hausdorff. Một song ánh liên tục từ một không gian compact lên một không gian Hausdorff là một phép đồng phôi, theo G1.

3. Cho $G(\mathbf{v}) = \big( \sin(\lVert \mathbf{v} \rVert/2) \, \mathbf{v}/\lVert \mathbf{v} \rVert, \ \cos(\lVert \mathbf{v} \rVert/2) \big)$, với $G(\mathbf{0}) = (0, 0, 0, 1)$. Nó là một phép đồng phôi từ $\bar B$ lên bán cầu trên đóng $\{ \mathbf{x} \in S^3 : x^4 \ge 0 \}$, với nghịch đảo $\mathbf{x} \mapsto 2\arccos(x^4) \, (x^1, x^2, x^3)/\lVert (x^1, x^2, x^3) \rVert$, và $(0, 0, 0, 1) \mapsto \mathbf{0}$. Với $\lVert \mathbf{v} \rVert = \pi$, nó cho $G(-\mathbf{v}) = -G(\mathbf{v})$, một điểm của xích đạo $x^4 = 0$. Mỗi đường thẳng qua $0$ trong $\mathbb{R}^4$ cắt bán cầu trên đóng tại một điểm, hoặc tại hai điểm đối nhau của xích đạo. Vậy $\mathbb{R}P^3$ là bán cầu trên đóng với các điểm đối nhau của xích đạo được dán lại, như với $\mathbb{R}P^2$ trong @sec:smf-four-examples. Qua $G$, đây là $\bar B/{\sim}$.
:::

@fig:smf-so3-ball cho thấy hình ảnh này. Gần một phép quay có góc nhỏ hơn $\pi$, quả cầu mở là một bản đồ tốt. Gần một phép quay có góc $\pi$, một lân cận nhỏ gồm hai nửa quả cầu ở hai đầu đối nhau của một đường kính, được dán dọc theo mặt phẳng của chúng qua tâm quả cầu. Vậy tại đó hình ảnh này không phải là một bản đồ, và ta cần các bản đồ khác.

::: figure fig:smf-so3-ball {fig=g4-smf-so3-ball width=0.55}
Nhóm các phép quay như quả cầu đóng bán kính $\pi$. Tâm là phép đồng nhất $I$. Điểm $R_1$ là phép quay một góc $\pi/2$ quanh trục thẳng đứng, và $R_2$ là phép quay một góc $2\pi/3$ quanh một trục hướng về phía người đọc. Hai đầu của đường kính nét đứt là cùng một phép quay $R_3$, phép quay một góc $\pi$ quanh trục tọa độ thứ nhất.
:::

Quả cầu cho thấy một sự thật khó nhìn ra từ các ma trận. Bắt đầu tại $I$ và đi ra theo một đường kính tới biên. Bạn tới đầu đối diện và đi ngược về $I$. Vòng lặp các phép quay này, gồm các phép quay quanh một trục với góc từ $0$ tới $2\pi$, không thể co về $I$ trong $SO(3)$, trong khi cùng vòng lặp đó chạy hai lần thì co được. Đây là lý do của “mẹo thắt lưng” trong vật lý, và Chương 12 chứng minh điều này bằng cách nâng các vòng lặp qua phủ kép $S^3 \to SO(3)$.

## Các bản đồ Cayley

Một phép quay $A$ có góc $\pi$ khi và chỉ khi $-1$ là một trị riêng, tức là khi $\det(I + A) = 0$. Cho $V = \{ A \in SO(3) : \det(I + A) \ne 0 \}$, tập mở các phép quay có góc nhỏ hơn $\pi$.

::: proposition prop:smf-cayley (Bản đồ Cayley)
Ánh xạ $c(A) = \mathbf{w}$, trong đó $\hat{\mathbf{w}} = (I - A)(I + A)^{-1}$, là một phép đồng phôi từ $V$ lên $\mathbb{R}^3$, với nghịch đảo $\mathbf{w} \mapsto (I - \hat{\mathbf{w}})(I + \hat{\mathbf{w}})^{-1}$. Với phép quay một góc $\theta < \pi$ quanh $\mathbf{n}$,
$$ c\big( R(\mathbf{n}, \theta) \big) = -\tan(\theta/2) \, \mathbf{n} . $$ {#eq:smf-cayley}
:::

::: proof
Cho $A \in V$ và $S = (I - A)(I + A)^{-1}$. Các ma trận $I - A$ và $(I + A)^{-1}$ giao hoán, vì $I \pm A$ giao hoán. Với $A^{\mathsf T} = A^{-1}$,
$$ S^{\mathsf T} = (I + A^{-1})^{-1}(I - A^{-1}) = (I + A)^{-1} A \, A^{-1}(A - I) = -(I + A)^{-1}(I - A) = -S , $$
nên $S$ phản xứng và $c(A)$ xác định. Ngược lại, cho $S$ phản xứng. Nếu $(I + S)\mathbf{x} = \mathbf{0}$, thì $\mathbf{x} \cdot \mathbf{x} = -\mathbf{x} \cdot S\mathbf{x} = 0$, nên $I + S$ khả nghịch. Cho $A = (I - S)(I + S)^{-1}$. Vì các nhân tử giao hoán và $S^{\mathsf T} = -S$,
$$ A^{\mathsf T} A = (I - S)^{-1}(I + S)(I - S)(I + S)^{-1} = I , \qquad \det A = \frac{\det(I - S)}{\det(I + S)} = \frac{\det (I + S)^{\mathsf T}}{\det(I + S)} = 1 . $$
Ngoài ra $I + A = 2(I + S)^{-1}$ khả nghịch, nên $A \in V$. Phương trình $A(I + S) = I - S$ tương đương với $S(I + A) = I - A$. Vậy hai ánh xạ là nghịch đảo của nhau. Cả hai đều liên tục, với các phần tử là thương của các đa thức có mẫu khác $0$.

Với @eq:smf-cayley, dùng cơ sở $\mathbf{a}, \mathbf{b}, \mathbf{n}$ của phép tính sau @eq:smf-rodrigues. $A$ giữ nguyên $\mathbf{n}$, nên $S\mathbf{n} = \mathbf{0}$. Trên mặt phẳng của $\mathbf{a}$ và $\mathbf{b}$, đồng nhất với $\mathbb{C}$ qua $\mathbf{a} \mapsto 1$ và $\mathbf{b} \mapsto i$, $A$ là phép nhân với $e^{i\theta}$, và $K = \hat{\mathbf{n}}$ là phép nhân với $i$. Vậy $S$ là phép nhân với
$$ \frac{1 - e^{i\theta}}{1 + e^{i\theta}} = \frac{e^{-i\theta/2} - e^{i\theta/2}}{e^{-i\theta/2} + e^{i\theta/2}} = -i\tan(\theta/2) , $$
tức là $S = -\tan(\theta/2) \, K$.
:::

Bản đồ kéo giãn quả cầu mở bán kính $\pi$ ra toàn bộ $\mathbb{R}^3$. Dọc theo mỗi tia, nó đưa độ dài $\theta$ tới $\tan(\theta/2)$, sai khác dấu: phép quay $3$ radian đi tới khoảng cách $\tan 1.5 \approx 14.10$, và phép quay $3.14$ radian đi tới khoảng $1256$. Các phép quay có góc $\pi$ đã đi ra vô cùng.

Để phủ toàn bộ $SO(3)$, ta dịch chuyển bản đồ bằng nhóm. Với $B \in SO(3)$, cho $V_B = \{ A : B^{\mathsf T} A \in V \}$ và $c_B(A) = c(B^{\mathsf T} A)$.

::: theorem thm:smf-so3 (Nhóm các phép quay là một đa tạp trơn)
Các bản đồ Cayley $(V_B, c_B)$, với $B \in SO(3)$, tạo thành một tập bản đồ trơn của $SO(3)$. Riêng bốn bản đồ với $B = I$ và $B = R(\mathbf{e}_i, \pi)$, $i = 1, 2, 3$, đã phủ $SO(3)$. Vậy $SO(3)$ là một đa tạp trơn compact có số chiều $3$.
:::

::: proof
Tập $V_B$ mở, vì nó là tập nơi hàm liên tục $\det(I + B^{\mathsf T} A)$ khác $0$. Ánh xạ $A \mapsto B^{\mathsf T} A$ là một phép đồng phôi của $SO(3)$ đưa $V_B$ lên $V$, nên $c_B$ là một phép đồng phôi từ $V_B$ lên $\mathbb{R}^3$. Ánh xạ chuyển
$$ c_{B'} \circ c_B^{-1}(\mathbf{w}) = c\big( B'^{\mathsf T} B \, c^{-1}(\mathbf{w}) \big) $$
được dựng từ tích, tổng và nghịch đảo của các ma trận có phần tử là đa thức theo $\mathbf{w}$, với định thức khác $0$ trên miền của nó. Vậy nó trơn.

Cho $A \in SO(3)$. Nếu góc của nó nhỏ hơn $\pi$, thì $A \in V_I$. Trái lại, $A = 2\mathbf{n}\mathbf{n}^{\mathsf T} - I$ theo @lem:smf-axis. Chọn $i$ với $n^i \ne 0$ và cho $B = R(\mathbf{e}_i, \pi) = 2\mathbf{e}_i\mathbf{e}_i^{\mathsf T} - I$. Khi đó
$$ \operatorname{tr}(B^{\mathsf T} A) = \operatorname{tr}\big( 4 (\mathbf{e}_i \cdot \mathbf{n}) \, \mathbf{e}_i\mathbf{n}^{\mathsf T} - 2\mathbf{e}_i\mathbf{e}_i^{\mathsf T} - 2\mathbf{n}\mathbf{n}^{\mathsf T} + I \big) = 4(n^i)^2 - 1 > -1 , $$
nên $B^{\mathsf T} A$ có góc nhỏ hơn $\pi$, và $A \in V_B$.
:::

Chương 3 chứng minh nhiều hơn: $SO(3)$ là một đa tạp con của $\mathbb{R}^9$, và cấu trúc này chính là cấu trúc của định lý. Chương 12 biến $SO(3)$ thành ví dụ đầu tiên của một nhóm Lie.

## Tính toán với các phép quay

Gói `examples/G4/atlas` biến các công thức này thành mã. Trục và góc được lấy từ vết và phần phản xứng của $A$, trừ khi góc gần $\pi$. Khi đó phần phản xứng gần $0$, và ta lấy trục từ ma trận $A + I = 2\mathbf{n}\mathbf{n}^{\mathsf T}$.

::: algorithm alg:smf-axis-angle (Trục và góc của một phép quay)
Đầu vào: một phép quay $A \in SO(3)$.

1. Đặt $\theta = \arccos\big( (\operatorname{tr} A - 1)/2 \big)$, với đối số được cắt về $[-1, 1]$. Nếu $\theta$ bằng $0$ sai khác sai số làm tròn, trả về $\mathbf{0}$.
2. Nếu $\theta$ không gần $\pi$, cho $\mathbf{w}$ là vectơ của phần phản xứng $(A - A^{\mathsf T})/2$, và đặt $\mathbf{n} = \mathbf{w}/\sin\theta$.
3. Trái lại, cho $\mathbf{n}$ là cột dài nhất của $A + I$, đã chuẩn hóa. Thay $\mathbf{n}$ bởi $-\mathbf{n}$ nếu phần tử khác không đầu tiên của nó âm, để chọn một trong hai điểm được dán.
4. Trả về điểm $\theta\mathbf{n}$ của quả cầu bán kính $\pi$.
:::

```go file=examples/G4/atlas/rotation.go region=axisangle
// Identity returns the 3 by 3 identity matrix.
func Identity() Mat3 { return Mat3{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}} }

// Hat returns the skew-symmetric matrix K of the vector w, with K v = w x v.
func Hat(w Vec3) Mat3 {
    return Mat3{{0, -w[2], w[1]}, {w[2], 0, -w[0]}, {-w[1], w[0], 0}}
}

// Vee returns the vector w of a skew-symmetric matrix K = Hat(w), from the part K - K^T of any matrix K.
func Vee(k Mat3) Vec3 {
    return Vec3{(k[2][1] - k[1][2]) / 2, (k[0][2] - k[2][0]) / 2, (k[1][0] - k[0][1]) / 2}
}

// Mul returns the product a b.
func Mul(a, b Mat3) (c Mat3) {
    for i := 0; i < 3; i++ {
        for j := 0; j < 3; j++ {
            for k := 0; k < 3; k++ {
                c[i][j] += a[i][k] * b[k][j]
            }
        }
    }
    return c
}

// Add returns a + s b.
func Add(a Mat3, s float64, b Mat3) (c Mat3) {
    for i := 0; i < 3; i++ {
        for j := 0; j < 3; j++ {
            c[i][j] = a[i][j] + s*b[i][j]
        }
    }
    return c
}

// Rotation returns the rotation by the angle theta about the unit vector n, by the formula of Rodrigues
// R = I + sin(theta) K + (1 - cos(theta)) K^2 with K = Hat(n).
func Rotation(n Vec3, theta float64) Mat3 {
    k := Hat(n)
    return Add(Add(Identity(), math.Sin(theta), k), 1-math.Cos(theta), Mul(k, k))
}

// Ball returns the point theta n of the closed ball of radius pi for a rotation R of SO(3): the angle theta in
// [0, pi] from the trace, and the axis n from the skew part of R, or from R + I when theta = pi. At theta = pi the two
// points pi n and -pi n give the same rotation; Ball returns the one whose first nonzero entry is positive.
func Ball(r Mat3) Vec3 {
    c := (r[0][0] + r[1][1] + r[2][2] - 1) / 2
    c = math.Max(-1, math.Min(1, c))
    theta := math.Acos(c)
    if theta < 1e-12 {
        return Vec3{}
    }
    var n Vec3
    if math.Pi-theta > 1e-6 {
        w := Vee(r)
        s := math.Sin(theta)
        n = Vec3{w[0] / s, w[1] / s, w[2] / s}
    } else {
        // R + I = 2 n n^T at the angle pi: take the column of largest length.
        best := -1.0
        for j := 0; j < 3; j++ {
            col := Vec3{r[0][j], r[1][j], r[2][j]}
            col[j]++
            if l := math.Sqrt(col[0]*col[0] + col[1]*col[1] + col[2]*col[2]); l > best {
                best = l
                n = Vec3{col[0] / l, col[1] / l, col[2] / l}
            }
        }
        n = canonical(n)
    }
    l := math.Sqrt(n[0]*n[0] + n[1]*n[1] + n[2]*n[2])
    return Vec3{theta * n[0] / l, theta * n[1] / l, theta * n[2] / l}
}

// canonical returns n or -n, whichever has its first entry that is not zero positive.
func canonical(n Vec3) Vec3 {
    for _, x := range n {
        if math.Abs(x) > 1e-12 {
            if x < 0 {
                return Vec3{-n[0], -n[1], -n[2]}
            }
            return n
        }
    }
    return n
}

// FromBall returns the rotation of the point v of the ball of radius pi: the angle |v| about the axis v/|v|.
func FromBall(v Vec3) Mat3 {
    t := math.Sqrt(v[0]*v[0] + v[1]*v[1] + v[2]*v[2])
    if t == 0 {
        return Identity()
    }
    return Rotation(Vec3{v[0] / t, v[1] / t, v[2] / t}, t)
}
```

Các phép thử kiểm tra rằng $F$ đảo ngược thuật toán tại các điểm ngẫu nhiên của quả cầu, và rằng tại góc $\pi$, hai điểm $\pm\pi\mathbf{n}$ cho cùng một ma trận $2\mathbf{n}\mathbf{n}^{\mathsf T} - I$. Bản đồ Cayley và nghịch đảo của nó chỉ cần thêm vài dòng. Các phép thử kiểm tra @eq:smf-cayley tại $1000$ phép quay ngẫu nhiên. Chẳng hạn, phép quay một góc $\pi/2$ quanh trục $z$ có vectơ Cayley $(0, 0, -1)$.

```go file=examples/G4/atlas/rotation.go region=cayley
// Inverse returns the inverse of a, by the adjugate, and its determinant.
func Inverse(a Mat3) (Mat3, float64) {
    var adj Mat3
    for i := 0; i < 3; i++ {
        for j := 0; j < 3; j++ {
            i1, i2 := (j+1)%3, (j+2)%3
            j1, j2 := (i+1)%3, (i+2)%3
            adj[i][j] = a[i1][j1]*a[i2][j2] - a[i1][j2]*a[i2][j1]
        }
    }
    det := a[0][0]*adj[0][0] + a[0][1]*adj[1][0] + a[0][2]*adj[2][0]
    for i := 0; i < 3; i++ {
        for j := 0; j < 3; j++ {
            adj[i][j] /= det
        }
    }
    return adj, det
}

// Cayley returns the Cayley chart of a rotation A of angle less than pi: the vector of the skew-symmetric matrix
// (I - A)(I + A)^{-1}. It equals -tan(theta/2) n for the rotation by theta about n.
func Cayley(a Mat3) Vec3 {
    inv, _ := Inverse(Add(Identity(), 1, a))
    return Vee(Mul(Add(Identity(), -1, a), inv))
}

// CayleyInv returns the rotation (I - S)(I + S)^{-1} of the skew-symmetric matrix S = Hat(w), the inverse of the
// Cayley chart. It is defined for every w in R^3.
func CayleyInv(w Vec3) Mat3 {
    s := Hat(w)
    inv, _ := Inverse(Add(Identity(), 1, s))
    return Mul(Add(Identity(), -1, s), inv)
}

// Dist returns the largest entry of |a - b|.
func Dist(a, b Mat3) float64 {
    d := 0.0
    for i := 0; i < 3; i++ {
        for j := 0; j < 3; j++ {
            d = math.Max(d, math.Abs(a[i][j]-b[i][j]))
        }
    }
    return d
}
```

::: check chk:smf-rotations
1. Tìm góc và trục của phép quay $A = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}$.
2. Phép quay $\mathrm{diag}(-1, -1, 1)$ là điểm nào của quả cầu bán kính $\pi$?
3. Tìm vectơ Cayley của phép quay một góc $\pi/2$ quanh trục $x$.
:::
