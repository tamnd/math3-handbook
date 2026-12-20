---
title: "Tóm tắt"
source: content/G5-algebraic-topology/04-covering-spaces/summary.md
source_hash: "5bb0f837"
translator: agent
reviewed_by: ""
---

- Một ánh xạ phủ là một ánh xạ mà mỗi điểm phía dưới có một lân cận mở được phủ đều. Trên một không gian đáy liên thông, mọi thớ có cùng số điểm (@def:covr-covering, @lem:covr-sheets-constant).
- Các phép nâng từ một không gian liên thông mà trùng nhau tại một điểm thì trùng nhau khắp nơi. Các đường và các đồng luân nâng được (@prop:covr-unique-lift, @thm:covr-homotopy-lifting, @cor:covr-path-homotopy).
- Nhóm $\pi_1(X, x_0)$ tác động lên thớ từ bên phải, $p_*$ là đơn ánh lên nhóm con ổn định $H$ của $\tilde{x}_0$, và số lá là chỉ số của $H$. Các điểm khác của thớ cho các liên hợp của $H$ (@prop:covr-injective, @prop:covr-sheets, @lem:covr-conjugate).
- Một ánh xạ $f$ từ một không gian liên thông đường và liên thông đường địa phương nâng được đúng khi $f_* \pi_1(Y) \subseteq p_* \pi_1(\tilde{X})$. Vậy mọi ánh xạ $\mathbb{R}P^2 \to S^1$ đều đồng luân không, và hai không gian phủ đẳng cấu với nhau đúng khi các nhóm con của chúng liên hợp (@thm:covr-lifting-criterion, @prop:covr-rp2-circle, @prop:covr-isomorphic).
- Nhóm biến đổi phủ là $N(H) / H$, và không gian phủ là chuẩn tắc đúng khi $H$ chuẩn tắc (@thm:covr-deck-group).
- Với một tác động phủ của $G$ lên một không gian $Y$ đơn liên và liên thông đường địa phương, nhóm của $Y / G$ là $G$. Điều này cho $\pi_1(\mathbb{R}P^n) = \mathbb{Z}/2$ với $n \ge 2$, nhóm của chai Klein, và $\pi_1(L(m, r)) = \mathbb{Z}/m$ (@thm:covr-orbit, @cor:covr-rpn, @ex:covr-klein, @prop:covr-lens).
- Một không gian liên thông đường, liên thông đường địa phương và nửa địa phương đơn liên có một phủ phổ dụng, tạo từ các lớp đường xuất phát từ $x_0$. Các không gian phủ liên thông của nó tương ứng với các lớp liên hợp nhóm con của $\pi_1$, với thứ tự đảo ngược (@thm:covr-universal, @thm:covr-classification).
- Các không gian phủ của một bó đường tròn là các đồ thị Schreier, và các không gian phủ hữu hạn lá được cho bởi các bộ hoán vị. Vậy mỗi nhóm con của một nhóm tự do là tự do, có hạng $n (k - 1) + 1$ khi có chỉ số $n$ trong $F_k$ (@prop:covr-schreier, @cor:covr-permutations, @cor:covr-nielsen-schreier).
- Phép gấp quyết định tính thuộc và tính có chỉ số hữu hạn cho các nhóm con hữu hạn sinh của một nhóm tự do, và công thức truy hồi của Hall đếm các nhóm con chỉ số $n$ (@prop:covr-folding, @prop:covr-hall-count).
- Nhóm bện là nhóm của không gian gồm $n$ điểm trong mặt phẳng, và nó ánh xạ lên $S_n$ với hạt nhân là nhóm bện thuần (@prop:covr-braids).
- Các quaternion đơn vị phủ $SO(3)$ hai lần, nên $\pi_1(SO(3)) = \mathbb{Z}/2$, và điều này giải thích mẹo thắt lưng (Mục 4.7).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\tilde{X}$ | một không gian phủ của $X$ | @sec:covr-lifting |
| $p^{-1}(x)$ | thớ của $p$ trên điểm $x$ | @sec:covr-lifting |
| $\tilde{f}$ | một phép nâng của một ánh xạ $f$ qua một ánh xạ phủ | @sec:covr-lifting |
| $\tilde{x} \cdot [f]$ | điểm cuối của phép nâng từ $\tilde{x}$ của một vòng $f$ | @sec:covr-lifting |
| $H$ | nhóm con $p_* \pi_1(\tilde{X}, \tilde{x}_0)$ của một không gian phủ | @sec:covr-lifting |
| $\operatorname{Deck}(\tilde{X})$ | nhóm biến đổi phủ của một không gian phủ | @sec:covr-deck |
| $N(H)$ | chuẩn hóa tử của $H$ trong $\pi_1(X, x_0)$ | @sec:covr-deck |
| $L(m, r)$ | không gian thấu kính, không gian quỹ đạo của $S^3$ theo $\mathbb{Z}/m$ | @sec:covr-deck |
| $W$ | bông tai Hawaii | @sec:covr-classification |
| $X_H$ | không gian phủ ứng với một nhóm con $H$ | @sec:covr-classification |
| $X_k$ | bó $k$ đường tròn | @sec:covr-graphs |
| $\Sigma_H$ | đồ thị Schreier của một nhóm con $H$ của một nhóm tự do | @sec:covr-graphs |
| $\mathrm{Conf}_n$, $\mathrm{UConf}_n$ | các không gian gồm các bộ $n$ điểm phân biệt có thứ tự và không có thứ tự trong mặt phẳng | @sec:covr-graphs |
| $B_n$, $P_n$ | nhóm bện và nhóm bện thuần trên $n$ sợi | @sec:covr-graphs |
