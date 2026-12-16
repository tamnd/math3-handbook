---
title: Bài tập
source: content/F4-formal-mathematics/09-formalizing-linear-maps/exercises.md
source_hash: "369f5027"
translator: agent
reviewed_by: ""
---

Mọi bài tập đều dùng Lean với Mathlib, ở phiên bản được ghim của cuốn sách này. Khi một bài tập dùng `LinMap`, hãy chép định nghĩa của nó từ Mục 9.2 vào tệp của bạn.

::: exercise exr:fla-state-five {level=1 lean=true}
Hãy viết năm phát biểu hình thức dưới dạng các định nghĩa có kiểu `Prop`, không kèm chứng minh, và kiểm tra từng phát biểu bằng `#check`. (a) @prop:fibers: nếu $T\mathbf{v}_0 = \mathbf{w}$, thì $T\mathbf{v} = \mathbf{w}$ khi và chỉ khi $\mathbf{v} - \mathbf{v}_0$ nằm trong hạt nhân. (b) Nửa đầu của @cor:dimension-bounds. (c) @prop:map-from-basis, cho một cơ sở được đánh chỉ số bởi `Fin n`. (d) @prop:inverse-linear. (e) @prop:similar-trace, chỉ cho vết. Hãy dùng `def Name : Prop := ...` với các biến `K`, `V` và `W` tường minh.
:::

::: exercise exr:fla-read-statement {level=1 lean=true}
Đoạn văn bản Lean dưới đây cố hình thức hóa phát biểu nào của A1? Nó sai. Giả thiết nào bị thiếu? Hãy đưa ra một ánh xạ cho thấy nó sai khi không có giả thiết đó.

```text
theorem claim (T : V →ₗ[K] V) (h : Function.Injective T) : Function.Surjective T
```
:::

::: exercise exr:fla-eval-matrix {level=1 lean=true}
Hãy đoán mỗi dòng in ra gì. Sau đó chạy nó với `open Matrix` ở phía trên, và so sánh.

```text
#eval !![1, 2; 3, 4] *ᵥ ![2, -1]
#eval (!![1, 2; 3, 4] * !![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℚ)
#eval (Matrix.mulVecLin !![1, 2; 3, 4] : (Fin 2 → ℚ) →ₗ[ℚ] (Fin 2 → ℚ)) ![2, 5]
```
:::

::: exercise exr:fla-ker-member {level=1 lean=true}
Cho `M : (Fin 3 → ℚ) →ₗ[ℚ] (Fin 2 → ℚ)` là `Matrix.mulVecLin !![1, -1, 1; 0, 1, 1]`. Hãy chứng minh `![2, 1, -1] ∈ LinearMap.ker M` và `![1, 0] ∈ LinearMap.range M`, như ở Mục 9.3.
:::

::: exercise exr:fla-linear-map-rules {level=2 lean=true}
Hãy chứng minh quy tắc cho tổ hợp tuyến tính của @prop:linear-map-rules cho `LinMap`. Trước hết chứng minh `T (∑ i ∈ s, f i) = ∑ i ∈ s, T (f i)` cho một tập hữu hạn tường minh `s`, bằng quy nạp trên `s` với `Finset.induction_on`, chỉ dùng `map_add` và `map_zero`. Sau đó chứng minh `T (∑ i, c i • v i) = ∑ i, c i • T (v i)` với `c : Fin n → K` và `v : Fin n → V`.
:::

::: exercise exr:fla-projection-kernel {level=2 lean=true}
Hãy định nghĩa phép chiếu `proj : LinMap K (K × K) (K × K)` với `proj (x, y) = (x, 0)`. Chứng minh rằng hạt nhân của nó, theo nghĩa `{v | proj v = 0}`, là `{p | p.1 = 0}`, và ảnh của nó là `{p | p.2 = 0}`.
:::

::: exercise exr:fla-rotation {level=2 lean=true}
Hãy định nghĩa `ofMatrix A : LinMap K (Fin n → K) (Fin m → K)` cho một ma trận `A`, với các giá trị `A *ᵥ x`. Sau đó định nghĩa phép quay `rot θ` của mặt phẳng bằng ma trận có các hàng $(\cos\theta, -\sin\theta)$ và $(\sin\theta, \cos\theta)$. Chứng minh rằng `rot θ` biến `![1, 0]` thành `![Real.cos θ, Real.sin θ]`, và `rot θ (rot φ x) = rot (θ + φ) x`.
:::

::: exercise exr:fla-zero-map {level=2 lean=true}
Hãy định nghĩa ánh xạ không như một `LinMap K V W`. Chứng minh rằng hạt nhân của nó là `Set.univ` và ảnh của nó là `{0}`. Ví dụ nào của A1 phát biểu hai sự kiện này? Chúng cho gì trong định lý hạng và số khuyết?
:::

::: exercise exr:fla-equiv-id {level=2 lean=true}
Hãy chứng minh rằng `toLinearMap` của Mục 9.2 biến `LinMap.id` thành `LinearMap.id`, và `ofLinearMap` biến `S ∘ₗ T` thành `(ofLinearMap S).comp (ofLinearMap T)`. Giải thích vì sao `rfl` chứng minh được cả hai.
:::

::: exercise exr:fla-dimension-bounds {level=3 lean=true}
Hãy chứng minh cả hai nửa của @cor:dimension-bounds từ định lý hạng và số khuyết của Mục 9.6, không dùng các bổ đề của Mathlib về đơn ánh và toàn ánh: nếu `T` là đơn ánh, thì `finrank K V ≤ finrank K W`; nếu `T` là toàn ánh, thì `finrank K W ≤ finrank K V`.
:::

::: exercise exr:fla-map-from-basis {level=3 lean=true}
Hãy chứng minh @prop:map-from-basis: với một cơ sở `b : Module.Basis (Fin n) K V` và các vectơ `w : Fin n → W`, có đúng một `T : V →ₗ[K] W` với `T (b i) = w i` cho mỗi `i`. Hãy dùng `Module.Basis.constr`, `Module.Basis.constr_basis` và `Module.Basis.ext`.
:::

::: exercise exr:fla-matrix-rank-nullity {level=3 lean=true}
Với một ma trận `A : Matrix (Fin m) (Fin n) K`, hãy chứng minh `A.rank + finrank K (LinearMap.ker A.mulVecLin) = n`. Trước hết hãy tra định nghĩa của `Matrix.rank` bằng `#print`. Đây là định lý nào của A1, Chương 2?
:::

::: exercise exr:fla-nonzero-kernel {level=3 lean=true}
Hãy chứng minh: nếu `finrank K W < finrank K V`, thì mỗi `T : V →ₗ[K] W` biến một vectơ `v ≠ 0` nào đó thành `0`. Hãy dùng định lý hạng và số khuyết và `Submodule.exists_mem_ne_zero_of_ne_bot`. Điều này nói gì về một hệ thuần nhất có nhiều ẩn hơn số phương trình?
:::

::: exercise exr:fla-inverse-linear {level=3 lean=true}
Hãy chứng minh @prop:inverse-linear cho `LinMap`: với `T : LinMap K V W` và `h : Function.Bijective T`, hãy xây dựng `inverse T h : LinMap K W V` với `toFun := Function.surjInv h.2`. Chứng minh cả hai luật bằng cách áp dụng tính đơn ánh `h.1`.
:::

::: exercise exr:fla-change-of-basis {level=4 source=axler2024 lean=true}
Hãy hình thức hóa @thm:change-of-basis. Với hai cơ sở `b` và `b'` của `V`, được đánh chỉ số bởi `Fin n`, và một toán tử `T : V →ₗ[K] V`, gọi `A` là ma trận của `T` trong `b` và đặt `P = b.toMatrix b'`. Chứng minh rằng ma trận của `T` trong `b'` là `P⁻¹ A P`. Hãy dùng `LinearMap.toMatrix` cho các ma trận của `T`. Hãy tìm các bổ đề bạn cần bằng các cách tìm kiếm của Chương 6.
:::

::: exercise exr:fla-section-six {level=4 source=mathlib2020 lean=true}
Hãy hình thức hóa trọn vẹn A1, Mục 6.6: @def:isomorphism, @prop:inverse-linear, @thm:isomorphic-iff-dimension và phần của @thm:invertible-matrix mà A1 chứng minh bằng @cor:injective-iff-surjective. Sau đó hãy tìm dạng của mỗi phát biểu trong Mathlib, và so sánh nó với dạng của bạn: tên của nó, các giả thiết của nó, và mức độ tổng quát của nó.
:::
