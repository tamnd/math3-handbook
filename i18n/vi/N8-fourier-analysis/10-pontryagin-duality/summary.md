---
title: "Tóm tắt"
source: content/N8-fourier-analysis/10-pontryagin-duality/summary.md
source_hash: "9e0905d6"
translator: agent
reviewed_by: ""
---

- Một nhóm LCA (@def:pont-lca) có một độ đo Haar, và $L^1(G)$ là một đại số Banach giao hoán, có đơn vị khi và chỉ khi $G$ rời rạc (@prop:pont-l1-algebra).
- Nhóm đối ngẫu $\hat G$ gồm các đặc trưng với tôpô compact-mở (@def:pont-dual). Nó là một nhóm LCA, và nó cũng là không gian các đặc trưng của đại số $L^1(G)$ (@prop:pont-gelfand).
- $\mathbb{R}$ và các nhóm hữu hạn đẳng cấu với đối ngẫu của chúng, còn $\mathbb{T}$ và $\mathbb{Z}$ đổi chỗ cho nhau (@thm:pont-dual-examples). Các nhóm compact có đối ngẫu rời rạc và ngược lại (@thm:pont-compact-discrete), và các tích đi đến các tích (@prop:pont-dual-product).
- Biến đổi $\hat f(\chi) = \int f \overline{\chi}$ (@def:pont-fourier) là biến đổi Gelfand của $L^1(G)$, và nó triệt tiêu tại vô cùng (@prop:pont-riemann-lebesgue).
- Biến đổi của các độ đo dương hữu hạn trên $\hat G$ liên tục và xác định dương (@prop:pont-positive-measure). Chiều ngược lại được chứng minh trên $\mathbb{R}^n$ trong @thm:pont-bochner.
- Với độ đo đối ngẫu, công thức nghịch đảo và định lý Plancherel không có thừa số nào khác (@thm:pont-inversion, @thm:pont-plancherel). Một thừa số $c$ trên $G$ là một thừa số $c^{-1}$ trên $\hat G$.
- $G \cong \hat{\hat G}$ bởi $x \mapsto e_x$ (@thm:pont-duality), được chứng minh ở đây cho các tích của bốn ví dụ. Các nhóm con của $G$ tương ứng với các nhóm thương của $\hat G$ (@prop:pont-subgroups).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{T}$ | nhóm đường tròn, cho bằng các góc hoặc bằng các số có môđun 1 | @sec:pont-lca |
| $f * g$ | tích chập đối với độ đo Haar của $G$ | @sec:pont-lca |
| $\hat G$ | nhóm đối ngẫu của $G$ | @sec:pont-dual |
| $W(K, \varepsilon)$ | các đặc trưng cách 1 ít hơn $\varepsilon$ trên $K$ | @sec:pont-dual |
| $\hat f(\chi)$ | biến đổi Fourier trên $G$ | @sec:pont-fourier |
| $e_x$ | phép lấy giá trị tại $x$, một đặc trưng của nhóm đối ngẫu | @sec:pont-duality |
| $H^\perp$ | linh hóa tử của nhóm con $H$ | @sec:pont-duality |
