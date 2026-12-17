---
title: Các phép đẳng cự của không gian
source: content/G2-classical-geometry/03-space-isometries/index.md
source_hash: "870e18b0"
translator: agent
reviewed_by: ""
---

Một con xúc xắc có thể nằm trên mặt bàn theo $24$ cách, mỗi cách ứng với một phép quay biến khối lập phương thành chính nó. Quả cầu của một cần điều khiển xoay quanh tâm của nó, và mỗi vị trí đạt được bằng một lần xoay duy nhất quanh một trục. Một con vít đi vào gỗ bằng một lần xoay cùng một lần đẩy dọc theo cùng một đường thẳng. Chương này tìm mọi chuyển động của không gian giữ nguyên khoảng cách, và các nhóm hữu hạn mà chúng tạo thành. @fig:isp-opening cho thấy năm khối mà các nhóm của chúng là trọng tâm của chương.

::: figure fig:isp-opening {fig=g2-isp-opening width=1}
Năm khối Platon: khối tứ diện đều $\{3, 3\}$, khối lập phương $\{4, 3\}$, khối bát diện đều $\{3, 4\}$, khối mười hai mặt đều $\{5, 3\}$ và khối hai mươi mặt đều $\{3, 5\}$. Các cạnh bị khuất được vẽ nét đứt.
:::

Một phép đẳng cự của không gian là một ánh xạ $x \mapsto Ax + b$ với $A$ thuộc $O(3)$, và nó là tích của nhiều nhất bốn phép phản xạ qua các mặt phẳng. Định lý Euler nói rằng mỗi phép quay quanh một điểm là một phép quay quanh một trục, và nhờ nó ta tìm được mọi loại. Có các phép quay, các phép tịnh tiến và các phép xoắn vít, và có các phép phản xạ, các phép đối xứng trượt và các phép quay phản xạ. Sau đó ta chuyển sang các khối Platon. Công thức Euler $V - E + F = 2$ chỉ cho phép năm khối như vậy, và các nhóm quay của chúng là $A_4$, $S_4$ và $A_5$. Việc đếm các điểm bất động trên mặt cầu cho thấy ba nhóm này, các nhóm cyclic và các nhóm nhị diện là tất cả các nhóm hữu hạn gồm các phép quay. Chương kết thúc bằng một chương trình sinh các nhóm một cách chính xác.

## Mục tiêu

Sau chương này bạn có thể:

- viết mỗi phép đẳng cự của không gian thành tích của nhiều nhất bốn phép phản xạ, và gọi tên loại của nó;
- tìm trục và góc của một ma trận quay, và viết ma trận của một phép quay với trục và góc cho trước;
- liệt kê năm đa diện đều cùng các ký hiệu Schläfli và các đa diện đối ngẫu của chúng;
- tìm các nhóm quay của các khối Platon và đồng nhất chúng với $A_4$, $S_4$ và $A_5$;
- chứng minh rằng mỗi nhóm hữu hạn gồm các phép quay của không gian là cyclic, nhị diện, tứ diện, bát diện hoặc hai mươi mặt;
- dựng các nhóm con hữu hạn của $O(3)$ từ các nhóm con hữu hạn của $SO(3)$, và tính một nhóm từ các phần tử sinh của nó.

## Kiến thức cần có

Chương 2 là khuôn mẫu cho chương này, và ta dùng các kết quả về mặt phẳng của nó, @prop:ipl-o2 và @thm:ipl-leonardo. Từ A1 bạn cần [[orthogonal-matrix|ma trận trực giao]], [[cross-product|tích có hướng]], [[trace|vết]] và [[eigenvalue|trị riêng]]. Từ A3 bạn cần [[group-action|tác động nhóm]] cùng định lý quỹ đạo và nhóm con ổn định, [[conjugacy-class|lớp liên hợp]], [[alternating-group|nhóm thay phiên]] và [[simple-group|nhóm đơn]]. Ta dùng công thức Euler cho các đa diện, mà Chương 7 chứng minh bằng diện tích cầu.
