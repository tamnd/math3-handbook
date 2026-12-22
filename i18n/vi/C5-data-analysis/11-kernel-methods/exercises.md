---
title: "Bài tập"
source: content/C5-data-analysis/11-kernel-methods/exercises.md
source_hash: "f64326c7"
translator: agent
reviewed_by: ""
---

::: exercise exr:krn-gram-three {level=1}
Hãy viết ra ma trận Gram của hạch Gauss có độ rộng 1 tại các điểm 0, 1 và 2 của đường thẳng. Chứng minh rằng nó xác định dương bằng các định thức con chính dẫn đầu của nó.
:::

::: exercise exr:krn-square-features {level=1}
Hãy chứng minh rằng $\langle x, y \rangle^2 = \langle \varphi(x), \varphi(y) \rangle$ trên $\mathbb{R}^2$ với $\varphi(x) = (x_1^2, \sqrt2 \, x_1 x_2, x_2^2)$. Tìm một ánh xạ đặc trưng vào $\mathbb{R}^6$ cho hạch $(\langle x, y \rangle + 1)^2$.
:::

::: exercise exr:krn-hinge-margin {level=1}
Một điểm huấn luyện có nhãn $-1$ có $f(x) + \beta = -0.3$. Nó có được phân loại đúng không? Hãy tìm mất mát bản lề của nó, và giá trị của nhân tử $\lambda^*_i$ của nó theo @prop:krn-support-vectors.
:::

::: exercise exr:krn-not-kernel {level=1}
Hãy chứng minh rằng không hàm nào trong các hàm sau trên $\mathbb{R} \times \mathbb{R}$ là một hạch xác định dương: (a) $-x y$; (b) $\cos(x + y)$; (c) hàm bằng 1 khi $|x - y| \le 1$ và bằng 0 trong các trường hợp còn lại. Với (c), hãy thử các điểm 0, 0.9 và 1.8.
:::

::: exercise exr:krn-closure-tensor {level=2}
Hãy cho một chứng minh thứ hai của phần 3 của @prop:krn-closure. Nếu $k_1(x, y) = \langle u(x), u(y) \rangle$ với $u(x) \in \mathbb{R}^a$ và $k_2(x, y) = \langle v(x), v(y) \rangle$ với $v(x) \in \mathbb{R}^b$, hãy chứng minh rằng $k_1 k_2$ là tích trong của các đặc trưng $(u_r(x) v_s(x))_{r, s}$ trong $\mathbb{R}^{ab}$. Sau đó chứng minh rằng mọi ma trận nửa xác định dương cỡ $n \times n$ là ma trận Gram của $n$ vectơ của $\mathbb{R}^n$, và kết luận cho mọi hạch.
:::

::: exercise exr:krn-gaussian-second {level=2}
Hãy cho một chứng minh thứ hai của @prop:krn-gaussian từ @eq:krn-cos-normal. Chứng minh rằng $c^{\mathsf T} K c = \mathbb{E} \big[ (\sum_i c_i \cos \langle w, x_i \rangle)^2 + (\sum_i c_i \sin \langle w, x_i \rangle)^2 \big]$ với $w$ có phân phối chuẩn với trung bình 0 và hiệp phương sai $\sigma^{-2} I$.
:::

::: exercise exr:krn-ridge-linear {level=2}
Cho $X \in \mathbb{R}^{n \times p}$ và $\lambda > 0$. Hãy chứng minh $X^{\mathsf T} (X X^{\mathsf T} + \lambda I)^{-1} = (X^{\mathsf T} X + \lambda I)^{-1} X^{\mathsf T}$, và kết luận rằng hai dạng của mô hình khớp tuyến tính trong @sec:krn-representer trùng nhau. Dạng nào rẻ hơn khi $n = 10^4$ và $p = 10$?
:::

::: exercise exr:krn-centring {level=2}
Hãy chứng minh rằng $\operatorname{tr} K_c / n$ là trung bình của $\lVert \tilde\varphi_i \rVert^2$, và rằng $\operatorname{tr} K_c = n (1 - r)$ với hạch Gauss, trong đó $r$ là trung bình của mọi phần tử của $K$. Điều gì xảy ra với $\operatorname{tr} K_c$ khi $\sigma \to \infty$?
:::

::: exercise exr:krn-schur-strict {level=3}
Cho $A$ xác định dương và $B$ nửa xác định dương với $B_{ii} > 0$ với mọi $i$. Hãy chứng minh rằng $A \circ B$ xác định dương. Cho một ví dụ trong đó $A \circ B$ suy biến khi có một $B_{ii} = 0$.
:::

::: exercise exr:krn-min-kernel {level=3}
Cho $k(x, y) = \min(x, y)$ trên $[0, 1]$. Hãy chứng minh rằng mỗi $f$ trong bao tuyến tính $\mathcal{H}_0$ của các hàm $k(\cdot, x)$ là liên tục và tuyến tính từng khúc với $f(0) = 0$, và rằng $\langle f, g \rangle_0 = \int_0^1 f'(t) g'(t) \, dt$. Hãy kiểm tra tính chất tái sinh dưới dạng này.
:::

::: exercise exr:krn-representer-offset {level=3}
Hồi quy ridge hạch có hệ số chặn cực tiểu hóa $\sum_i (y_i - f(x_i) - \beta)^2 + \lambda \lVert f \rVert_{\mathcal{H}}^2$ theo $f$ và $\beta$. Cho $A = K + \lambda I$. Hãy chứng minh rằng tại điểm cực tiểu $\beta = \mathbf{1}^{\mathsf T} A^{-1} y / \mathbf{1}^{\mathsf T} A^{-1} \mathbf{1}$ và $\alpha = A^{-1} (y - \beta \mathbf{1})$. Có phải $\beta = \bar y$, như trong @alg:krn-ridge, không?
:::

::: exercise exr:krn-svm-dual-direct {level=3}
Hãy suy ra @eq:krn-svm-dual mà không dùng các điểm $a_i$. Viết hàm Lagrange của @eq:krn-soft-svm với các biến bù $\xi_i$ trong $\mathcal{H} \times \mathbb{R} \times \mathbb{R}^n$, và cực tiểu hóa nó theo $f$ bằng cách đưa về dạng bình phương trong $\mathcal{H}$.
:::

::: exercise exr:krn-aronszajn {level=4 source=aronszajn1950}
Cho $k_1$ và $k_2$ là các hạch với các không gian $\mathcal{H}_1$ và $\mathcal{H}_2$. Hãy chứng minh rằng $\mathcal{H}_{k_1 + k_2}$ là tập các tổng $f_1 + f_2$ với $f_i \in \mathcal{H}_i$, với $\lVert f \rVert^2 = \min \{ \lVert f_1 \rVert^2 + \lVert f_2 \rVert^2 : f_1 + f_2 = f \}$.
:::

::: exercise exr:krn-rahimi {level=4 source=rahimi2007}
Cho $\tilde z(x) = D^{-1/2} (\cos \langle w_j, x \rangle, \sin \langle w_j, x \rangle)_{j = 1, \dots, D} \in \mathbb{R}^{2D}$, với $w_j$ như trong @def:krn-random-features. Hãy chứng minh rằng $\mathbb{E} \langle \tilde z(x), \tilde z(y) \rangle = k(x, y)$ và rằng sai số vượt quá $\varepsilon$ với xác suất không quá $2 \exp(-D \varepsilon^2 / 2)$. Với cùng số tọa độ, trong $z$ và $\tilde z$, ánh xạ nào có cận tốt hơn?
:::

::: exercise exr:krn-tumour-cv {level=2 compute=true}
Trên 400 khối u huấn luyện của @sec:krn-svm, hãy chọn $\sigma$ và $C$ của máy vectơ hỗ trợ Gauss bằng kiểm định chéo 5 phần trên lưới của @fig:krn-tumours, và đếm số lỗi kiểm tra. Làm tương tự cho hồi quy ridge hạch trên các nhãn $\pm 1$, phân loại theo dấu, và cho một máy vectơ hỗ trợ tuyến tính trên $D = 100$ và $D = 1000$ đặc trưng Fourier ngẫu nhiên.
:::

::: exercise exr:krn-cars-width {level=2 compute=true}
Với các xe của @fig:krn-ridge, hãy tính sai số bình phương trung bình trên tập kiểm tra của hồi quy ridge hạch trên cách chia của @sec:krn-representer với các độ rộng từ 1 đến 200 và $\lambda = 0.1$, 1 và 10. So sánh kết quả tốt nhất với spline bậc ba của Chương 2 trên cùng cách chia.
:::

::: exercise exr:krn-smo-steps {level=2 compute=true}
Hãy chạy @alg:krn-svm-smo trên các vành với $\sigma = 1$ và $C = 10$, và ghi lại $\delta$ và giá trị hàm mục tiêu đối ngẫu ở mỗi bước. Cần bao nhiêu bước để đạt $\delta \le 10^{-3}$, $10^{-6}$ và $10^{-9}$? So sánh với @alg:ldual-svm-coordinate, thuật toán lấy các cặp lần lượt theo thứ tự.
:::

::: exercise exr:krn-lean-gram {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh phần 1 của @prop:krn-closure: ma trận Gram của các đặc trưng trong một không gian tích trong thực là nửa xác định dương. Mathlib có kết quả này cho các vectơ dưới tên `Matrix.posSemidef_gram`.

```lean
import Mathlib.Analysis.InnerProductSpace.GramMatrix

open Matrix
open scoped InnerProductSpace

theorem krn_feature_gram {X E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (φ : X → E) {n : ℕ} (x : Fin n → X) :
    (Matrix.of fun i j => ⟪φ (x i), φ (x j)⟫_ℝ).PosSemidef := by
  sorry
```
:::

::: lean exr:krn-lean-gram
:::

## Cùng trao đổi

- Độ rộng và mức phạt quyết định phần lớn kết quả trên dữ liệu khối u. Ai nên chọn chúng, và trên dữ liệu nào?
- Một phương pháp hạch giữ mọi điểm huấn luyện để phân loại một điểm mới. Điều đó có ý nghĩa gì đối với quyền riêng tư của những người có trong dữ liệu?
- Máy vectơ hỗ trợ Gauss vẽ một biên mà không ai viết ra dưới dạng một công thức. Khi nào bạn sẽ thích một quy tắc tuyến tính mà một bác sĩ có thể đọc được?
