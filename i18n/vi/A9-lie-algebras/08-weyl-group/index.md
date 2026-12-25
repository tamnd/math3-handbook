---
title: "Nhóm Weyl"
source: content/A9-lie-algebras/08-weyl-group/index.md
source_hash: "49fb9d6b"
translator: agent
reviewed_by: ""
---

Hệ nghiệm $A_2$ có ba gương, và chúng cắt mặt phẳng thành sáu buồng. Hãy bắt đầu ở buồng tô đậm của @fig:wgrp-opening và dùng các phép phản xạ qua ba gương lần lượt, bao nhiêu lần tùy ý. Bạn có thể đến những buồng nào, và bằng bao nhiêu cách? Bạn đến được cả sáu. Các tích của những phép phản xạ chỉ là sáu ánh xạ khác nhau của mặt phẳng, mỗi buồng một ánh xạ.

::: figure fig:wgrp-opening {fig=a9-wgrp-opening width=0.62}
Hình lục giác của các nghiệm của $A_2$ với ba gương, vẽ bằng nét đứt. Buồng tô đậm $C$ có nhãn $e$. Mọi buồng khác là $wC$ với một hoán vị $w$ của ba chữ cái, và $w$ này là nhãn của nó.
:::

Chương 7 đã tìm thấy rằng $B_2$ có $8$ buồng, $G_2$ có $12$ và $A_3$ có $24$. Trong chương này ta nghiên cứu nhóm mà các phép phản xạ của một hệ nghiệm sinh ra. Ta chứng minh rằng nó có một phần tử cho mỗi buồng. Ta tìm cấp của nó, một cách đo độ dài các phần tử của nó, và một danh sách hệ thức xác định nó.

## Mục tiêu

Sau chương này, bạn có thể:

- tính toán trong nhóm Weyl của một hệ nghiệm, và mô tả nó cho các kiểu $A_n$, $B_n$, $C_n$ và $D_n$;
- viết các phần tử thành tích của các phép phản xạ đơn, và tìm độ dài của một phần tử bằng cách đếm nghiệm;
- rút ngắn một từ không có độ dài nhỏ nhất;
- chứng minh rằng nhóm Weyl tác động tự do và bắc cầu trên các buồng;
- tìm điểm của một quỹ đạo trong buồng cơ bản đóng, và nhóm con ổn định của điểm này;
- tìm phần tử dài nhất, và quyết định nó có là $-1$ hay không;
- viết ra một phép trình bày của nhóm Weyl và chứng minh rằng đó là một phép trình bày;
- tính cấp của nhóm Weyl và số Coxeter, cả cho $F_4$, $E_6$, $E_7$ và $E_8$.

## Kiến thức cần có

Từ Chương 7 bạn cần các tiên đề của một [[root-system|hệ nghiệm]], các cơ sở nghiệm, các [[weyl-chamber|buồng Weyl]] và @prop:rsys-add-simple. Từ A3 bạn cần [[dihedral-group|nhóm nhị diện]] và hoán vị (các Chương 1 và 4), và [[group-action|tác động nhóm]] cùng với định lý quỹ đạo-nhóm con ổn định (Chương 6). Bạn cũng cần các hoán vị có dấu (Chương 7) và [[group-presentation|phép trình bày nhóm]] (Chương 11). Không có đại số Lie nào xuất hiện trong các chứng minh.

## Quy ước

$\Phi$ là một hệ nghiệm trong không gian euclid $E \neq 0$. Ta cố định một cơ sở nghiệm $\Delta = \{\alpha_1, \dots, \alpha_\ell\}$ với các nghiệm dương $\Phi^+$. Chữ $\ell$ là hạng, và $N = \lvert\Phi^+\rvert$. Buồng cơ bản là $C = C(\Delta)$. Như trong Chương 7, $\langle v, \alpha\rangle = 2(v, \alpha)/(\alpha, \alpha)$ tuyến tính theo $v$, và $\alpha_1$ là nghiệm đơn ngắn của $G_2$.

Các ánh xạ tác động từ bên trái. Vậy trong một tích $s_1s_2$ phép phản xạ $s_2$ tác động trước, và $s_1s_2v = s_1(s_2v)$. Ta nhân các hoán vị theo cùng cách đó. Ánh xạ đồng nhất là $e$, và $-1$ là ánh xạ $v \mapsto -v$.
