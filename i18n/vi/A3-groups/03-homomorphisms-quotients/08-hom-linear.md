---
title: Trường hợp tuyến tính
source: content/A3-groups/03-homomorphisms-quotients/08-hom-linear.md
source_hash: "0e334128"
translator: agent
reviewed_by: ""
---

## Không gian thương như nhóm thương {#sec:hom-linear-link link=A2}

Mục này nối chương với các không gian thương của A2, và phần còn lại của sách không phụ thuộc vào nó. A2 xây dựng [[quotient-space|không gian thương]] $V/W$ của một không gian vectơ theo một không gian con (@def:quo-quotient-space) và chứng minh ba định lý đẳng cấu cho nó. Đó là các định lý của chương này cho nhóm cộng $(V, +)$, với các vô hướng được mang theo.

Hãy quên các vô hướng đi. Khi đó $W$ là một nhóm con của nhóm abel $(V, +)$, như @sec:cos-subspaces cho thấy, và nó chuẩn tắc vì $(V, +)$ là abel. Vậy $V/W$ là một nhóm thương, với tổng $(u + W) + (v + W) = (u + v) + W$ của @prop:hom-quotient-group. Các vô hướng thêm một quy tắc, $c(v + W) = cv + W$, và quy tắc này xác định tốt vì $W$ đóng với phép nhân với vô hướng (@prop:quo-well-defined). Một ánh xạ tuyến tính $T : V \to U$ là một đồng cấu của các nhóm cộng, hạt nhân của nó như một ánh xạ tuyến tính là hạt nhân của nó như một đồng cấu, và điều tương tự đúng với các ảnh.

Vậy mỗi định lý của A2 là một định lý của chương này, cộng thêm một phép kiểm tra rằng đẳng cấu tôn trọng các vô hướng.

| Chương này | A2, Chương 2 |
| --- | --- |
| @prop:hom-universal | @thm:quo-universal |
| @thm:hom-first-isomorphism | @thm:quo-first-isomorphism |
| @thm:hom-second-isomorphism | @thm:quo-second-isomorphism |
| @thm:hom-third-isomorphism | @thm:quo-third-isomorphism |
| @thm:hom-correspondence | @thm:quo-correspondence |

Chẳng hạn, đẳng cấu $\bar\varphi$ của @thm:hom-first-isomorphism cho một ánh xạ tuyến tính $T$ đưa $v + \ker T$ tới $Tv$. Nó tôn trọng các vô hướng, vì $\bar\varphi(c(v + \ker T)) = T(cv) = c\,Tv$. Đây là đẳng cấu của @thm:quo-first-isomorphism.

Có hai điều thay đổi khi chuyển từ không gian vectơ sang nhóm. Thứ nhất, mọi không gian con đều chuẩn tắc, nên A2 không bao giờ cần giả thiết chuẩn tắc; với nhóm, đó là toàn bộ cái khó. Thứ hai, một không gian vectơ tách thành $V \cong W \oplus V/W$, nhưng một nhóm không nhất thiết tách theo cùng cách đó. A2 cảnh báo về điều này ở @pit:quo-groups-do-not-split. Nhóm $\mathbb{Z}/4$ có nhóm con $\{0, 2\}$ cấp 2 với nhóm thương cấp 2, nhưng $\mathbb{Z}/4$ là cyclic, nên nó không đẳng cấu với $\mathbb{Z}/2 \times \mathbb{Z}/2$. Chương 7 nghiên cứu khi nào một nhóm được dựng từ một nhóm con chuẩn tắc và một nhóm thương.

::: check chk:hom-linear
1. Cho $T : \mathbb{R}^3 \to \mathbb{R}$, $T(x, y, z) = x + y + z$. Hãy mô tả các lớp kề của $\ker T$ và nhóm $\mathbb{R}^3/\ker T$.
2. Trong $(\mathbb{Z}/2)^3$, cho $W$ được sinh bởi $(1, 1, 0)$. $(\mathbb{Z}/2)^3/W$ có bao nhiêu phần tử, và nó có phải là một không gian vectơ trên $\mathbb{Z}/2$ không?
:::
