---
title: "Tóm tắt"
source: content/G13-schemes/04-fibre-products/summary.md
source_hash: "efdac524"
translator: agent
reviewed_by: ""
---

- Tích thớ $X \times_S Y$ là lược đồ có các điểm với giá trị trong $T$ là các cặp khớp nhau trên $S$ (@def:fpr-fibre-product).
- Nó tồn tại với mọi cấu xạ. Với các lược đồ afin nó là $\operatorname{Spec}(A \otimes_R B)$, và nói chung nó được dán từ các mảnh như vậy (@thm:fpr-existence).
- Các điểm trên một cặp $(x, y)$ là các điểm của $\operatorname{Spec}(\kappa(x) \otimes_{\kappa(s)} \kappa(y))$. Có ít nhất một điểm, có thể có nhiều điểm, và vành này có thể có các phần tử lũy linh (@prop:fpr-points).
- Thớ $X_s$ là phép đổi cơ sở sang $\operatorname{Spec}\kappa(s)$, và các điểm của nó là các điểm của $f^{-1}(s)$ (@def:fpr-fibre).
- Phép đổi cơ sở bao gồm phép rút gọn modulo $p$ và phép mở rộng trường (@def:fpr-base-change). Một cấu xạ đến $X_{S'}$ trên $S'$ là một cấu xạ đến $X$ trên $S$.
- Các lược đồ con đóng của $\operatorname{Spec} A$ là các $\operatorname{Spec} A/I$ (@thm:fpr-closed-affine). Các phép nhúng được bảo toàn qua hợp thành và phép đổi cơ sở (@prop:fpr-immersions).
- Giao của hai lược đồ con đóng là tích thớ của chúng, và nó ghi lại được sự tiếp xúc.
- Mỗi tập đóng có đúng một cấu trúc rút gọn (@prop:fpr-reduced). Ảnh của một cấu xạ tựa compact là một lược đồ con đóng trên bao đóng của ảnh (@prop:fpr-image).
- Bất khả quy trên $\overline{k}$ có nghĩa là bất khả quy hình học (@prop:fpr-geometric-test). Trên một trường hoàn chỉnh, rút gọn có nghĩa là rút gọn hình học (@prop:fpr-perfect).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Hom}_S(X, Y)$ | tập các $S$-cấu xạ từ $X$ đến $Y$, với hai lược đồ trên $S$ | @sec:fpr-base |
| $X \times_S Y$ | tích thớ trên $S$ | @sec:fpr-base |
| $\Delta_X$ | đường chéo $X \to X \times_S X$ | @sec:fpr-base |
| $\mathbb{A}^n_S$, $\mathbb{P}^n_S$ | không gian afin và không gian xạ ảnh trên một lược đồ $S$ | @sec:fpr-existence |
| $X_s$ | thớ trên điểm $s$ | @sec:fpr-points |
| $X_{S'}$, $X_A$ | phép đổi cơ sở sang $S'$ hoặc sang $\operatorname{Spec} A$ | @sec:fpr-base-change |
| $Z \cap Z'$ | giao của các lược đồ con đóng | @sec:fpr-immersions |
| $X_{\mathrm{red}}$ | cấu trúc rút gọn trên $X$ | @sec:fpr-reduced |
| $\overline{k}$ | một bao đóng đại số của $k$ | @sec:fpr-geometric |
