---
title: "Tóm tắt"
source: content/G7-algebraic-varieties/02-projective-varieties/summary.md
source_hash: "b5682373"
translator: agent
reviewed_by: ""
---

- Các điểm của $\mathbb{P}^n$ là các đường thẳng đi qua $0$ trong $k^{n + 1}$ (@def:pvar-space). Có $n + 1$ mảnh afin chuẩn $x_i \ne 0$, chúng phủ $\mathbb{P}^n$, và mỗi mảnh là một bản sao của $\mathbb{A}^n$ cùng với tôpô của nó (@prop:pvar-pieces). Một elip, một parabol và một hypebol là ba cách nhìn một đường conic (@prop:pvar-three-views).
- Các không gian con tuyến tính có số chiều $r$ và $s$ với $r + s \ge n$ luôn gặp nhau (@prop:pvar-linear).
- Một đa tạp xạ ảnh là tập không điểm chung của các dạng, và iđêan của nó là thuần nhất. Các phát biểu về các đa tạp xạ ảnh suy ra từ các phát biểu về các nón afin (@prop:pvar-cone).
- Các dạng không có không điểm chung nào trong $\mathbb{P}^n$ khi và chỉ khi iđêan của chúng chứa mọi dạng có một bậc nào đó. Nếu không thì $I(V(J)) = \operatorname{rad}(J)$ (@thm:pvar-nullstellensatz).
- Một đường thẳng gặp một siêu mặt bậc $d$ không chứa nó tại ít nhất một và nhiều nhất $d$ điểm (@prop:pvar-line-hypersurface).
- Iđêan của bao đóng xạ ảnh của $X$ được sinh bởi các thuần nhất hóa của mọi phần tử của $I(X)$ (@thm:pvar-closure). Các thuần nhất hóa của một tập sinh có thể là không đủ (@ex:pvar-extra-line).
- Nếu $\operatorname{char} k \ne 2$, hai mặt bậc hai tương đương xạ ảnh khi và chỉ khi chúng có cùng hạng (@thm:pvar-quadrics).
- Đường bậc ba xoắn là tập không điểm của ba dạng bậc hai, và chúng sinh ra iđêan của nó (@prop:pvar-twisted-cubic). Hai mặt bậc hai bất kỳ trong số đó gặp nhau theo đường bậc ba này và một đường thẳng (@prop:pvar-two-quadrics).
- Có một ánh xạ xạ ảnh đưa $n + 2$ điểm ở vị trí tổng quát tuyến tính đến $n + 2$ điểm khác như vậy (@prop:pvar-frames). Có một đường conic đi qua năm điểm mà không có bốn điểm nào nằm trên một đường thẳng (@prop:pvar-five-points).
- $\mathbb{P}^n(\mathbb{F}_q)$ có $1 + q + \dots + q^n$ điểm (@prop:pvar-count-space). Một đường conic hạng $3$ có $q + 1$ điểm khi $q$ lẻ (@prop:pvar-count-conic).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{P}^n$ | không gian xạ ảnh $n$ chiều trên $k$; $\mathbb{P}^n(K)$ cũng vậy trên một trường $K$ | @sec:pvar-space |
| $[a_0 : \dots : a_n]$ | điểm có các tọa độ thuần nhất này | @sec:pvar-space |
| $U_i$ | mảnh afin chuẩn $x_i \ne 0$, với ánh xạ $\varphi_i$ đến $\mathbb{A}^n$ | @sec:pvar-space |
| $H_\infty$ | siêu phẳng ở vô cực $x_0 = 0$ | @sec:pvar-space |
| $\mathbb{P}(W)$ | không gian con tuyến tính gồm các điểm trong $W \subseteq k^{n + 1}$ | @sec:pvar-space |
| $S_d$ | không gian các dạng bậc $d$ trong $S = k[x_0, \dots, x_n]$ | @sec:pvar-varieties |
| $V_{\mathrm{aff}}(J)$ | tập không điểm của $J$ trong $\mathbb{A}^{n + 1}$; $V(J)$ là tập không điểm trong $\mathbb{P}^n$ | @sec:pvar-varieties |
| $C(X)$ | nón afin trên $X$ | @sec:pvar-varieties |
| $f^{\mathrm{h}}$ | thuần nhất hóa của $f$ | @sec:pvar-closure |
| $\overline{X}$ | bao đóng xạ ảnh của $X$ | @sec:pvar-closure |
