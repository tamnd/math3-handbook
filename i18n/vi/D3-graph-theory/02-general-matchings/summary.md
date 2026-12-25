---
title: Tóm tắt
source: content/D3-graph-theory/02-general-matchings/summary.md
source_hash: "ea6f4bf0"
translator: agent
reviewed_by: ""
---

- Độ thiếu hụt $\operatorname{def}(G)$ là giá trị lớn nhất của $\operatorname{odd}(G - S) - \lvert S \rvert$. Một cặp ghép cực đại để lại đúng $\operatorname{def}(G)$ đỉnh tự do (công thức Tutte-Berge), và định lý Tutte là trường hợp $\operatorname{def}(G) = 0$.
- Một rào chắn là một tập $S$ đạt được độ thiếu hụt. Nó chứng minh rằng một cặp ghép là cực đại, và mọi cặp ghép cực đại đều phủ nó.
- Một đồ thị là tới hạn nhân tử nếu $G - v$ có cặp ghép hoàn hảo với mọi $v$. Đó là các đồ thị có phân tích tai lẻ.
- Các tập Gallai-Edmonds $D$, $A$ và $C$ mô tả mọi cặp ghép cực đại: các thành phần liên thông của $G[D]$ là tới hạn nhân tử, $G[C]$ có cặp ghép hoàn hảo, và $A$ được ghép vào các thành phần liên thông khác nhau của $G[D]$.
- Thuật toán bông hoa của Edmonds phát triển các cây xen kẽ, co các chu trình lẻ, và tìm một cặp ghép cực đại cùng một rào chắn trong thời gian tỉ lệ với $n^3$.
- Các đẳng thức Gallai: $\alpha + \beta = n$ và $\nu + \beta' = n$. Một cặp ghép cực đại mở rộng được thành một phủ cạnh nhỏ nhất.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{def}(G)$ | độ thiếu hụt của một đồ thị $G$, giá trị lớn nhất của $\operatorname{odd}(G - S) - \lvert S \rvert$ trên mọi tập đỉnh $S$ | @sec:gmat-odd-components |
| $\beta'(G)$ | số phủ cạnh của một đồ thị $G$, cỡ nhỏ nhất của một phủ cạnh | @sec:gmat-gallai-identities |
