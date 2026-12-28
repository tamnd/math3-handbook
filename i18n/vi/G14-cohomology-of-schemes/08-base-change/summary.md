---
title: "Tóm tắt"
source: content/G14-cohomology-of-schemes/08-base-change/summary.md
source_hash: "eb6ba95e"
translator: agent
reviewed_by: ""
---

- Với một họ phẳng trên một cơ sở afin Noether, có một phức hữu hạn $K^\bullet$ gồm các môđun xạ ảnh, chung cho cả họ, tính đối đồng điều của mọi thớ và đối đồng điều sau mọi phép đổi cơ sở (@thm:cohb-complex).
- Các số $h^i(y)$ chỉ có thể nhảy lên tại các điểm đặc biệt, và $\chi(y)$ là hằng địa phương (@thm:cohb-semicontinuity).
- Nếu $h^i$ là hằng và cơ sở là rút gọn thì $R^if_\ast\mathcal{F}$ là một phân thớ vectơ có các thớ thặng dư là các nhóm $H^i$ của các thớ của $f$ (@thm:cohb-grauert). Trên một cơ sở bất kỳ, tính toàn ánh của $\varphi^i(y)$ tại một điểm là đủ để có phép đổi cơ sở ở gần điểm đó (@thm:cohb-base-change).
- Cho $X$ là riêng và nguyên hình học trên $k$, và cho $T$ là rút gọn. Một phân thớ đường trên $X \times T$ có thu hẹp lên mọi thớ trên $T$ là tầm thường thì đến từ $T$ (@thm:cohb-seesaw). Với $Y$ liên thông và hạng ít nhất là $2$, ta có $\operatorname{Pic}\mathbb{P}(\mathcal{E}) = \mathbb{Z} \times \operatorname{Pic} Y$ (@cor:cohb-projective-bundle-picard).
- Nhóm $H^1(\mathcal{O}_X)$ đếm các biến dạng cấp một của các phân thớ đường (@thm:cohb-deformations). Với các lược đồ trơn, nhóm $H^1(\mathcal{T}_X)$ làm việc này (@thm:cohb-kodaira-spencer), và với các lược đồ con đóng thì đó là nhóm $H^0(\mathcal{N}_{Z/X})$ (@prop:cohb-hilbert-tangent). Các cản trở của các lược đồ trơn nằm trong $H^2(\mathcal{T}_X)$.
- Đầy đủ hóa của $R^if_\ast\mathcal{F}$ tại $y$ là giới hạn của đối đồng điều của các phép làm dày của thớ, không cần tính phẳng (@thm:cohb-formal-functions).
- Nếu $f$ là riêng và $f_\ast\mathcal{O}_X = \mathcal{O}_Y$ thì mọi thớ đều liên thông hình học (@thm:cohb-connected). Mỗi cấu xạ riêng là hợp thành của một cấu xạ như thế rồi đến một cấu xạ hữu hạn (@thm:cohb-stein).
- Một cấu xạ riêng có các thớ hữu hạn là hữu hạn (@cor:cohb-finite). Một cấu xạ tựa xạ ảnh có các thớ hữu hạn là hợp thành của một phép nhúng mở rồi đến một cấu xạ hữu hạn (@thm:cohb-zariski).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $h^i(y)$, $h^i(y, \mathcal{F})$ | số chiều của $H^i(X_y, \mathcal{F}_y)$ trên $\kappa(y)$ | @sec:cohb-complex |
| $K^\bullet$ | một phức hữu hạn tính đối đồng điều của mọi thớ | @sec:cohb-complex |
| $\varphi^i(y)$ | ánh xạ đổi cơ sở $R^if_\ast\mathcal{F} \otimes \kappa(y) \to H^i(X_y, \mathcal{F}_y)$ | @sec:cohb-base-change |
| $X[\varepsilon]$ | lược đồ $X \times_k \operatorname{Spec} k[\varepsilon]$ với $\varepsilon^2 = 0$ | @sec:cohb-deformations |
| $\mathcal{T}_X$ | bó tiếp xúc $\mathcal{H}om(\Omega_{X/k}, \mathcal{O}_X)$ | @sec:cohb-deformations |
| $\mathcal{N}_{Z/X}$ | bó pháp của $Z$ trong $X$ | @sec:cohb-deformations |
| $X_m$, $\mathcal{F}_m$ | phép làm dày của một thớ cho bởi $I^m$, và thu hẹp của $\mathcal{F}$ | @sec:cohb-formal-functions |
