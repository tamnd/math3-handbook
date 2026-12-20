---
title: Vành Artin và định lý Artin-Wedderburn
source: content/A6-modules/11-artin-wedderburn/index.md
source_hash: "799ff144"
translator: agent
reviewed_by: ""
---

Đại số nhóm $\mathbb{C}[S_3]$ có số chiều $6$. Mỗi phần tử $x$ tác động lên $\mathbb{C}[S_3]$ bằng phép nhân trái, và trong một cơ sở tốt, ma trận của tác động này tách thành các khối cỡ $1$, $1$, $2$ và $2$ (@fig:artw-opening). Hai khối cỡ $2$ bằng nhau. Vậy $x$ được xác định khi bạn biết hai số và một ma trận $2 \times 2$, và $\mathbb{C}[S_3] \cong \mathbb{C} \times \mathbb{C} \times M_2(\mathbb{C})$. Các số chiều cộng lại thành $6 = 1^2 + 1^2 + 2^2$. Chương này chứng minh rằng mọi vành nửa đơn đều có dạng này: nó là một tích hữu hạn các vành ma trận trên các vành chia. Đây là định lý Artin-Wedderburn. Định lý này làm cho các vành nửa đơn của Chương 10 cụ thể như các ma trận.

::: figure fig:artw-opening {fig=a6-artw-opening width=0.9}
Ma trận của phép nhân trái với $x \in \mathbb{C}[S_3]$ trong một cơ sở thích hợp với ba lũy đẳng tâm. Các khối là $\varepsilon(x)$, $\operatorname{sgn}(x)$ và hai bản sao của ma trận $2 \times 2$ là $\rho(x)$. Mọi phần tử khác đều bằng $0$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các iđêan trái và các iđêan hai phía của một vành ma trận, và xác định một vành có đơn hay không;
- chứng minh theo hai cách rằng một vành đơn Artin trái là một vành ma trận trên một vành chia;
- viết một vành nửa đơn thành tích của các vành ma trận, và đọc ra các môđun đơn của nó;
- xác định một vành Artin trái có nửa đơn hay không từ các iđêan trái lũy linh của nó;
- tách $\mathbb{Q}[C_n]$, $\mathbb{R}[C_n]$, $\mathbb{C}[S_3]$ và $\mathbb{R}[Q_8]$ bằng tay, và dùng $|G| = \sum n_i^2$;
- viết một vành nửa đơn giao hoán, chẳng hạn $k[x]/(f)$, thành tích của các trường.

## Kiến thức cần có

Bạn cần các môđun nửa đơn và vành nửa đơn của Chương 10: [[simple-module|các môđun đơn]] và bổ đề Schur (@def:ssm-simple-module, @thm:ssm-schur), các tự đồng cấu của một môđun nửa đơn (@thm:ssm-end-isotypic) và [[semisimple-ring|các vành nửa đơn]] (@def:ssm-semisimple-ring, @cor:ssm-ring-finite). Bạn cũng cần [[artinian-module|các môđun Artin]] và vành Artin (@def:flen-artinian-module, @def:flen-left-artinian) của Chương 9, và [[opposite-ring|vành đối]] cùng @thm:lmod-end-of-r của Chương 1. Các ví dụ dùng [[group-algebra|các đại số nhóm]] (@def:lmod-group-algebra), [[weyl-algebra|đại số Weyl]] (@def:lmod-weyl-algebra), [[quaternion-group|nhóm quaternion]] (@def:cos-quaternion), [[conjugacy-class|các lớp liên hợp]] (@def:act-conjugacy-class) và định lý phần dư Trung Hoa (@thm:rcrt-crt).
