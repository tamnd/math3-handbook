---
title: "Tóm tắt"
source: content/A9-lie-algebras/06-root-space-decomposition/summary.md
source_hash: "338b8d25"
translator: agent
reviewed_by: ""
---

- Một đại số con xuyến của một $L$ nửa đơn trên $\mathbb{C}$ gồm các phần tử nửa đơn. Nó abel (@prop:rtsp-toral-abelian), và các đại số con xuyến tối đại khác $0$ (@lem:rtsp-toral-exists).
- Mọi môđun trên $L$ là tổng trực tiếp của các không gian trọng của nó đối với một đại số con xuyến (@prop:rtsp-weight-decomposition), và $L_\alpha V_\mu \subseteq V_{\mu + \alpha}$ (@prop:rtsp-additive).
- Một đại số con xuyến tối đại $H$ là tâm hóa tử của chính nó (@thm:rtsp-centralizer). Vậy nó là một đại số con Cartan, và $\kappa$ không suy biến trên $H$ (@cor:rtsp-form-on-h).
- $L = H \oplus \bigoplus_{\alpha \in \Phi} L_\alpha$, và $\kappa$ chỉ ghép cặp $L_\alpha$ với $L_{-\alpha}$ (@prop:rtsp-decomposition).
- Mỗi nghiệm $\alpha$ có một bộ ba $e_\alpha, h_\alpha, f_\alpha$ và một bản sao của $\mathfrak{sl}_2$ (@thm:rtsp-sl2-of-root). Các không gian nghiệm có số chiều $1$, và các bội duy nhất của $\alpha$ trong $\Phi$ là $\pm\alpha$ (@thm:rtsp-dim-one).
- Dây của $\beta$ dọc theo $\alpha$ không có chỗ trống, $\beta(h_\alpha) = r - q$, và $[L_\alpha, L_\beta] = L_{\alpha + \beta}$ khi $\alpha + \beta$ là một nghiệm (@prop:rtsp-string).
- Không gian sinh thực $E$ của các nghiệm là một không gian euclid có số chiều thực $\dim_{\mathbb{C}} H$, và các phép phản xạ theo các nghiệm đưa $\Phi$ đến $\Phi$ (@thm:rtsp-euclidean).
- Các nghiệm của $\mathfrak{sl}_{n+1}$, $\mathfrak{so}_{2n+1}$, $\mathfrak{sp}_{2n}$ và $\mathfrak{so}_{2n}$ nằm trong bảng của @prop:rtsp-classical-roots.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\varepsilon_i$ | hàm cho phần tử thứ $i$ của một ma trận đường chéo, một trọng của các ma trận đường chéo | @sec:rtsp-weights |
| $V_\mu$ | không gian trọng của $\mu$ trong một môđun $V$, đối với một đại số con xuyến $H$ | @sec:rtsp-weights |
| $L_\alpha$ | không gian trọng của $\alpha$ trong môđun phụ hợp, là không gian nghiệm khi $\alpha$ là một nghiệm | @sec:rtsp-weights |
| $C_L(K)$ | tâm hóa tử của một tập con $K$ của một đại số Lie $L$ | @sec:rtsp-cartan |
| $N_L(K)$ | chuẩn hóa tử của một đại số con $K$ của một đại số Lie $L$ | @sec:rtsp-cartan |
| $t_\lambda$ | phần tử của $H$ biểu diễn một hàm tuyến tính $\lambda$ trên $H$ qua dạng Killing | @sec:rtsp-cartan |
| $\Phi$ | tập các nghiệm của một đại số Lie nửa đơn đối với $H$ | @sec:rtsp-decomposition |
| $h_\alpha$ | đối nghiệm của một nghiệm $\alpha$, bội của $t_{\alpha}$ có $\alpha(h_{\alpha}) = 2$ | @sec:rtsp-sl2 |
| $S_\alpha$ | bản sao của $\mathfrak{sl}_2$ thuộc về một nghiệm $\alpha$ | @sec:rtsp-sl2 |
| $\langle \beta, \alpha \rangle$ | số nguyên $\beta(h_{\alpha}) = 2(\beta, \alpha)/(\alpha, \alpha)$ cho hai nghiệm | @sec:rtsp-euclidean |
| $E$ | không gian sinh thực của các nghiệm, với tích trong từ dạng Killing | @sec:rtsp-euclidean |
