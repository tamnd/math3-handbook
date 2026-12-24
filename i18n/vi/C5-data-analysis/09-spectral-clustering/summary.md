---
title: "Tóm tắt"
source: content/C5-data-analysis/09-spectral-clustering/summary.md
source_hash: "e311b687"
translator: agent
reviewed_by: ""
---

- Một đồ thị tương tự là một ma trận đối xứng $W \ge 0$ có đường chéo bằng 0. Các đồ thị $\varepsilon$-lân cận, đồ thị $k$ láng giềng gần nhất và đồ thị Gauss dựng nó từ dữ liệu (@def:spc-similarity-graph, @alg:spc-graph). Đồ thị quyết định những gì các bước sau có thể thấy.
- Ma trận Laplace $L = D - W$, ma trận Laplace chuẩn hóa $L_{\mathrm{sym}}$ và ma trận Laplace bước ngẫu nhiên $L_{\mathrm{rw}}$ có cùng dạng toàn phương, sai khác một phép đổi biến $g = D^{-1/2} f$ (@def:spc-normalized-laplacian, @prop:spc-quadratic-forms). Hai ma trận sau có cùng các trị riêng (@thm:spc-laplacians). Bội của 0 là số thành phần liên thông.
- Các trị riêng của $L_{\mathrm{sym}}$ nằm trong $[0, 2]$, và các trị riêng của $L$ nằm trong $[0, 2 d_{\max}]$ (@prop:spc-spectrum-range).
- Lát cắt tỉ lệ và lát cắt chuẩn hóa phạt các cách chia không cân bằng (@def:spc-ratio-cut, @def:spc-normalized-cut). Các bài toán nới lỏng của chúng được giải bằng vectơ riêng thứ hai của $L$ và của $L_{\mathrm{rw}}$ (@thm:spc-ratio-cut-relaxation, @thm:spc-ncut-relaxation).
- Phân cụm phổ đưa mỗi đỉnh tới một hàng của $k$ vectơ riêng của $L_{\mathrm{sym}}$, chuẩn hóa về độ dài 1, rồi chạy k-means ở đó (@def:spc-embedding, @alg:spc-njw). Nó tìm đúng các thành phần liên thông của một đồ thị (@thm:spc-ideal).
- Gần trường hợp lý tưởng, các vectơ riêng dịch chuyển nhiều nhất $\lVert E \rVert / \delta$ theo sin của các góc chính tắc, theo Davis và Kahan (@thm:spc-perturbation).
- Độ dẫn thỏa mãn $\lambda_2 / 2 \le \varphi(G) \le \sqrt{2 \lambda_2}$, và lát cắt quét của vectơ riêng thứ hai tìm ra một tập có độ dẫn không vượt quá $\sqrt{2 \lambda_2}$ (@def:spc-conductance, @thm:spc-cheeger, @alg:spc-sweep).
- Phương pháp Lanczos cho vài vectơ riêng của một đồ thị thưa lớn với chi phí vài trăm phép nhân với $L_{\mathrm{sym}}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| ------ | ------ | --- |
| $W$ | ma trận các trọng số $w_{ij}$ của một đồ thị tương tự | @sec:spc-graphs |
| $d_i$ | bậc của đỉnh $i$, tổng các trọng số tại $i$ | @sec:spc-graphs |
| $D$ | ma trận đường chéo của các bậc | @sec:spc-graphs |
| $\operatorname{vol} A$ | thể tích của một tập đỉnh $A$, tổng các bậc của các đỉnh của nó | @sec:spc-graphs |
| $w(A, B)$ | tổng các trọng số $w_{ij}$ với $i$ thuộc $A$ và $j$ thuộc $B$ | @sec:spc-graphs |
| $L_{\mathrm{sym}}$ | ma trận Laplace chuẩn hóa $D^{-1/2} L D^{-1/2}$ | @sec:spc-laplacians |
| $L_{\mathrm{rw}}$ | ma trận Laplace bước ngẫu nhiên $D^{-1} L$ | @sec:spc-laplacians |
| $\lambda_j$ | các trị riêng của một ma trận Laplace, đánh số từ nhỏ nhất | @sec:spc-laplacians |
| $R(g)$ | thương Rayleigh $g^{\mathsf T} L g / g^{\mathsf T} D g$ | @sec:spc-laplacians |
| $\operatorname{RatioCut}(A_1, \dots, A_k)$ | lát cắt tỉ lệ, tổng các $w(A_j, \bar A_j) / \lvert A_j \rvert$ | @sec:spc-cuts |
| $\operatorname{Ncut}(A_1, \dots, A_k)$ | lát cắt chuẩn hóa, tổng các $w(A_j, \bar A_j) / \operatorname{vol} A_j$ | @sec:spc-cuts |
| $t_i$ | điểm của đỉnh $i$ trong phép nhúng phổ | @sec:spc-algorithm |
| $E$ | ma trận Laplace của các trọng số giữa các nhóm | @sec:spc-perturbation |
| $\delta$ | khe $\lambda_{k + 1}(L_0) - \lambda_k(L)$ | @sec:spc-perturbation |
| $\varphi(S)$ | độ dẫn của một tập đỉnh $S$ | @sec:spc-cheeger |
| $\varphi(G)$ | độ dẫn của một đồ thị, độ dẫn nhỏ nhất của một tập | @sec:spc-cheeger |
