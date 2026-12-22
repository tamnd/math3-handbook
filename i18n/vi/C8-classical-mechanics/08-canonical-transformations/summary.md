---
title: "Tóm tắt"
source: content/C8-classical-mechanics/08-canonical-transformations/summary.md
source_hash: "28f24a94"
translator: agent
reviewed_by: ""
---

- Một ánh xạ chính tắc giữ nguyên dạng symplectic (@def:cano-canonical-transformation). Một cách tương đương, nó mang $X_{H \circ \Phi}$ tới $X_H$ với mọi $H$ (@prop:cano-fields). Một $H$ là chưa đủ.
- Bốn phép thử khớp nhau: $\Phi^*\bar\omega = \omega$, mọi móc được giữ nguyên, $D^{\mathsf T}JD = J$, và $DJD^{\mathsf T} = J$ (@thm:cano-characterization, @prop:cano-linear).
- Móc là $\{f, g\} = \omega(X_f, X_g) = X_gf$ (@def:cano-poisson-bracket). Nó thỏa mãn đồng nhất thức Jacobi (@thm:cano-jacobi-identity), và $[X_f, X_g] = -X_{\{f, g\}}$ (@prop:cano-bracket-fields).
- Dọc theo chuyển động $f' = \partial f/\partial t + \{f, H\}$ (@prop:cano-first-integral). Móc của hai tích phân đầu là một tích phân đầu, nhưng có thể là một tích phân đầu đã biết (@thm:cano-poisson-theorem).
- Các đẳng thức $\{M_1, M_2\} = M_3$ và các dạng hoán vị vòng của nó đúng (@prop:cano-angular-brackets). Với $H < 0$, các tích phân đầu Kepler $\mathbf{M}$ và $\mathbf{D}$ sinh ra một bản sao của $\mathfrak{so}(4)$ (@prop:cano-kepler-algebra).
- Các dòng Hamilton và các nâng đối tiếp xúc là chính tắc (@prop:cano-cotangent-lift). Một đối xứng được nâng có hàm $\langle p, \xi_Q \rangle$ (@prop:cano-momentum-map).
- Gần mỗi điểm, mọi dạng symplectic là $\sum dq^i \wedge dp_i$ trong một bản đồ nào đó (@thm:cano-darboux). Trong mặt phẳng, một tích phân cho bản đồ này (@prop:cano-darboux-planar).
- Euler symplectic và Störmer-Verlet có các bước chính tắc (@prop:cano-euler-canonical, @prop:cano-verlet-canonical). Trong các lần chạy của chúng ta, sai số năng lượng của chúng giữ nguyên mức qua thời gian dài, nhưng sai số của vị trí tăng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Phi$, $\Phi^*\bar\omega$ | một ánh xạ chính tắc, và kéo lùi của một dạng | @sec:cano-opening |
| $J$, $P$ | ma trận của dạng, và một ánh xạ chính tắc tuyến tính | @sec:cano-opening |
| $K_a$, $L_a$ | một cú đẩy và một phép trôi | @sec:cano-opening |
| $\{f, g\}$ | móc Poisson | @sec:cano-poisson |
| $\mathbf{M}$, $\mathbf{A}$, $\mathbf{D}$ | mômen động lượng, vectơ Runge-Lenz và dạng được co giãn của nó | @sec:cano-integrals |
| $D$ | ma trận các đạo hàm riêng của một ánh xạ | @sec:cano-tests |
| $\hat{h}$, $M_\xi$ | nâng đối tiếp xúc, và một thành phần của ánh xạ động lượng | @sec:cano-tests |
| $S_h$ | một bước của Störmer-Verlet | @sec:cano-integrators |
| $\tilde{H}$, $\tilde{H}_h$ | hàm Hamilton cải biên, và phần đầu của nó | @sec:cano-link-c1 |
