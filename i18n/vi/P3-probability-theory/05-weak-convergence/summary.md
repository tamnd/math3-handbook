---
title: Tóm tắt
source: content/P3-probability-theory/05-weak-convergence/summary.md
source_hash: "ff5e5587"
translator: agent
reviewed_by: ""
---

- Các phân phối $\mu_n$ trên một không gian mêtric hội tụ yếu tới $\mu$, viết là $\mu_n \Rightarrow \mu$, nếu $\int f \, d\mu_n \to \int f \, d\mu$ với mỗi $f$ liên tục bị chặn (@def:wconv-weak). Trên đường thẳng, đây là hội tụ theo phân phối: $F_n(x) \to F(x)$ tại các điểm liên tục của $F$ (@prop:wconv-cdf). Các phân phối nhị thức chuẩn hóa hội tụ tới phân phối chuẩn, dù chúng sống trên các lưới.
- Định lý portmanteau (@thm:wconv-portmanteau) cho năm dạng tương đương: hàm liên tục bị chặn, hàm Lipschitz bị chặn, $\limsup_n \mu_n(F) \le \mu(F)$ với $F$ đóng, $\liminf_n \mu_n(G) \ge \mu(G)$ với $G$ mở, và $\mu_n(A) \to \mu(A)$ với các tập liên tục $A$, tức là $\mu(\partial A) = 0$.
- Định lý ánh xạ liên tục (@thm:wconv-mapping): nếu $X_n \Rightarrow X$ và $h$ liên tục ngoài một tập có khối lượng $0$ đối với phân phối của $X$, thì $h(X_n) \Rightarrow h(X)$. Sự hội tụ của các tọa độ không đủ cho các hàm của một cặp.
- Định lý chọn Helly (@thm:wconv-helly): mỗi dãy hàm phân phối có một dãy con hội tụ tại các điểm liên tục của một hàm phân phối khuyết. Khối lượng có thể thoát ra vô cùng, như với $\delta_n$ và $N(0, n)$.
- Một họ là chặt nếu một tập compact chứa toàn bộ khối lượng của mỗi phân phối trừ một phần $\varepsilon$ (@def:wconv-tight). Định lý Prokhorov (@thm:wconv-prokhorov): các họ chặt là compact tương đối, và trên một không gian Ba Lan thì điều ngược lại cũng đúng.
- Biểu diễn Skorokhod: trên đường thẳng, $X_n = F_n^{-1}(U)$ và $X = F^{-1}(U)$ cho $X_n \to X$ hầu chắc chắn (@prop:wconv-skorokhod-real), và điều tương tự đúng trên một không gian Ba Lan (@thm:wconv-skorokhod). Nhờ nó, $X_n \Rightarrow X$ cùng tính khả tích đều cho $\mathbb{E}[X_n] \to \mathbb{E}[X]$ (@prop:wconv-ui-means).
- Bổ đề Slutsky (@thm:wconv-slutsky): nếu $X_n \Rightarrow X$ và $Y_n \to c$ theo xác suất thì $X_n + Y_n \Rightarrow X + c$, $X_n Y_n \Rightarrow cX$ và $X_n / Y_n \Rightarrow X / c$ khi $c \ne 0$. Thống kê t hội tụ theo phân phối tới phân phối chuẩn với mọi phân phối có phương sai hữu hạn.
- Khoảng cách Lévy (@def:wconv-levy-distance) mêtric hóa hội tụ yếu trên đường thẳng, và khoảng cách Lévy-Prokhorov làm điều đó trên một không gian mêtric khả li (@prop:wconv-metric). Khoảng cách Kolmogorov thì không, vì $\delta_{1/n}$ luôn cách $\delta_0$ một khoảng $1$. Với số đếm nhị thức chuẩn hóa, cả hai khoảng cách đều giảm như $1/\sqrt{n}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mu_n \Rightarrow \mu$, $X_n \Rightarrow X$ | hội tụ yếu của các phân phối, và hội tụ theo phân phối | @sec:wconv-histograms |
| $\mathcal{B}(S)$ | σ-đại số Borel của một không gian mêtric $S$ | @sec:wconv-histograms |
| $C_b(S)$ | các hàm liên tục bị chặn trên $S$ | @sec:wconv-histograms |
| $\partial A$ | biên của một tập $A$ | @sec:wconv-portmanteau |
| $L(F, G)$ | khoảng cách Lévy giữa hai hàm phân phối | @sec:wconv-slutsky |
| $A^\varepsilon$ | các điểm có khoảng cách tới $A$ nhỏ hơn $\varepsilon$ | @sec:wconv-slutsky |
| $\pi(\mu, \nu)$ | khoảng cách Lévy-Prokhorov giữa hai phân phối | @sec:wconv-slutsky |
