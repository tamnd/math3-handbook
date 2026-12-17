---
title: Các nhóm diềm và mười bảy nhóm hình nền
source: content/G2-classical-geometry/04-wallpaper-groups/index.md
source_hash: "774cc3b1"
translator: agent
reviewed_by: ""
---

Hãy nhìn @fig:wpg-opening. Một hình nhỏ lặp lại trên khắp mặt phẳng. Bạn có thể trượt hoa văn lên chính nó theo hai hướng, và bạn cũng có thể xoay nó một góc vuông quanh mỗi chấm đen. Một số đường thẳng đóng vai trò gương. Dọc theo những đường thẳng khác, hoa văn trùng với chính nó khi bạn lật nó qua đường thẳng rồi trượt nó.

::: figure fig:wpg-opening {fig=g2-wpg-opening width=0.5}
Một hoa văn có nhóm p4g. Hoa văn trùng với chính nó qua phép quay một phần tư vòng quanh mỗi chấm đen và qua phép quay nửa vòng quanh mỗi chấm trắng. Các đường liền là gương. Dọc theo mỗi đường nét đứt, một phép phản xạ rồi một phép trượt nửa bước biến hoa văn thành chính nó. Không có gương nào đi qua một chấm đen.
:::

Các chuyển động biến một hoa văn thành chính nó tạo thành một nhóm. Trong chương này ta tìm mọi nhóm có thể xuất hiện. Với một hoa văn lặp lại theo một hướng, như trên một đường viền, có bảy nhóm. Với một hoa văn lặp lại theo hai hướng, như trên giấy dán tường, có mười bảy nhóm.

Công cụ không nhiều. Các phần tuyến tính của các chuyển động tạo thành một nhóm hữu hạn các ma trận trực giao, gọi là nhóm điểm. Các phép trượt tạo thành một lưới, và nhóm điểm biến lưới thành chính nó. Một phép quay biến một lưới thành chính nó có cấp 1, 2, 3, 4 hoặc 6. Sau đó, việc đếm là một cuộc xét các trường hợp cẩn thận.

## Mục tiêu

Sau chương này bạn có thể:

- tìm nhóm con tịnh tiến và nhóm điểm của một nhóm các chuyển động của mặt phẳng;
- chứng minh rằng một nhóm con rời rạc của $\mathbb{R}^2$ là $\{0\}$, một nhóm cyclic hoặc một lưới phẳng;
- gọi tên bảy nhóm diềm và tìm nhóm của một hoa văn đường viền;
- rút gọn một cơ sở của một lưới phẳng, và tìm kiểu của lưới;
- chứng minh rằng một phép quay giữ nguyên một lưới có cấp 1, 2, 3, 4 hoặc 6;
- chứng minh rằng có đúng mười bảy nhóm hình nền;
- gọi tên nhóm của một hoa văn hình nền bằng một sơ đồ câu hỏi, và cho ký hiệu orbifold của nó;
- tính nhóm của một hoa văn và một cơ sở rút gọn bằng máy tính.

## Kiến thức cần có

Từ A1 bạn cần [[orthogonal-matrix|ma trận trực giao]] và [[trace|vết]] của một ma trận. Từ A3 bạn cần [[group-homomorphism|đồng cấu]], [[normal-subgroup|nhóm con chuẩn tắc]] và [[quotient-group|nhóm thương]] cùng định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism), các [[dihedral-group|nhóm nhị diện]] (@def:grp-dihedral), [[group-action|tác động nhóm]] (@def:act-action), [[semidirect-product|tích nửa trực tiếp]] (@def:sdp-semidirect) và [[free-abelian-group|nhóm abel tự do]] (@def:fab-free-abelian). Từ S12 bạn cần [[translation|phép tịnh tiến]], [[rotation-about-a-point|phép quay]] và [[reflection-in-a-line|phép đối xứng trục]].

Từ Chương 2 ta dùng ba sự kiện. Mỗi phép đẳng cự của mặt phẳng có dạng $x \mapsto Ax + b$ với $A$ thuộc $\mathrm{O}(2)$ (@thm:ipl-affine). Nó là một phép tịnh tiến, một phép quay, một phép phản xạ hoặc một phép đối xứng trượt (@thm:ipl-chasles). Một nhóm hữu hạn các phép đẳng cự là cyclic hoặc nhị diện (@thm:ipl-leonardo).
