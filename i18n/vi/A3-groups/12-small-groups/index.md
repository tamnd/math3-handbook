---
title: Các nhóm cấp không quá 15
source: content/A3-groups/12-small-groups/index.md
source_hash: "e226060d"
translator: agent
reviewed_by: ""
---

Có bao nhiêu nhóm cấp 8? Bạn đã biết năm nhóm: chiếc đồng hồ $\mathbb{Z}/8$, các tích $\mathbb{Z}/4 \times \mathbb{Z}/2$ và $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/2$, nhóm đối xứng $D_4$ của hình vuông, và nhóm quaternion $Q_8$. Chương này chứng minh rằng không có nhóm nào khác. Chương cũng làm như vậy cho mọi cấp tới 15. Kết quả là danh sách ở @fig:cls-all-groups: 28 nhóm, mỗi nhóm một ô.

::: figure fig:cls-all-groups {fig=a3-cls-opening width=0.95}
Các nhóm cấp $n \leq 15$, sai khác đẳng cấu, mỗi nhóm một ô. Ô xanh lam là các nhóm abel, và ô cam là các nhóm không abel. Một cấp nguyên tố cho một nhóm; các cấp 8 và 12 mỗi cấp cho năm nhóm.
:::

Công cụ là các công cụ của những chương trước: định lý Lagrange, định lý Cauchy, các định lý Sylow, tích nửa trực tiếp, định lý cấu trúc cho các nhóm abel hữu hạn, và phép trình bày nhóm. Mỗi cấp cần hai bước. Trước hết ta chứng minh rằng mọi nhóm có cấp đó là một nhóm trong một danh sách ngắn. Sau đó ta chứng minh rằng các nhóm trong danh sách không đẳng cấu với nhau. Cho bước thứ hai, tới cấp 15 chỉ cần một bất biến: số phần tử có mỗi cấp. Chương kết thúc bằng một cái nhìn về các cấp lớn hơn, ở đó số nhóm tăng nhanh và bất biến này không còn đủ.

## Mục tiêu

Sau chương này, bạn có thể:

- tính phân bố cấp của một nhóm nhỏ, và dùng nó để chứng minh rằng hai nhóm không đẳng cấu;
- liệt kê các nhóm cấp $p$, $p^2$ và $pq$ với các số nguyên tố $p$ và $q$, và chứng minh rằng danh sách là đầy đủ;
- chứng minh rằng có đúng năm nhóm cấp 8 và năm nhóm cấp 12, và mô tả mỗi nhóm như các phép đối xứng, như các hoán vị và bằng một phép trình bày;
- gọi tên một nhóm cho trước có cấp không quá 15, chẳng hạn $U(15)$ hay các phép quay của một chiếc hộp, từ phân bố cấp của nó;
- kiểm tra hai nhóm nhỏ có đẳng cấu hay không bằng chương trình;
- phát biểu những điều đã biết về các nhóm cấp $p^3$, cấp 16, và các cấp lớn hơn.

## Kiến thức cần có

Chương này dùng phần lớn cuốn sách. Từ Chương 1, bạn cần [[group-isomorphism|các đẳng cấu]] và các tính chất mà chúng giữ (@prop:grp-isomorphism-invariants), và [[dihedral-group|các nhóm nhị diện]] (@def:grp-dihedral). Từ Chương 2, bạn cần định lý Lagrange (@thm:cos-lagrange), các nhóm cấp nguyên tố (@cor:cos-prime-order) và nhóm quaternion (@def:cos-quaternion). Từ Chương 4 và 5, bạn cần định lý Cauchy (@thm:act-cauchy), các nhóm cấp $p^2$ (@cor:act-order-p-squared) và các định lý Sylow (@thm:syl-third). Từ Chương 7 và 8, bạn cần [[semidirect-product|tích nửa trực tiếp]] (@thm:sdp-internal-semidirect, @prop:sdp-order-pq) và số đếm các nhóm abel (@prop:fab-count-p-power). Từ Chương 11, bạn cần phép trình bày nhóm và định lý von Dyck (@thm:pres-dyck).
