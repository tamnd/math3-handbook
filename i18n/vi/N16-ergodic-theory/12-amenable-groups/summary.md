---
title: "Tóm tắt"
source: content/N16-ergodic-theory/12-amenable-groups/summary.md
source_hash: "4658efe0"
translator: agent
reviewed_by: ""
---

- Một dãy Følner gồm các tập hữu hạn mà mỗi bước chỉ làm thay đổi một tỉ lệ nhỏ. Một nhóm đếm được có một dãy như vậy khi và chỉ khi nó có một trung bình bất biến, và khi và chỉ khi nó thỏa mãn điều kiện Reiter.
- Các nhóm con, các nhóm thương, các mở rộng và các hợp tăng bảo toàn tính chất này. Mọi nhóm abel đếm được là amenable, còn một nhóm chứa nhóm tự do trên hai chữ cái thì không.
- Tính amenable của một nhóm đếm được tương đương với điều kiện sau. Mỗi tác động của nhóm bằng các phép đồng phôi lên một không gian mêtric compact khác rỗng có một độ đo xác suất bất biến.
- Các trung bình trên mỗi dãy Følner hội tụ trong $L^2$ tới phép chiếu lên các hàm bất biến.
- Sự hội tụ từng điểm đúng cho các hình lập phương trong $\mathbb{Z}^d$ và mọi $f \in L^1$. Nó sai với một số dãy khoảng, và nó đúng với mọi dãy Følner ôn hòa.
- Tác động Ledrappier của $\mathbb{Z}^2$ là trộn nhưng không trộn bậc $3$.

| Nhóm | Amenable? | Lý do |
| --- | --- | --- |
| lưới $\mathbb{Z}^d$ | có | các hình lập phương, tỉ lệ $\frac2n$ |
| nhóm người thắp đèn | có | @eq:flr-lamp-folner, nhưng không phải các hình cầu |
| nhóm tự do, $\mathrm{SL}_2(\mathbb{Z})$ | không | phân tích nghịch lý |

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Gamma$ | nhóm đếm được | @sec:flr-actions |
| $T_g$ | ánh xạ của $g$ trong một tác động | @sec:flr-actions |
| $\mathcal{I}_\Gamma$ | σ-đại số các tập bất biến | @sec:flr-actions |
| $V_g f$ | $f \circ T_g$ | @sec:flr-actions |
| $A_F f$ | trung bình của $f \circ T_g$ trên $g \in F$ | @sec:flr-actions |
| $A \triangle B$ | các điểm thuộc đúng một trong hai tập $A$ và $B$ | @sec:flr-opening |
| $B_n$ | các tích của không quá $n$ phần tử sinh | @sec:flr-opening |
| $F_n$ | tập của một dãy Følner | @sec:flr-means |
| $Q_n$ | hình lập phương $[0, n)^d$ | @sec:flr-means |
| $m$ | trung bình bất biến | @sec:flr-means |
| $L_s\varphi$ | hàm $g \mapsto \varphi(sg)$ | @sec:flr-means |
| $\varphi_S$, $p_S$ | tổng của các bit trong $S$, và của các giá trị của chúng trong $\mathbb{F}_2(a)$ | @sec:flr-beyond |
