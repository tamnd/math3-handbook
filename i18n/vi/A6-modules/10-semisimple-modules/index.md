---
title: Môđun đơn và môđun nửa đơn
source: content/A6-modules/10-semisimple-modules/index.md
source_hash: "33415dc7"
translator: agent
reviewed_by: ""
---

Đại số nhóm $\mathbb{Q}[C_6]$ của nhóm cyclic cấp $6$ là một vành có số chiều $6$ trên $\mathbb{Q}$. Nó tách thành tích của bốn trường, $\mathbb{Q} \times \mathbb{Q} \times \mathbb{Q}(\omega) \times \mathbb{Q}(\omega)$, có số chiều $1$, $1$, $2$ và $2$ (@fig:ssm-opening). Mỗi nhân tử là một môđun không có môđun con nào ngoài $0$ và chính nó, và vành là tổng trực tiếp của chúng. Chương này nghiên cứu các môđun như vậy, tức là các môđun đơn, và các môđun là tổng trực tiếp của chúng, tức là các môđun nửa đơn. Bổ đề Schur kiểm soát các ánh xạ giữa chúng, và kết quả mô tả mọi môđun trên các vành như $\mathbb{Q}[C_6]$. Cùng các ý tưởng đó quyết định khi nào một ma trận có một phần bù bất biến cho mỗi không gian con bất biến.

::: figure fig:ssm-opening {fig=a6-ssm-opening width=0.9}
Vành $\mathbb{Q}[C_6] \cong \mathbb{Q}[x]/(x^6 - 1)$ được vẽ thành một thanh $6$ chiều, được các nhân tử của $x^6 - 1 = \Phi_1 \Phi_2 \Phi_3 \Phi_6$ tách thành bốn hạng tử đơn có số chiều $1$, $1$, $2$ và $2$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các môđun đơn trên $\mathbb{Z}$, $k[x]$ và $M_n(D)$, và dùng bổ đề Schur cho các ánh xạ giữa chúng;
- xác định một môđun có nửa đơn hay không, theo mỗi dạng trong ba dạng tương đương của tính nửa đơn;
- xác định một ma trận có cho một môđun nửa đơn hay không từ đa thức tối tiểu của nó;
- tách đại số nhóm của một nhóm cyclic thành các hạng tử đơn, và thấy vì sao điều này không còn đúng khi đặc số chia hết cấp của nhóm;
- tìm các thành phần đẳng hình, vành tự đồng cấu và đế của một môđun;
- nhận ra các vành nửa đơn, và dùng sự kiện mọi môđun trên chúng đều nửa đơn và xạ ảnh.

## Kiến thức cần có

Bạn cần [[zorns-lemma|bổ đề Zorn]] (@thm:fld-zorn) và các định lý đẳng cấu cho môđun (@thm:modh-isomorphism-theorems). Bạn cũng cần [[module-of-operator|môđun của một toán tử]] cùng các ước sơ cấp của nó (@def:canf-module-of-operator, @thm:snf-elementary), [[group-algebra|đại số nhóm]] (@def:lmod-group-algebra), [[endomorphism-ring|vành tự đồng cấu]] (@thm:lmod-end-of-r) và [[projective-module|môđun xạ ảnh]] (@thm:proj-equivalent). Chương 9 cho [[composition-series|dãy hợp thành]] (@thm:flen-jordan-holder), và A4 cho định lý phần dư Trung Hoa (@thm:rcrt-crt). Các [[semisimple-operator|toán tử nửa đơn]] của A2 (@def:minp-semisimple) là lý do để có @sec:ssm-operators.
