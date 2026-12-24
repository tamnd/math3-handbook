---
title: "Tóm tắt"
source: content/N12-spectral-theory/12-scattering/summary.md
source_hash: "8b078720"
translator: agent
reviewed_by: ""
---

- Một bó sóng va vào một giếng thế tách thành một bó truyền qua và một bó phản xạ, và cuối cùng cả hai chuyển động tự do (@sec:scat-opening).
- Các toán tử sóng $\Omega_\pm$ là các giới hạn mạnh của $e^{itH} e^{-itH_0}$ (@def:scat-wave-operator). Chúng là các phép đẳng cự chuyển $H_0$ thành $H$, và với $H_0 = -\Delta$ các ảnh của chúng nằm trong $\mathcal{H}_{ac}(H)$ (@thm:scat-intertwining).
- Phương pháp Cook chứng minh sự tồn tại khi $\lVert V e^{-itH_0} \varphi \rVert$ khả tích (@thm:scat-cook), và ước lượng phân tán cho điều đó với $V \in L^2(\mathbb{R}^3)$ (@thm:scat-short-range). Thế Coulomb cần các toán tử sóng hiệu chỉnh.
- Tính đầy đủ có nghĩa là $\operatorname{ran} \Omega_\pm = \mathcal{H}_{ac}(H)$ (@def:scat-complete). Nó đúng với các nhiễu thuộc lớp vết (@thm:scat-kato-rosenblum) và với các thế tầm ngắn (@thm:scat-agmon-kato-kuroda).
- Toán tử tán xạ $S = \Omega_+^* \Omega_-$ giao hoán với $H_0$ (@prop:scat-commutes).
- Trong một chiều, các nghiệm Jost xác định $t(k)$ và $r(k)$ (@def:scat-coefficients), với $|r|^2 + |t|^2 = 1$ (@prop:scat-unitarity). Tương tác điểm, giếng vuông và giếng không phản xạ $-2 \operatorname{sech}^2 x$ được giải chính xác.
- Các cộng hưởng là các cực điểm của $t$ trong nửa mặt phẳng dưới (@def:scat-resonance). Ở gần trục thực, chúng cho các đỉnh có dạng Breit-Wigner (@eq:scat-breit-wigner).
- Các ma trận truyền cho phép tính $t$ và $r$ (@alg:scat-transfer), và phép khớp $1/|t|^2$ bằng một parabol tìm lại được cực điểm (@alg:scat-breit-wigner).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $H_0$, $H$ | toán tử tự do $-\Delta$ và $H_0 + V$ | @sec:scat-opening |
| $\Omega(t)$ | toán tử $e^{itH} e^{-itH_0}$ | @sec:scat-wave-operators |
| $\Omega_\pm$ | các toán tử sóng của $(H, H_0)$ | @sec:scat-wave-operators |
| $\Omega^D_\pm$ | các toán tử sóng hiệu chỉnh của Dollard | @sec:scat-cook |
| $S$ | toán tử tán xạ $\Omega_+^* \Omega_-$ | @sec:scat-scattering-operator |
| $S(\lambda)$ | ma trận tán xạ ở năng lượng $\lambda$ | @sec:scat-scattering-operator |
| $f_\pm(x, k)$ | các nghiệm Jost | @sec:scat-one-dimension |
| $W(f, g)$ | định thức Wronski $f g' - f' g$ | @sec:scat-one-dimension |
| $t(k)$, $r(k)$ | các hệ số truyền qua và phản xạ | @sec:scat-one-dimension |
| $E_r$, $\Gamma$ | năng lượng và độ rộng của một cộng hưởng | @sec:scat-resonances |
