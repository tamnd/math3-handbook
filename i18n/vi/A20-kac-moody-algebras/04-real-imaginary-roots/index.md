---
title: "Nghiệm thực, nghiệm ảo và nhóm Weyl"
source: content/A20-kac-moody-algebras/04-real-imaginary-roots/index.md
source_hash: "efe83f04"
translator: agent
reviewed_by: ""
---

Một hệ nghiệm của A9 là hữu hạn, và nhóm Weyl hoán vị các nghiệm của nó. Một đại số Kac-Moody có chiều vô hạn có vô hạn nghiệm, và các phép phản xạ theo các nghiệm đơn vẫn hoán vị chúng. Nhưng bây giờ có những nghiệm không phải là ảnh của một nghiệm đơn. Chương này định nghĩa nhóm Weyl của $\mathfrak{g}(A)$, cho một phép trình bày của nó và nón gồm các buồng của nó, và chia các nghiệm thành nghiệm thực và nghiệm ảo. Các nghiệm thực có tính chất như các nghiệm của A9. Các nghiệm ảo đến từ những điểm dàn trong một nón, những điểm có giá liên thông. Với các ma trận afin, ta tìm mọi nghiệm, và mô tả nhóm Weyl như một mở rộng của một nhóm Weyl hữu hạn bởi một dàn các phép tịnh tiến.

::: figure fig:rirt-opening {fig=a20-rirt-opening width=0.8}
Các nghiệm của $(2, -2; -2, 2)$ tại các điểm $(x, y)$, ứng với $x\alpha_0 + y\alpha_1$ có chiều cao từ $-9$ đến $9$. Các chấm đặc là các nghiệm $\pm\alpha_1 + n\delta$ trên các đường thẳng $y - x = \pm 1$. Các chấm rỗng là các nghiệm $n\delta$ trên đường chéo. Các mũi tên biểu diễn $r_0r_1$, ánh xạ đưa $\alpha_1 + n\delta$ đến $\alpha_1 + (n - 2)\delta$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- định nghĩa nhóm Weyl của $\mathfrak{g}(A)$ và chứng minh rằng nó hoán vị các nghiệm và giữ nguyên các bội, kể cả trong một biểu diễn mà các $e_i$ và $f_i$ lũy linh địa phương;
- chứng minh điều kiện trao đổi, công thức độ dài và phép trình bày của $W$ bằng các số $m_{ij}$;
- mô tả nón Tits, và từ nón ấy quyết định khi nào $W$ hữu hạn;
- chứng minh các tính chất của nghiệm thực, và mô tả các nghiệm ảo bằng tập $\mathcal{K}$;
- liệt kê các nghiệm thực của một đại số afin không xoắn và của $A_2^{(2)}$;
- viết nhóm Weyl afin thành một tích nửa trực tiếp với các phép tịnh tiến, và dùng các hốc của nó;
- tính các nghiệm của ma trận hyperbolic $(2, -3; -3, 2)$.

## Kiến thức cần có

Từ Chương 1 bạn cần ba kiểu ma trận (@def:gcmx-types, @thm:gcmx-trichotomy), các dạng (@thm:gcmx-form) và các nhãn (@def:gcmx-marks, @prop:gcmx-highest-root). Từ Chương 2 bạn cần đại số $\mathfrak{g}(A)$ (@def:kmal-kac-moody), @lem:kmal-vacuum và tính lũy linh địa phương (@prop:kmal-locally-nilpotent). Từ Chương 3 bạn cần dạng chuẩn (@def:ivbf-standard, @eq:ivbf-coroot) và dạng chuẩn hóa của một đại số afin (@prop:ivbf-normalized). Từ A9 bạn cần các môđun của $\mathfrak{sl}_2$ (@thm:sltw-classification), [[weyl-group|nhóm Weyl]] của một hệ nghiệm và phép trình bày của nó (@thm:wgrp-presentation). Từ A3 bạn cần các phép trình bày (@def:pres-presentation) và [[semidirect-product|tích nửa trực tiếp]] (@thm:sdp-internal-semidirect).
