---
title: "Tóm tắt"
source: content/G14-cohomology-of-schemes/01-sheaf-cohomology/summary.md
source_hash: "887136b2"
translator: agent
reviewed_by: ""
---

- Với một dãy khớp ngắn $0 \to \mathcal{F} \to \mathcal{G} \to \mathcal{H} \to 0$, nhóm $H^1(X, \mathcal{F})$ chứa các cản trở đối với việc nâng các lát cắt của $\mathcal{H}$ lên $\mathcal{G}$ (@eq:shfc-two-long).
- Trên một không gian vành có đủ môđun nội xạ, và các môđun này là nhão. Các nhóm $H^i(X, \mathcal{F})$ của một $\mathcal{O}_X$-môđun là các môđun trên $\Gamma(X, \mathcal{O}_X)$, và mọi giải thức gồm các môđun nhão đều tính được chúng (@thm:shfc-injectives, @thm:shfc-compare).
- Nếu mọi tầng của một bộ lọc hữu hạn đều có $H^i = 0$ với một $i$ cố định thì bó cũng vậy (@lem:shfc-filtration). Vậy một lược đồ với một iđêan lũy linh có cùng tính triệt tiêu như lược đồ con đóng của iđêan đó (@prop:shfc-thickening).
- Giải thức Godement là một giải thức nhão và là một hàm tử khớp theo bó (@prop:shfc-godement). Trên một không gian Noether, giải thức này cho thấy $H^i$ giao hoán với các đối giới hạn lọc (@thm:shfc-colimit).
- Một bó nhóm abel trên một không gian Noether có số chiều $n$ có $H^i = 0$ với $i > n$ (@thm:shfc-vanishing). Cận này đạt được (@ex:shfc-sharp).
- Các phần tử của $H^1(X, \mathcal{F})$ là các lớp của $\mathcal{F}$-torsor, và torsor các lát cắt nâng của $s$ có lớp $\delta(s)$ (@thm:shfc-torsors). Đối với môđun, chúng cũng là các mở rộng của $\mathcal{O}_X$ bởi $\mathcal{F}$ (@prop:shfc-ext-one).
- Nhóm $\operatorname{Pic} X$ là $H^1(X, \mathcal{O}_X^\times)$. Với một phép làm dày có iđêan $\mathcal{I}$ mà bình phương bằng không, hai nhóm $H^1(X, \mathcal{I})$ và $H^2(X, \mathcal{I})$ kiểm soát các phân thớ đường (@cor:shfc-picard, @prop:shfc-thickening-picard).
- Bó $R^if_\ast\mathcal{F}$ đến từ các nhóm $H^i(f^{-1}(V), \mathcal{F})$ (@prop:shfc-direct-image). Nếu bó này bằng $0$ với mọi $i > 0$ thì $\mathcal{F}$ và $f_\ast\mathcal{F}$ có cùng đối đồng điều (@cor:shfc-leray).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $H^i(X, \mathcal{F})$ | đối đồng điều bậc $i$ của bó, với các môđun thì là một môđun trên $\Gamma(X, \mathcal{O}_X)$ | @sec:shfc-modules |
| $j_!\mathcal{F}$ | bó thác triển bởi 0 từ một tập mở | @sec:shfc-modules |
| $x_\ast E$ | bó chọc trời $E$ tại điểm $x$ | @sec:shfc-modules |
| $\mathcal{C}^n(\mathcal{F})$ | các số hạng của giải thức Godement, trong đó $\mathcal{C}^0(\mathcal{F})$ là bó các lát cắt không liên tục | @sec:shfc-noetherian |
| $\mathcal{T}_s$ | torsor các lát cắt nâng của một lát cắt $s$ | @sec:shfc-torsors |
| $c(\mathcal{T})$ | lớp của một torsor trong $H^1$ | @sec:shfc-torsors |
| $\mathcal{O}_X^\times$ | bó các phần tử khả nghịch của $\mathcal{O}_X$ | @sec:shfc-torsors |
| $R^if_\ast\mathcal{F}$ | ảnh trực tiếp bậc cao thứ $i$ | @sec:shfc-direct-images |
