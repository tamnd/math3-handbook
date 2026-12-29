---
title: "Tóm tắt"
source: content/D9-boolean-functions/10-majority-is-stablest/summary.md
source_hash: "ecee31a4"
translator: agent
reviewed_by: ""
---

- Một nửa không gian có độ đo Gauss $a$ có độ ổn định $\Lambda_\rho(a, a)$, và $\Lambda_\rho(\frac{1}{2}, \frac{1}{2}) = \frac{1}{4} + \frac{\arcsin \rho}{2\pi}$ (@prop:mjst-lambda).
- Định lý Borell: $\mathbb{E}[\Lambda_\rho(f(G), g(G'))] \le \Lambda_\rho(\mathbb{E} f, \mathbb{E} g)$ với $0 \le \rho < 1$, nên các nửa không gian là những tập ổn định nhất (@thm:mjst-borell, @cor:mjst-borell-stability).
- Hàm đa số là ổn định nhất: $\operatorname{Stab}_\rho[f] \le \Lambda_\rho(\mu, \mu) + C_\rho \psi(\varepsilon)$ với $C_\rho = 9 + 3/(1 - \rho)$ (@thm:mjst-majority-stablest). Các độ ảnh hưởng bậc thấp là đủ, và với $\rho < 0$, bất đẳng thức đổi chiều (@cor:mjst-low-degree, @cor:mjst-negative).
- Với ba ứng viên, một quy tắc có các độ ảnh hưởng nhỏ cho kết quả hợp lý với xác suất không quá $0.91226 + \eta$ (@cor:mjst-condorcet).
- Phép thử lát cắt chấp nhận các hàm không có tọa độ nào có độ ảnh hưởng lớn với xác suất không quá $\arccos(\rho)/\pi + \eta$; cùng với giả thuyết trò chơi duy nhất, điều này chỉ ra rằng $q^* = 0.87857$ là giới hạn cho bài toán lát cắt cực đại (@thm:mjst-cut-test, @thm:mjst-kkmo).
- Trong các tập có cùng độ đo, một nửa không gian có độ đo biên Gauss nhỏ nhất (@cor:mjst-isoperimetry).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\varphi$ | mật độ của $N(0, 1)$ | @sec:mjst-halfspaces |
| $\Lambda_\rho$, $\varphi_\rho$ | hàm góc phần tư và mật độ chuẩn hai chiều | @sec:mjst-halfspaces |
| $\operatorname{Inf}_i^{\le k}$, $k(\varepsilon)$ | độ ảnh hưởng bậc thấp và bậc của nó | @sec:mjst-theorem |
| $\psi(\varepsilon)$, $C_\rho$ | tốc độ và hằng số của @eq:mjst-rate | @sec:mjst-theorem |
| $q$, $q^*$ | thương của Goemans và Williamson và giá trị nhỏ nhất của nó | @sec:mjst-max-cut |
| $\gamma_n^+$, $I$ | độ đo biên Gauss và $\varphi \circ \Phi^{-1}$ | @sec:mjst-isoperimetry |
