---
title: "Tóm tắt"
source: content/G16-symplectic-geometry/05-moment-maps/summary.md
source_hash: "5cf03048"
translator: agent
reviewed_by: ""
---

- Một ánh xạ mômen gộp lại các hàm Hamilton $\mu_\xi$ của các trường của một tác động, và ta đòi hỏi $\xi \mapsto \mu_\xi$ là tuyến tính (@def:momt-moment-map). Nó tồn tại nếu $H^1(M; \mathbb{R}) = 0$ hoặc $\mathfrak{g} = [\mathfrak{g}, \mathfrak{g}]$ (@prop:momt-existence). Với một nhóm compact, một trung bình làm cho nó đẳng biến (@thm:momt-equivariant). Nếu $\omega = -d\lambda$, thì một tác động giữ nguyên $\lambda$ có ánh xạ mômen $\lambda(\xi_M)$ (@prop:momt-exact).
- Một tác động tuyến tính có ánh xạ mômen $\frac12\omega_0(\xi z, z)$ (@prop:momt-linear). Với $U(n)$ nó là $zz^*$, và với xuyến nó là $(\pi\lvert z_j\rvert^2)$ (@ex:momt-unitary, @ex:momt-torus). Trên $\mathbb{C}P^n$ nhóm $U(n + 1)$ có ánh xạ mômen $zz^*/\lvert z\rvert^2$ (@prop:momt-projective).
- Mỗi quỹ đạo đối phụ hợp có một dạng symplectic, và phép bao hàm của nó vào $\mathfrak{g}^*$ là một ánh xạ mômen (@thm:momt-kks). Với một nhóm liên thông, các quỹ đạo là các lá symplectic của $\mathfrak{g}^*$ (@thm:momt-leaves). Một ánh xạ mômen đẳng biến là một ánh xạ Poisson (@prop:momt-poisson-map).
- Các quỹ đạo của $U(n)$ là các tập gồm các ma trận Hermite có cùng một phổ (@prop:momt-unitary-orbits). Đường chéo, nhân với $\pi$, là ánh xạ mômen của xuyến (@prop:momt-diagonal).
- Một không gian thuần nhất với một ánh xạ mômen đẳng biến phủ một quỹ đạo đối phụ hợp (@thm:momt-homogeneous).
- Các phép tịnh tiến của một mặt xuyến không có ánh xạ mômen (@ex:momt-torus-translations). Các phép tịnh tiến của $\mathbb{R}^{2n}$ có ánh xạ mômen, nhưng không ánh xạ nào là đẳng biến (@prop:momt-heisenberg). Sai lệch $c$ quyết định điều này (@lem:momt-cocycle).
- Nếu $H$ bất biến, thì $\mu$ không đổi dọc theo dòng của $H$ (@thm:momt-noether). Hạt nhân của $d\mu_x$ là phần bù symplectic của không gian tiếp xúc của quỹ đạo, và ảnh của nó là linh hóa tử của $\mathfrak{g}_x$ (@prop:momt-differential). Một xuyến tác động trung thành với một ánh xạ mômen có số chiều không quá một nửa số chiều của $M$ (@thm:momt-torus-dimension).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $\xi_M$ | trường vectơ trên $M$ của một phần tử $\xi$ của đại số Lie | @sec:momt-definition |
| $\mu$ | ánh xạ mômen, từ $M$ đến $\mathfrak{g}^*$ | @sec:momt-definition |
| $\mu_\xi$ | hàm $\langle\mu, \xi\rangle$, một hàm Hamilton của $\xi_M$ | @sec:momt-definition |
| $g \cdot \eta$ | tác động đối phụ hợp, $\eta \circ \operatorname{Ad}_{g^{-1}}$ | @sec:momt-definition |
| $\mathcal{O}$ | một quỹ đạo đối phụ hợp | @sec:momt-coadjoint |
| $\mathcal{O}_\lambda$ | các ma trận Hermite có các trị riêng $\lambda_1 \ge \dots \ge \lambda_n$ | @sec:momt-unitary-orbits |
| $c(\xi, \zeta)$ | sai lệch $\{\mu_\xi, \mu_\zeta\} - \mu_{[\xi, \zeta]}$ | @sec:momt-obstruction |
| $\mathfrak{g}_x$ | đại số Lie của nhóm con ổn định của $x$ | @sec:momt-image |
