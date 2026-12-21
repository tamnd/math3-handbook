---
title: "Chỉ số của một điểm cân bằng"
source: content/N4-ordinary-differential-equations/11-phase-plane/06-phpl-equilibrium-index.md
source_hash: "a99f58b7"
translator: agent
reviewed_by: ""
---

Một đường tròn nhỏ quanh một điểm cân bằng cô lập có một chỉ số không phụ thuộc vào bán kính. Số này thuộc về điểm cân bằng. Với các điểm cân bằng thuộc các loại tuyến tính, nó bằng $+1$ hoặc $-1$, và chỉ số của một đường cong lớn là tổng các chỉ số của các điểm cân bằng bên trong. Cùng với sự kiện một quỹ đạo đóng có chỉ số $1$, điều này cho một phép thử loại trừ các quỹ đạo đóng.

::: definition def:phpl-index-equilibrium (Chỉ số của một điểm cân bằng)
Cho $\mathbf{p}$ là một điểm cân bằng của $\mathbf{f}$, và cho $r_0 > 0$ sao cho hình tròn đóng bán kính $r_0$ tâm $\mathbf{p}$ nằm trong $W$ và không chứa điểm cân bằng nào khác. **Chỉ số của điểm cân bằng** $\mathbf{p}$ là $I_{\mathbf{f}}(\mathbf{p}) = I_{\mathbf{f}}(\gamma_r)$, trong đó $\gamma_r(s) = \mathbf{p} + r(\cos 2\pi s, \sin 2\pi s)$ và $0 < r \le r_0$.
:::

::: lean def:phpl-index-equilibrium
:::

Theo phần 1 của @thm:phpl-index-homotopy, với $H(s, \lambda) = \gamma_{r + \lambda(r' - r)}(s)$, chỉ số không phụ thuộc vào $r$. Cùng định nghĩa đó tại một điểm $\mathbf{p}$ có $\mathbf{f}(\mathbf{p}) \ne \mathbf{0}$ cho $0$, theo @cor:phpl-index-disc.

::: proposition prop:phpl-index-types (Chỉ số của một điểm cân bằng đơn)
Cho $\mathbf{p}$ là một điểm cân bằng sao cho $A = D\mathbf{f}(\mathbf{p})$ có $\det A \ne 0$. Khi đó $\mathbf{p}$ cô lập và $I_{\mathbf{f}}(\mathbf{p}) = \operatorname{sign} \det A$. Vậy một điểm yên ngựa có chỉ số $-1$, và một điểm nút, một điểm tiêu hay một tâm của hệ tuyến tính có chỉ số $+1$.
:::

::: proof
Đặt $m = \min \{ \lVert A\mathbf{u} \rVert : \lVert \mathbf{u} \rVert = 1 \}$, số này dương. Vì $\mathbf{f}(\mathbf{p} + \mathbf{u}) = A\mathbf{u} + o(\lVert \mathbf{u} \rVert)$, có một $r > 0$ với $\lVert \mathbf{f}(\mathbf{p} + \mathbf{u}) - A\mathbf{u} \rVert < m \lVert \mathbf{u} \rVert \le \lVert A\mathbf{u} \rVert$ khi $0 < \lVert \mathbf{u} \rVert \le r$. Khi đó $\mathbf{f}(\mathbf{p} + \mathbf{u}) \ne \mathbf{0}$ ở đó, nên $\mathbf{p}$ cô lập. Theo @lem:phpl-dog, áp dụng cho các đường cong $\mathbf{f}(\gamma_r(s))$ và $A(\gamma_r(s) - \mathbf{p})$, chỉ số của $\mathbf{p}$ là chỉ số của đường tròn đơn vị $\mathbf{u}(\varphi) = (\cos\varphi, \sin\varphi)$ đối với trường tuyến tính $A\mathbf{u}$.

Với trường này, @eq:phpl-index-integral áp dụng được. Với $F + iG = A\mathbf{u}$ ta có $F G' - G F' = \det(A\mathbf{u}, A\mathbf{u}') = \det A \cdot \det(\mathbf{u}, \mathbf{u}') = \det A$, vì $\mathbf{u}' = (-\sin\varphi, \cos\varphi)$. Vậy
$$ I = \frac{\det A}{2\pi} \int_0^{2\pi} \frac{d\varphi}{\lVert A\mathbf{u}(\varphi) \rVert^2} . $$
Ở đây $\lVert A\mathbf{u} \rVert^2 = \mathbf{u}^T M \mathbf{u}$ với $M = A^T A$, một ma trận xác định dương có $\det M = (\det A)^2$. Theo định lý phổ, $M = R \operatorname{diag}(\mu_1, \mu_2) R^T$ với một phép quay $R$, và một phép quay dịch $\varphi$ đi một hằng số, điều này không làm thay đổi tích phân trên một chu kỳ. Vậy tích phân bằng
$$ \int_0^{2\pi} \frac{d\varphi}{\mu_1 \cos^2\varphi + \mu_2 \sin^2\varphi} = 4 \int_0^{\infty} \frac{dt}{\mu_1 + \mu_2 t^2} = \frac{2\pi}{\sqrt{\mu_1 \mu_2}} = \frac{2\pi}{|\det A|} , $$
với $t = \tan\varphi$ trên mỗi phần tư của chu kỳ. Do đó $I = \det A / |\det A|$. Định thức âm với một điểm yên ngựa và dương với các loại khác của @thm:lsys-classification.
:::

@fig:phpl-index-types cho thấy bốn trường hợp. Với một điểm yên ngựa, trường quay một vòng theo chiều kim đồng hồ trong khi điểm đi một vòng ngược chiều kim đồng hồ quanh đường tròn. Một điểm cân bằng có $\det A = 0$ có thể có chỉ số bất kỳ: trường $z^n$ có chỉ số $n$ tại $0$ và $\bar z^n$ có chỉ số $-n$, theo phép tính của @fig:phpl-index-curve.

::: figure fig:phpl-index-types {fig=n4-phpl-index-types panels=4 cols=4 width=1.0}
Trường trên một đường tròn quanh bốn điểm cân bằng tuyến tính, với một vài quỹ đạo màu xám. (a) Điểm yên ngựa $(x, -y)$ có chỉ số $-1$. (b) Điểm nút $(-x, -2y)$, (c) điểm tiêu $(-x/4 - y, \, x - y/4)$ và (d) tâm $(-y, x)$ có chỉ số $+1$.
:::

## Tổng các chỉ số

::: theorem thm:phpl-index-sum (Chỉ số của một đường cong là tổng các chỉ số bên trong)
Cho $\mathbf{f}$ thuộc lớp $C^2$, và cho $\gamma$ là một đường cong đóng đơn thuộc lớp $C^1$ từng khúc, chạy ngược chiều kim đồng hồ, sao cho $\gamma$ và phần trong của nó nằm trong $W$. Cho $\mathbf{f}$ không có không điểm trên $\gamma$ và có các không điểm $\mathbf{p}_1, \dots, \mathbf{p}_k$ bên trong $\gamma$. Khi đó
$$ I_{\mathbf{f}}(\gamma) = \sum_{j=1}^k I_{\mathbf{f}}(\mathbf{p}_j) . $$
:::

::: proof
Trên tập $W_0$ nơi $\mathbf{f} \ne \mathbf{0}$, đặt $\omega = (f \, dg - g \, df)/(f^2 + g^2)$, dạng của @eq:phpl-index-integral. Nó là trường $\mathbf{A}(\mathbf{f})$ của @eq:green-angle-field hợp với $\mathbf{f}$ và ghép cặp với $d\mathbf{f}$. Gần mỗi điểm của $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$, trường góc là gradient của một hàm góc $\Theta$ thuộc lớp $C^\infty$. Vậy gần mỗi điểm của $W_0$, dạng $\omega$ là vi phân của $\Theta \circ \mathbf{f}$, một hàm thuộc lớp $C^2$, và theo tính đối xứng của các đạo hàm cấp hai, rot vô hướng của nó bằng $0$.

Chọn các bán kính $r_j$ đủ nhỏ để các hình tròn đóng $D_j$ bán kính $r_j$ tâm $\mathbf{p}_j$ nằm bên trong $\gamma$ và rời nhau. Miền $D$ giữa $\gamma$ và các đường tròn $\partial D_j$ nằm trong $W_0$, và một tập mở chứa nó cũng vậy, vì các không điểm của $\mathbf{f}$ tạo thành một tập đóng. Theo @thm:green-general,
$$ \oint_\gamma \omega - \sum_{j=1}^k \oint_{\partial D_j} \omega = \iint_D 0 \, dA = 0 , $$
với mọi đường cong đều chạy ngược chiều kim đồng hồ. Chia cho $2\pi$ và dùng @eq:phpl-index-integral.
:::

Kết quả cần $\mathbf{f}$ thuộc lớp $C^2$ chỉ vì định lý Green. Nó đúng với các trường liên tục có các không điểm cô lập, với một chứng minh chỉ dùng @thm:phpl-index-homotopy, nhưng chứng minh đó cần nhiều tôpô của mặt phẳng hơn những gì ta có.

::: example ex:phpl-index-sum (Ba điểm cân bằng bên trong một đường tròn)
Hệ Duffing có cản @eq:phpl-duffing có điểm yên ngựa $(0, 0)$ với chỉ số $-1$ và các điểm tiêu $(\pm 1, 0)$ với chỉ số $+1$. Theo @thm:phpl-index-sum, đường tròn bán kính $2$ tâm gốc tọa độ có chỉ số $1 + 1 - 1 = 1$, và hàm `Index` trả về $1$ cho nó với $256$ điểm. Mặt khác, $\mathbf{f}$ có dáng điệu như $(y, -x^3)$ với $(x, y)$ lớn, và trên một đường tròn lớn trường này quay một vòng, khớp với kết quả trên. @fig:phpl-index-sum cho thấy trường trên đường tròn đó và trên ba đường tròn nhỏ.
:::

::: figure fig:phpl-index-sum {fig=n4-phpl-index-sum width=0.9}
Trường của hệ Duffing có cản @eq:phpl-duffing trên đường tròn bán kính $2$ (các mũi tên màu nhấn) và trên các đường tròn bán kính $0.3$ quanh các điểm cân bằng (các mũi tên màu đậm). Các chỉ số là $+1$, $-1$ và $+1$ với các đường tròn nhỏ từ trái sang phải, và tổng $1$ của chúng là chỉ số của đường tròn lớn.
:::

## Các quỹ đạo đóng

Trường dọc theo một quỹ đạo đóng là vận tốc của một nghiệm, nên nó tiếp xúc với quỹ đạo. Chỉ số của nó là số vòng quay của tiếp tuyến của một đường cong đóng đơn. Hopf đã chứng minh năm 1935 rằng số này luôn bằng $\pm 1$.

::: lemma lem:phpl-hopf (Tiếp tuyến quay)
Cho $\gamma \colon [0, 1] \to \mathbb{R}^2$ là một đường cong đóng đơn thuộc lớp $C^1$ với $\gamma'(s) \ne \mathbf{0}$ và $\gamma'(0) = \gamma'(1)$. Khi đó số vòng quấn của $\gamma'$ quanh $\mathbf{0}$ bằng $+1$ nếu $\gamma$ chạy ngược chiều kim đồng hồ và bằng $-1$ nếu nó chạy theo chiều kim đồng hồ.
:::

Ta không chứng minh bổ đề ở đây. Chứng minh của nó, bằng ánh xạ cát tuyến của Hopf, là @exr:phpl-hopf, và tập G3 về đường cong và mặt chứng minh nó trong chương thứ hai dưới tên định lý quay tiếp tuyến.

::: theorem thm:phpl-orbit-encloses (Một quỹ đạo đóng bao quanh các điểm cân bằng)
Cho $\Gamma$ là một quỹ đạo đóng của @eq:phpl-system, chạy ngược chiều kim đồng hồ, có phần trong nằm trong $W$. Khi đó $I_{\mathbf{f}}(\Gamma) = 1$. Nếu $\mathbf{f}$ thuộc lớp $C^2$, thì phần trong của $\Gamma$ chứa một điểm cân bằng, và nếu nó chứa hữu hạn điểm cân bằng, tổng các chỉ số của chúng bằng $1$.
:::

::: proof
Cho $\mathbf{x}$ là một nghiệm trên $\Gamma$ với chu kỳ nhỏ nhất $T$, và đặt $\gamma(s) = \mathbf{x}(Ts)$. Khi đó $\gamma$ là một đường cong đóng đơn thuộc lớp $C^1$, và $\gamma' = T \mathbf{f}(\gamma) \ne \mathbf{0}$, với $\gamma'(0) = \gamma'(1)$. Vậy $\mathbf{f} \circ \gamma$ là một bội dương của $\gamma'$, và theo @lem:phpl-hopf số vòng quấn của nó bằng $\pm 1$, với dấu theo chiều của $\gamma$. Nếu $\mathbf{x}$ chạy ngược chiều kim đồng hồ, đây là $I_{\mathbf{f}}(\Gamma) = 1$. Nếu nó chạy theo chiều kim đồng hồ, số vòng quấn là $-1$, và cho $\Gamma$ chạy ngược chiều kim đồng hồ thì đổi dấu, nên một lần nữa $I_{\mathbf{f}}(\Gamma) = 1$.

Cho $\mathbf{f}$ thuộc lớp $C^2$. Nếu không có điểm cân bằng nào bên trong $\Gamma$, thì @thm:phpl-index-sum với $k = 0$ sẽ cho $I_{\mathbf{f}}(\Gamma) = 0$. Khẳng định cuối là @thm:phpl-index-sum.
:::

Vậy một quỹ đạo đóng không thể nằm, cùng với phần trong của nó, trong một miền không có điểm cân bằng, và nó không thể bao quanh đúng một điểm yên ngựa mà không bao quanh gì khác. Nó vẫn có thể nằm trong một hình vành khăn không có điểm cân bằng, miễn là lỗ của hình vành khăn chứa một điểm cân bằng. Hai ví dụ sau cho thấy cách dùng điều này.

::: example ex:phpl-lv-index (Các chu trình bao quanh điểm cùng tồn tại)
Trong @thm:phpl-lotka-volterra, các chu trình bao quanh $\mathbf{p} = (c/d, a/b)$. Ma trận Jacobi tại $\mathbf{p}$ là $\begin{pmatrix} 0 & -bc/d \\ ad/b & 0 \end{pmatrix}$ với định thức $ac > 0$, nên $I_{\mathbf{f}}(\mathbf{p}) = 1$, khớp với @thm:phpl-orbit-encloses.
:::

::: example ex:phpl-competition-no-cycle (Các loài cạnh tranh không dao động)
Với các loài cạnh tranh @eq:phpl-competition, một quỹ đạo đóng không thể gặp các trục, vì các trục bất biến và gồm các quỹ đạo. Vậy nó nằm trong góc phần tư mở $Q$. Phần bù của $Q$ liên thông, không bị chặn và rời với quỹ đạo, nên nó nằm ở phần ngoài, và phần trong của quỹ đạo nằm trong $Q$. Điểm cân bằng duy nhất trong $Q$ là điểm yên ngựa $(1, 1)$, với chỉ số $-1$. Theo @thm:phpl-orbit-encloses, không có quỹ đạo đóng nào.
:::

::: check chk:phpl-equilibrium-index
1. Chỉ số của điểm cân bằng $(0, 0)$ của $x' = 2x + y$, $y' = x - 3y$ là bao nhiêu?
2. Một trường thuộc lớp $C^2$ có đúng hai điểm cân bằng, cả hai đều là điểm yên ngựa. Nó có thể có một quỹ đạo đóng không?
3. Một quỹ đạo đóng bao quanh ba điểm cân bằng có $\det D\mathbf{f} \ne 0$. Có thể có bao nhiêu điểm trong số chúng là điểm yên ngựa?
:::
