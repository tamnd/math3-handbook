---
title: "Bài tập"
source: content/G16-symplectic-geometry/12-generating-functions-arnold/exercises.md
source_hash: "ab69f901"
translator: agent
reviewed_by: ""
---

::: exercise exr:genf-shear {level=1}
Cho $\varphi(x, y) = (x + a\sin 2\pi y, y)$ trên $T^2$ với $a > 0$. Tìm các điểm bất động co rút được và mọi điểm bất động. $\varphi$ có không suy biến không?
:::

::: exercise exr:genf-circle {level=1}
Chứng tỏ rằng mỗi hàm trơn trên $S^1$ có ít nhất hai điểm tới hạn, và nêu một hàm có đúng hai điểm tới hạn.
:::

::: exercise exr:genf-cosines {level=1}
Tìm các điểm tới hạn của $\cos 2\pi x + \cos 2\pi y$ trên $T^2$ cùng với chỉ số và giá trị của chúng. Có bao nhiêu điểm với mỗi chỉ số?
:::

::: exercise exr:genf-translations {level=1}
Những phép tịnh tiến nào của $T^{2n}$ thuộc $\operatorname{Ham}(T^{2n})$? Dùng @thm:genf-arnold-torus.
:::

::: exercise exr:genf-rotation {level=1}
Cho $\varphi$ là phép quay của $S^2$ quanh một trục theo góc $2\pi\alpha$ với $\alpha$ vô tỉ. Chứng tỏ rằng $\varphi \in \operatorname{Ham}(S^2)$ và rằng hai cực là các điểm tuần hoàn duy nhất.
:::

::: exercise exr:genf-linear {level=2}
Cho $\Phi$ là một ma trận symplectic cỡ $2n$ với các khối $x' = Ax + By$, $y' = Cx + Dy$ và $A$ khả nghịch. Tìm một dạng toàn phương $V(x', y)$ với @eq:genf-step. Với $n = 1$, những ma trận symplectic nào có $A = 0$, và vì sao chúng không có $V$ như vậy?
:::

::: exercise exr:genf-short-orbit {level=2}
Cho $H$ là một hàm Hamilton trên $T^2$, và giả sử mọi quỹ đạo của dòng của nó với $0 \le t \le 1$ có độ dài nhỏ hơn $1$. Chứng tỏ rằng mọi điểm bất động của $\varphi_H$ đều co rút được. Nêu một ánh xạ trong $\operatorname{Ham}(T^2)$ có một điểm bất động mà quỹ đạo của nó là một đường cong đóng có độ dài đúng bằng $1$ và không co rút được.
:::

::: exercise exr:genf-one-step {level=2}
Cho $\Phi$ là một ánh xạ nhỏ của $\mathbb{R}^{2n}$ với một hàm $V$ tuần hoàn. Viết tác dụng rời rạc với $N = 1$, và suy ra từ @rem:genf-compact rằng $\Phi$ có ít nhất $2n + 1$ điểm bất động trên $T^{2n}$.
:::

::: exercise exr:genf-spheres {level=2}
Tìm độ dài cup trên $\mathbb{F}_2$ và tổng các số chiều của đối đồng điều với $S^{d_1} \times \dots \times S^{d_l}$, trong đó mọi $d_i \ge 1$.
:::

::: exercise exr:genf-least {level=2}
Chứng tỏ rằng số điểm tới hạn ít nhất của một hàm trơn trên $T^2$ là $3$ và rằng số ít nhất với một hàm Morse là $4$.
:::

::: exercise exr:genf-inverse {level=2}
Cho $\varphi \in \operatorname{Ham}(T^{2n})$. So sánh các điểm bất động co rút được của $\varphi$ và của $\varphi^{-1}$. So sánh tác dụng ứng với một hàm Hamilton $H_t$ của $\varphi$ và tác dụng ứng với $-H_{1 - t}$.
:::

::: exercise exr:genf-no-fixed-point {level=2}
Nêu một vi phôi symplectic của $T^2$ đẳng luân với ánh xạ đồng nhất, không phải là một phép tịnh tiến và không có điểm bất động. Tính trung bình của độ dịch chuyển của nó.
:::

::: exercise exr:genf-arctan {level=3}
Tìm một hàm trơn trên $S^1 \times \mathbb{R}$ có các đạo hàm mọi cấp bị chặn, không có điểm tới hạn, và chính nó cũng bị chặn. Bước nào của chứng minh của @thm:genf-cuplength hỏng?
:::

::: exercise exr:genf-periodic {level=3}
Cho $\varphi \in \operatorname{Ham}(T^{2n})$ và $k \ge 1$. Chứng tỏ rằng $\varphi^k$ có ít nhất $2n + 1$ điểm bất động, và ít nhất $4^n$ nếu mọi điểm bất động co rút được của $\varphi^k$ đều không suy biến. Vì sao điều này không cho các điểm có chu kỳ nhỏ nhất $k$? Nêu một ví dụ.
:::

::: exercise exr:genf-closed-form {level=3}
Cho $\alpha$ là một $1$-dạng đóng trên $T^n$ và $\Gamma_\alpha \subset T^*T^n$ là đồ thị của nó. Chứng tỏ rằng $\Gamma_\alpha = \varphi(O)$ với một $\varphi \in \operatorname{Ham}(T^*T^n)$ nào đó khi và chỉ khi $\alpha$ là khớp.
:::

::: exercise exr:genf-ergodic {level=4 source=fayadkatok2004}
Fayad và Katok xây dựng một vi phôi $f$ của $S^2$ có đúng ba độ đo xác suất bất biến ergodic: diện tích đã chuẩn hóa và các khối lượng điểm tại hai cực. Nó là một giới hạn theo tôpô $C^\infty$ của các ánh xạ $h_k \circ R_k \circ h_k^{-1}$ với các phép quay $R_k$ quanh trục và các vi phôi giữ nguyên diện tích $h_k$. Dùng điều này để chứng tỏ rằng $f$ có đúng hai điểm bất động và không có điểm tuần hoàn nào khác. Chứng tỏ rằng $f \in \operatorname{Ham}(S^2)$.
:::

::: exercise exr:genf-compute {level=3 compute=true}
Cho $n = 1$, $N = 4$ và $V_j(x', y) = -\frac1{10\pi}\bigl( \cos 2\pi(y + \frac j4) + \cos 2\pi(x' + \frac j8) \bigr)$ với $j = 0, \dots, 3$. Bắt đầu phương pháp Newton cho tác dụng rời rạc tại các đường ứng với các điểm của một lưới gồm $24^2$ điểm, và chấp nhận một gradient có độ lớn nhỏ hơn $10^{-11}$. Tìm các điểm tới hạn trên $X_4$ cùng với giá trị và chỉ số của chúng. So sánh với @prop:genf-morse-inequality.
:::

::: exercise exr:genf-lean {level=2 lean=true}
Chứng minh trong Lean với $n = 1$ và $N = 2$ rằng các đạo hàm của tác dụng rời rạc bằng không khi và chỉ khi đường là một đường Hamilton rời rạc. Ở đây `a j` và `b j` thay cho $\partial_xV_j$ và $\partial_yV_j$ tại $(x_{j + 1}, y_j)$.

```lean
example (V₀ V₁ : ℝ → ℝ → ℝ) (x₀ y₀ x₁ y₁ a₀ b₀ a₁ b₁ : ℝ)
    (ha₀ : HasDerivAt (fun x => V₀ x y₀) a₀ x₁) (hb₀ : HasDerivAt (fun y => V₀ x₁ y) b₀ y₀)
    (ha₁ : HasDerivAt (fun x => V₁ x y₁) a₁ x₀) (hb₁ : HasDerivAt (fun y => V₁ x₀ y) b₁ y₁)
    (A : ℝ → ℝ → ℝ → ℝ → ℝ)
    (hA : A = fun x y x' y' => y * (x' - x) - V₀ x' y + (y' * (x - x') - V₁ x y')) :
    (HasDerivAt (fun x => A x y₀ x₁ y₁) 0 x₀ ∧ HasDerivAt (fun y => A x₀ y x₁ y₁) 0 y₀ ∧
      HasDerivAt (fun x => A x₀ y₀ x y₁) 0 x₁ ∧ HasDerivAt (fun y => A x₀ y₀ x₁ y) 0 y₁) ↔
    (x₁ = x₀ + b₀ ∧ y₁ = y₀ - a₀) ∧ (x₀ = x₁ + b₁ ∧ y₀ = y₁ - a₁) := by
  sorry
```
:::
