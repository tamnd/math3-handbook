---
title: "Tóm tắt"
source: content/G6-riemann-surfaces/09-uniformization/summary.md
source_hash: "867ea062"
translator: agent
reviewed_by: ""
---

- Các mô hình $\mathbb{P}^1$, $\mathbb{C}$ và $\mathbb{D}$ đơn liên và đôi một không song chỉnh hình với nhau. Mọi tự đẳng cấu của $\mathbb{P}^1$ đều có một điểm bất động, và các tự đẳng cấu của $\mathbb{C}$ không có điểm bất động là các phép tịnh tiến (@prop:unfm-models).
- Một hàm điều hòa dưới nằm dưới hàm điều hòa có cùng giá trị trên biên của một đĩa. Chỉ cần kiểm tra bất đẳng thức giá trị trung bình trên các đường tròn nhỏ. Các hàm điều hòa dưới thỏa mãn một nguyên lý cực đại, và cực đại và các hiệu chỉnh Poisson của chúng đều điều hòa dưới (@def:unfm-subharmonic, @prop:unfm-maximum, @prop:unfm-max-subharmonic, @prop:unfm-poisson-modification).
- Bao trên của một họ Perron hoặc điều hòa, hoặc bằng $\infty$ tại mọi điểm (@def:unfm-perron-family, @thm:unfm-perron). Điều này cho thế vị của một đĩa trong một miền có biên tốt (@lem:unfm-domains, @lem:unfm-potential). Trên một lưới, phương pháp này là một phép lặp hội tụ (@alg:unfm-discrete-perron).
- Mặt $X$ có hàm Green khi và chỉ khi nó không có các hàm cắt nhỏ. Trên một mặt có các hàm cắt nhỏ, các hàm chỉnh hình bị chặn là hằng. Các mặt compact, kể cả khi bỏ đi hữu hạn điểm, có các hàm cắt nhỏ (@def:unfm-green, @prop:unfm-green-disc, @prop:unfm-compact-no-green, @lem:unfm-liouville, @thm:unfm-green).
- Mỗi mặt Riemann đơn liên song chỉnh hình với đúng một trong ba mặt $\mathbb{P}^1$, $\mathbb{C}$ và $\mathbb{D}$. Ánh xạ đến từ các hàm Green nếu chúng tồn tại, và từ các hàm lưỡng cực trong trường hợp ngược lại (@thm:unfm-uniformization, @prop:unfm-dipole).
- Mỗi mặt Riemann là $M/\Gamma$ với một mô hình $M$ và $\Gamma \cong \pi_1(X)$. Mô hình là $\mathbb{D}$, trừ các trường hợp $\mathbb{P}^1$, $\mathbb{C}$, $\mathbb{C} \setminus \{ 0 \}$ và các xuyến (@lem:unfm-cover, @thm:unfm-quotients, @def:unfm-hyperbolic-surface, @prop:unfm-list).
- Độ cong của $\lambda \, |dz|$ là $- \Delta \log \lambda / \lambda^2$. Đĩa và nửa mặt phẳng có một mêtric với $K = -1$ mà mọi tự đẳng cấu đều bảo toàn và không ánh xạ chỉnh hình $\mathbb{D} \to \mathbb{D}$ nào làm tăng (@def:unfm-conformal-metric, @def:unfm-curvature, @prop:unfm-hyperbolic-metric, @prop:unfm-area, @alg:unfm-hyperbolic-distance). Mỗi mặt Riemann có một mêtric bảo giác với độ cong hằng $1$, $0$ hoặc $-1$ (@thm:unfm-curvature-metric).
- Một hàm nguyên bỏ qua hai giá trị thì là hằng (@thm:unfm-picard).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $H$ | nửa mặt phẳng trên | @sec:unfm-models |
| $u_B$ | hiệu chỉnh Poisson của $u$ trong đĩa tọa độ đóng $B$ | @sec:unfm-subharmonic |
| $\omega_\Omega$ | thế vị của một đĩa $D$ trong $\Omega$, với giá trị $1$ trên $\partial D$ và $0$ trên $\partial \Omega$ | @sec:unfm-perron |
| $G_p$ | hàm Green với cực điểm $p$ | @sec:unfm-green |
| $\mathcal{F}_p$ | họ Perron có bao trên là $G_p$ | @sec:unfm-green |
| $f_p$ | ánh xạ của một mặt đơn liên với $f_p(p) = 0$ hoặc với một cực điểm đơn tại $p$ | @sec:unfm-theorem |
| $m_{\mathbb{D}}$ | mêtric hyperbolic của đĩa | @sec:unfm-metrics |
