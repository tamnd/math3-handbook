---
title: "Tóm tắt"
source: content/N6-measure/11-change-of-variables-rn/summary.md
source_hash: "bd60afbb"
translator: agent
reviewed_by: ""
---

- Một ánh xạ tuyến tính $T$ của $\mathbb{R}^n$ biến tập đo được thành tập đo được, và $m(T(E)) = |\det T| \, m(E)$ (@thm:cvar-linear). Chứng minh tách $T$ thành các ánh xạ sơ cấp. Các phép quay giữ nguyên độ đo Lebesgue (@prop:cvar-rotation).
- Với một ánh xạ lớp $C^1$ $\varphi$, ảnh của một khối lập phương nhỏ $Q(x, s)$ có độ đo không quá $(|\det D\varphi(x)| + \varepsilon) s^n$ (@prop:cvar-cube-image).
- Các ánh xạ Lipschitz biến tập không thành tập không (@thm:cvar-lipschitz-null). Vậy các ánh xạ lớp $C^1$ biến tập không và tập đo được thành các tập cùng loại (@cor:cvar-c1-measurable), và các giá trị tới hạn của một ánh xạ lớp $C^1$ từ $\mathbb{R}^n$ vào $\mathbb{R}^n$ tạo thành một tập không (@thm:cvar-sard).
- Với một vi phôi lớp $C^1$ $\varphi : U \to V$, $m(\varphi(E)) = \int_E |\det D\varphi| \, dm$, và $\int_V f \, dm = \int_U (f \circ \varphi) |\det D\varphi| \, dm$ với mọi $f \ge 0$ và mọi $f$ khả tích (@thm:cvar-change-of-variables). Chứng minh lấy vi phân độ đo $E \mapsto m(\varphi(E))$ dọc theo các khối lập phương nhỏ, và dùng ánh xạ ngược cho bất đẳng thức ngược.
- Độ đo mặt trên mặt cầu là $\sigma(A) = n \, m(C_A)$ (@def:cvar-surface-measure). Mọi hàm Borel $f \ge 0$ thỏa mãn $\int f \, dm = \int_0^\infty \int_{S^{n-1}} f(r\xi) \, d\sigma(\xi) \, r^{n-1} \, dr$, và $\sigma$ bất biến qua các phép quay (@thm:cvar-polar).
- Một hàm xuyên tâm $f(x) = f_0(|x|)$ có $\int f \, dm = n \omega_n \int_0^\infty f_0(r) r^{n-1} \, dr$ (@def:cvar-radial). Vậy $|x|^{-a}$ khả tích gần $0$ khi và chỉ khi $a < n$, và gần vô cùng khi và chỉ khi $a > n$ (@prop:cvar-power-integrable).
- Tích phân Gauss là $\int e^{-|x|^2} \, dm = \pi^{n/2}$ (@prop:cvar-gaussian). Cùng với công thức cho hàm xuyên tâm, nó cho diện tích $\sigma(S^{n-1}) = n \omega_n = 2\pi^{n/2} / \Gamma(\frac n2)$ của mặt cầu và thể tích $\omega_n = \pi^{n/2} / \Gamma(\frac n2 + 1)$ của hình cầu (@prop:cvar-sphere-area, @alg:cvar-ball-volume). Diện tích lớn nhất với $n = 7$. Độ dài của một vectơ Gauss chuẩn tắc trong $\mathbb{R}^n$ gần như luôn cách $\sqrt n$ không quá $2$.
- Nếu $X$ có mật độ $f$, thì $\varphi(X)$ có mật độ $f(\varphi^{-1}(y)) \, |\det D\varphi^{-1}(y)|$ (@prop:cvar-density). Phương pháp Box-Muller biến hai giá trị phân phối đều thành hai giá trị độc lập có phân phối chuẩn tắc (@prop:cvar-box-muller).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\det D\varphi(x)$ | định thức Jacobi của $\varphi$ tại $x$ | @sec:cvar-cubes |
| $Q(x, s)$ | khối lập phương đóng có tâm $x$ và cạnh $s$ | @sec:cvar-cubes |
| $\lVert A \rVert$ | chuẩn toán tử của một ma trận $A$ | @sec:cvar-cubes |
| $S^{n-1}$ | mặt cầu đơn vị của $\mathbb{R}^n$ | @sec:cvar-polar |
| $\omega_n$ | thể tích của hình cầu đơn vị của $\mathbb{R}^n$ | @sec:cvar-polar |
| $C_A$ | nón gồm các điểm $r\xi$ với $0 < r < 1$ và $\xi \in A$ | @sec:cvar-polar |
| $\sigma$ | độ đo mặt trên $S^{n-1}$ | @sec:cvar-polar |
