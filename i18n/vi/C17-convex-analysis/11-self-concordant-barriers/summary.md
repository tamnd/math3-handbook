---
title: "Tóm tắt"
source: content/C17-convex-analysis/11-self-concordant-barriers/summary.md
source_hash: "603e4585"
translator: agent
reviewed_by: ""
---

- Với $-\log x$, khoảng $\{ y : \lvert y - x \rvert < x \}$ nằm gọn trong $(0, \infty)$, ma trận Hesse chỉ thay đổi trong phạm vi một thừa số bị chặn trên khoảng đó, và $\phi'^2 = \phi''$ (@sec:scbr-opening).
- Đạo hàm cấp ba của một hàm tự tương hợp thỏa mãn $\lvert D^3 \phi(x)[h_1, h_2, h_3] \rvert \le 2 \prod_i \lVert h_i \rVert_x$ (@lem:scbr-banach). Nếu $\phi$ đóng thì ellipsoid Dikin $W(x)$ nằm trong $Q$, và các ma trận Hesse trên đó sai khác nhau trong phạm vi các thừa số $(1 - r)^{\pm 2}$. Ở đó $\phi$ nằm giữa tiếp tuyến của nó cộng $\omega(r)$ và tiếp tuyến của nó cộng $\omega_*(r)$ (@thm:scbr-dikin).
- Bước tắt dần $x + n(x)/(1 + \lambda)$ làm giảm $\phi$ ít nhất $\omega(\lambda)$, và với $\lambda < 1$ bước đầy đủ cho $\lambda^+ \le (\lambda/(1 - \lambda))^2$ (@thm:scbr-newton). Điểm cực tiểu tồn tại khi và chỉ khi $\lambda(x) < 1$ tại một điểm nào đó (@prop:scbr-minimum).
- Một $\nu$-hàm chắn thỏa mãn $\langle \phi'(x), h \rangle^2 \le \nu \lVert h \rVert_x^2$ (@def:scbr-barrier). Tổng, nghịch ảnh qua ánh xạ afin và tích của các hàm chắn là hàm chắn (@prop:scbr-barrier-rules), và $\langle \phi'(x), y - x \rangle < \nu$ với $y \in Q$ nếu $\nu > 0$ (@prop:scbr-semiboundedness). Trên một tập bị chặn, tâm giải tích thỏa mãn $W(x_\phi) \subseteq Q \subseteq W(x_\phi, \nu + 2\sqrt\nu)$ (@thm:scbr-centre), và $\phi$ tăng không nhanh hơn $\nu \log$ của nghịch đảo khoảng cách tới biên (@prop:scbr-minkowski).
- Một hàm chắn thuần nhất lôgarit có $\langle \phi'(x), x \rangle = -\nu$, $\phi''(x) x = -\phi'(x)$ và $\lambda(x) = \sqrt\nu$ (@prop:scbr-homogeneous). Hàm chắn liên hợp của nó là một hàm chắn với cùng tham số cho $K^*$, và $-\phi'$ biến $\operatorname{int} K$ lên $\operatorname{int} K^*$ (@thm:scbr-conjugate). Nón Lorentz, $\mathbb{S}^n_+$ và nón mũ có các hàm chắn với tham số $2$, $n$ và $3$ (@prop:scbr-standard-cones, @prop:scbr-exponential), và các dưới đồ thị có hàm chắn theo @lem:scbr-hypograph.
- Mỗi hàm chắn trên $Q \ne \mathbb{R}^n$ có $\nu \ge 1$, và một góc cấp $k$ buộc $\nu \ge k$ (@prop:scbr-lower-bound). Vậy các hàm chắn thông thường của góc tọa độ, khối lập phương, $\mathbb{S}^n_+$ và nón Lorentz có tham số nhỏ nhất (@ex:scbr-optimal).
- Các phân phối biên của hàm lõm loga là lõm loga (@lem:scbr-marginal), và một mật độ lõm loga có $\lvert \mathbb{E} X^3 \rvert \le 2 (\mathbb{E} X^2)^{3/2}$ khi $\mathbb{E} X = 0$ (@lem:scbr-third-moment). Do đó $\log \int_{K^*} e^{-\langle x, y \rangle} \, dy$ là một hàm chắn thuần nhất lôgarit với tham số $n$ cho một nón chính thường $K$ (@thm:scbr-entropic). Phần trong của mỗi tập lồi đóng có điểm trong và không chứa đường thẳng có một $(n + 1)$-hàm chắn (@cor:scbr-all-domains).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lVert h \rVert_x$ | chuẩn địa phương $\langle \phi''(x) h, h \rangle^{1/2}$ | @sec:scbr-functions |
| $W(x, r)$, $W(x)$ | ellipsoid Dikin $\{ y : \lVert y - x \rVert_x < r \}$, và $W(x) = W(x, 1)$ | @sec:scbr-functions |
| $\omega(r)$, $\omega_*(r)$ | $r - \log(1 + r)$ và $-r - \log(1 - r)$ | @sec:scbr-functions |
| $n(x)$ | bước Newton $-\phi''(x)^{-1} \phi'(x)$ | @sec:scbr-newton |
| $\lambda(x)$ | độ giảm Newton $\lVert n(x) \rVert_x$ | @sec:scbr-newton |
| $\nu$ | tham số của một hàm chắn | @sec:scbr-parameter |
| $x_\phi$ | tâm giải tích của một tập bị chặn $Q$, điểm cực tiểu của $\phi$ | @sec:scbr-parameter |
| $\pi_x(y)$ | hàm Minkowski của $Q$ tại $x$ | @sec:scbr-parameter |
| $K^*$ | nón đối ngẫu của $K$ | @sec:scbr-cones |
| $\phi_*$ | hàm chắn liên hợp, $\sup_x (-\langle s, x \rangle - \phi(x))$ | @sec:scbr-cones |
| $F_K$, $\phi_K$ | $\int_{K^*} e^{-\langle x, y \rangle} \, dy$ và $\log F_K$ | @sec:scbr-entropic |
