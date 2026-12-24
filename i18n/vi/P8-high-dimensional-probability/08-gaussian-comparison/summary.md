---
title: "Tóm tắt"
source: content/P8-high-dimensional-probability/08-gaussian-comparison/summary.md
source_hash: "f45f2755"
translator: agent
reviewed_by: ""
---

- Một vectơ Gauss quy tâm là một họ $\langle g, t_i \rangle$, và kỳ vọng của giá trị lớn nhất chỉ phụ thuộc vào mêtric chính tắc $d(s, t) = \lVert X_s - X_t \rVert_{L^2}$ (@def:gcp-canonical-metric).
- Dọc theo đường $Z_u = \sqrt u \, X + \sqrt{1-u} \; Y$, đạo hàm của $\mathbb{E} f(Z_u)$ là $\frac12 \sum_{i,j} (\Sigma^X_{ij} - \Sigma^Y_{ij}) \, \mathbb{E} \, \partial_i \partial_j f(Z_u)$ (@lem:gcp-interpolation).
- Các khoảng cách nhỏ hơn cho giá trị lớn nhất nhỏ hơn: theo phân phối nếu các phương sai bằng nhau (@thm:gcp-slepian), và luôn đúng với kỳ vọng (@thm:gcp-sudakov-fernique).
- Với giá trị nhỏ nhất của các giá trị lớn nhất, các khoảng cách trong cùng một hàng và các khoảng cách giữa hai hàng có tác dụng ngược chiều nhau (@thm:gcp-gordon).
- Ta có $\sqrt m - \sqrt n \le \mathbb{E} s_n(G) \le \mathbb{E} s_1(G) \le \sqrt m + \sqrt n$ với $m \ge n$, với các đuôi $e^{-\tau^2/2}$ (@thm:gcp-gaussian-matrix).
- Ta có $\mathbb{E} \sup_t X_t \ge c \, \varepsilon \sqrt{\log N(T, d, \varepsilon)}$ với mỗi $\varepsilon > 0$ (@thm:gcp-sudakov).
- Một đa diện lồi có $V$ đỉnh và đường kính không vượt quá $1$ có $N(K, \varepsilon) \le V^{\lceil 1/\varepsilon^2 \rceil}$ với mọi số chiều (@lem:gcp-maurey).
- Hạt nhân của một ma trận Gauss $m \times n$ không cắt một tập đóng $T$ trên mặt cầu, ngoại trừ một biến cố có xác suất không vượt quá $e^{-(a_m - w(T))^2/2}$, nếu $w(T) < a_m$ (@thm:gcp-escape).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $d(s, t)$ | mêtric chính tắc của một quá trình, viết là $d_X$ với quá trình $X$ | @sec:gcp-opening |
| $Z_u$ | đường từ $Y$ đến $X$, $0 \le u \le 1$ | @sec:gcp-interpolation |
| $F_\beta$ | hàm trơn thay cho giá trị lớn nhất, $\frac1\beta \log \sum_i e^{\beta x_i}$ | @sec:gcp-sudakov-fernique |
| $a_k$ | kỳ vọng của độ dài của một vectơ Gauss chuẩn tắc trong $\mathbb{R}^k$ | @sec:gcp-matrices |
| $w(T)$ | độ rộng Gauss của $T$ | @sec:gcp-width |
