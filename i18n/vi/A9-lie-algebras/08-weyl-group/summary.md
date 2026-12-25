---
title: "Tóm tắt"
source: content/A9-lie-algebras/08-weyl-group/summary.md
source_hash: "70e7e7f6"
translator: agent
reviewed_by: ""
---

- Nhóm Weyl $W$ được sinh bởi các phép phản xạ $s_\alpha$. Nó là một nhóm hữu hạn các hoán vị của $\Phi$, và $ws_\alpha w^{-1} = s_{w\alpha}$ (@prop:wgrp-finite).
- $W(A_n)$ là $S_{n+1}$. $W(B_n) = W(C_n)$ có $2^nn!$ phần tử, và $W(D_n)$ với $n \geq 2$ có $2^{n-1}n!$ (@prop:wgrp-classical).
- $s_i$ hoán vị các nghiệm dương khác $\alpha_i$ (@lem:wgrp-simple-permutes). Các phép phản xạ đơn sinh ra $W$, và mọi nghiệm là ảnh của một nghiệm đơn (@thm:wgrp-generated).
- Độ dài $\ell(w)$ là số các nghiệm dương mà $w$ biến thành âm. $\ell(ws_i)$ là $\ell(w) + 1$ hoặc $\ell(w) - 1$, tùy theo dấu của $w\alpha_i$ (@prop:wgrp-length-inversions). Một từ không có độ dài nhỏ nhất có thể bỏ đi hai chữ cái (@lem:wgrp-deletion).
- Với hai buồng bất kỳ có đúng một $w \in W$ gửi buồng thứ nhất đến buồng thứ hai. Điều tương tự đúng cho các cơ sở nghiệm (@thm:wgrp-regular).
- Mọi quỹ đạo trong $E$ có một điểm trong buồng cơ bản đóng (@prop:wgrp-fundamental-domain). Các phép phản xạ đơn cố định điểm này sinh ra nhóm con ổn định của nó (@prop:wgrp-stabilizer).
- Phần tử dài nhất $w_0$ gửi $\Phi^+$ đến $\Phi^-$, có độ dài $N$, và $w_0^2 = e$ (@prop:wgrp-longest).
- Các hệ thức $(s_is_j)^{m_{ij}} = e$ với $m_{ii} = 1$ và $m_{ij} \in \{2, 3, 4, 6\}$ trình bày $W$ (@thm:wgrp-presentation).
- Cấp của $W$ là một tích của $\ell$ kích thước quỹ đạo (@alg:wgrp-order). Trong mọi kiểu bất khả quy $2N = \ell h_W$ (@prop:wgrp-coxeter-table).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $W$, $W(\Phi)$ | nhóm Weyl của hệ nghiệm $\Phi$ | @sec:wgrp-definition |
| $s_i$ | phép phản xạ đơn của nghiệm đơn $\alpha_i$ | @sec:wgrp-simple |
| $a_{ij}$ | số nguyên $2(\alpha_i, \alpha_j)/(\alpha_j, \alpha_j)$ của hai nghiệm đơn | @sec:wgrp-simple |
| $\ell(w)$ | độ dài của $w$, số nhỏ nhất các phép phản xạ đơn có tích $w$ | @sec:wgrp-length |
| $\operatorname{Inv}(w)$ | tập các nghiệm dương mà $w$ gửi đến các nghiệm âm | @sec:wgrp-length |
| $n(w)$ | số phần tử của $\operatorname{Inv}(w)$, bằng độ dài của $w$ | @sec:wgrp-length |
| $C$, $\overline{C}$ | buồng cơ bản, và buồng cơ bản đóng | @sec:wgrp-chambers |
| $w_0$ | phần tử dài nhất của $W$ | @sec:wgrp-longest |
| $N$ | số các nghiệm dương | @sec:wgrp-longest |
| $m_{ij}$ | cấp của tích các phép phản xạ đơn $s_i$ và $s_j$ | @sec:wgrp-presentation |
| $c$ | tích của mọi phép phản xạ đơn theo thứ tự các số của chúng | @sec:wgrp-orders |
| $h_W$ | số Coxeter, tức là cấp của $c$ | @sec:wgrp-orders |
