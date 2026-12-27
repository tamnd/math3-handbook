---
title: "Tóm tắt"
source: content/G16-symplectic-geometry/03-hamiltonian-flows/summary.md
source_hash: "1a794fa1"
translator: agent
reviewed_by: ""
---

- Một trường $X$ là symplectic nếu $i_X\omega$ đóng và là Hamilton nếu dạng đó khớp (@def:hflw-symplectic-field). Thương của hai không gian này là $H^1(M)$ (@prop:hflw-exact-sequence), và $[X, Y]$ là Hamilton với hàm $\omega(Y, X)$ (@prop:hflw-commutator).
- Tích, nghịch đảo và liên hợp của các dòng Hamilton là các dòng Hamilton, với các hàm trong @prop:hflw-group-rules. Vậy $\operatorname{Ham}(M)$ là một nhóm con chuẩn tắc của $\operatorname{Symp}(M)$ (@thm:hflw-ham-group).
- Thông lượng của một phép đẳng luân là một lớp trong $H^1(M)$. Giá trị của nó trên một vòng là diện tích mà vòng đó quét (@prop:hflw-flux-area). Một phép tịnh tiến của $T^{2n}$ khác ánh xạ đồng nhất thì không là Hamilton (@thm:hflw-torus-translation).
- Móc $\{f, g\} = \omega(X_f, X_g) = X_gf$ thỏa mãn đồng nhất thức Jacobi và $[X_f, X_g] = -X_{\{f, g\}}$ (@prop:hflw-bracket-rules). Nó bằng $0$ khi và chỉ khi $f$ không đổi dọc theo dòng của $g$ (@prop:hflw-commuting). Trên một đa tạp đóng, tích phân của nó là $0$ (@prop:hflw-bracket-integral).
- Các quỹ đạo trên một mức chính quy là các đường đặc trưng của mức đó, và hàm chỉ cho tốc độ (@prop:hflw-characteristics). Một mức compact có một thể tích bất biến (@prop:hflw-level-volume), nhưng nó không nhất thiết có một quỹ đạo đóng (@ex:hflw-linear-flow).
- Một đa tạp Poisson có một móc và không cần dạng nào (@def:hflw-poisson-manifold). Không gian đối ngẫu của một đại số Lie có móc Lie-Poisson (@thm:hflw-lie-poisson), và phương trình Euler là Hamilton đối với móc này (@ex:hflw-rigid-body).
- Một phép đẳng luân symplectic ở gần một tập compact mở rộng được thành một dòng Hamilton có giá compact nếu $i_{X_t}\omega$ khớp (@thm:hflw-extension). Vậy hai phép nhúng symplectic của một hình cầu đóng trong $\mathbb{R}^{2n}$ sai khác một dòng như vậy (@cor:hflw-ball-isotopy).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $\mathfrak{X}(M, \omega)$ | không gian các trường symplectic | @sec:hflw-fields |
| $\varphi_H$ | ánh xạ $\varphi_H^1$ tại thời điểm $1$ của một dòng Hamilton | @sec:hflw-time |
| $\operatorname{Ham}(M)$ | nhóm các vi phôi Hamilton | @sec:hflw-time |
| $\operatorname{Flux}(\varphi_t)$ | thông lượng của một phép đẳng luân qua các vi phôi symplectic, trong $H^1(M)$ | @sec:hflw-flux |
| $\Gamma$ | nhóm các thông lượng của các đường đóng gồm các vi phôi symplectic | @sec:hflw-flux |
| $\operatorname{Symp}_0(M)$ | nhóm các ánh xạ cuối của các phép đẳng luân qua các vi phôi symplectic | @sec:hflw-flux |
| $\{f, g\}$ | móc của hai hàm trên một đa tạp symplectic hoặc trên một đa tạp Poisson | @sec:hflw-bracket |
| $\sigma_S$ | dạng thể tích bất biến của một mức chính quy $S$ của một hàm | @sec:hflw-levels |
