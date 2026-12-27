---
title: "Tóm tắt"
source: content/N15-several-complex-variables/12-ohsawa-takegoshi/summary.md
source_hash: "e3254f72"
translator: agent
reviewed_by: ""
---

- Hàm Green $G_D(\cdot, a)$ là hàm điều hòa dưới âm lớn nhất trên $D$ có cực điểm lôgarit tại $a$ (@prop:otex-green). Dáng điệu của hàm này tại $a$ cho ta số $c_D(a)$ (@def:otex-capacity).
- Một hàm chỉnh hình $f$ trên mặt cắt $z_n = 0$ của một tập mở giả lồi $\Omega \subseteq \mathbb{C}^{n-1} \times D$ có một thác triển với hằng số $\pi / c_D(0)^2$, đối với mỗi trọng đa điều hòa dưới (@thm:otex-extension).
- Chứng minh dùng một đánh giá với hai trọng (@thm:otex-two-weight) và hai hàm $h$ và $g$ có một đồng nhất thức loại mọi thừa số (@lem:otex-ode).
- Bắt đầu từ một điểm, $n$ bước cho ta $F(a) = 1$ với $\int \lvert F \rvert^2 e^{-\varphi} \, d\lambda \le (\pi R^2)^n e^{-\varphi(a)}$ (@cor:otex-point).
- Ta có $c_D(a)^2 \le \pi K_D(a, a)$ (@cor:otex-suita). Nếu $\Omega$ là một miền giả lồi bị chặn có biên thuộc lớp $C^1$, ta có $K_\Omega(z, z) \ge c / d(z)^2$ (@cor:otex-blowup).
- Các hàm $\frac1m \log K_{m\varphi}(z, z)$ hội tụ đến $\varphi$ (@thm:otex-demailly). Vậy các tập $\{ \nu(\varphi, x) \ge c \}$ là tập giải tích (@thm:otex-siu).
- Bó iđêan nhân tử là mạch lạc (@thm:otex-nadel). Bó này bằng $\mathcal{O}$ ở gần $x$ nếu $\nu(\varphi, x) < 2$, và không bằng $\mathcal{O}$ ở gần $x$ nếu $\nu(\varphi, x) \ge 2n$ (@prop:otex-skoda).
- Hàm $\log K_t(z, z)$ đa điều hòa dưới theo $(z, t)$ (@thm:otex-berndtsson).
- Các kết quả được phát biểu không kèm chứng minh: trường hợp có đẳng thức trong bất đẳng thức Suita, tính mở mạnh @eq:otex-openness, và độ cong của phân thớ trong Mục 12.9.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G_D(z, a)$ | hàm Green của $D$ với cực điểm $a$, âm trên $D$ | @sec:otex-statement |
| $c_D(a)$ | dung lượng lôgarit của $D$ đối với $a$ | @sec:otex-statement |
| $\Omega'$ | mặt cắt của $\Omega$ tại $z_n = 0$ | @sec:otex-statement |
| $h_T$, $g_T$, $\chi_T$ | các hàm $h$ và $g$ đã thay đổi, và hàm cắt | @sec:otex-functions |
| $\varphi_m$ | xấp xỉ Demailly $\frac1m \log K_{m\varphi}(z, z)$ | @sec:otex-siu |
| $\nu(\varphi, x)$ | số Lelong của $\varphi$ tại $x$ | @sec:otex-siu |
| $E_c(\varphi)$ | tập tất cả các $x$ có $\nu(\varphi, x) \ge c$ | @sec:otex-siu |
| $\mathcal{I}(\varphi)$ | bó iđêan nhân tử của $\varphi$ | @sec:otex-multiplier |
| $\Omega_t$, $K_t$ | mặt cắt của $\Omega$ ứng với $t$, và nhân của mặt cắt đó | @sec:otex-variation |
