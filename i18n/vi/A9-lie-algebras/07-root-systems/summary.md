---
title: "Tóm tắt"
source: content/A9-lie-algebras/07-root-systems/summary.md
source_hash: "d3cce3e3"
translator: agent
reviewed_by: ""
---

- Một hệ nghiệm là một tập hữu hạn $\Phi$ sinh ra $E$, không chứa $0$ và không chứa bội nào ngoài $\pm\alpha$. Các phép phản xạ $s_\alpha$ bảo toàn nó, và các số $\langle\beta, \alpha\rangle$ là số nguyên (@def:rsys-root-system). Các nghiệm của một đại số Lie nửa đơn lập thành một hệ nghiệm (@thm:rsys-from-lie), và các đối nghiệm cũng vậy (@prop:rsys-dual).
- Với $\beta \neq \pm\alpha$ tích $\langle\alpha, \beta\rangle\langle\beta, \alpha\rangle = 4\cos^2\theta$ là $0$, $1$, $2$ hoặc $3$. Điều này cho bảy góc, và với mọi góc trừ $90^\circ$ cho cả tỉ số của các độ dài (@prop:rsys-pairs).
- Nếu $\beta \neq \pm\alpha$ và $(\alpha, \beta) > 0$, thì $\alpha - \beta$ là một nghiệm (@cor:rsys-difference). Các dây nghiệm không có chỗ trống và có nhiều nhất bốn nghiệm (@prop:rsys-strings).
- Trong hạng $2$ có $A_1 \times A_1$, $A_2$, $B_2$ và $G_2$ (@thm:rsys-rank-two).
- Một vectơ chính quy cho một cơ sở nghiệm, và mọi cơ sở nghiệm có được theo cách này (@thm:rsys-base-exists). Các nghiệm đơn tạo góc tù hoặc góc vuông (@lem:rsys-obtuse).
- Các buồng Weyl và các cơ sở nghiệm tương ứng một-một với nhau (@prop:rsys-chambers-bases).
- Mọi nghiệm dương đạt được từ một nghiệm đơn bằng cách cộng các nghiệm đơn, với một nghiệm ở mỗi bước (@prop:rsys-add-simple).
- Mọi hệ nghiệm là hợp trực giao của các hệ bất khả quy theo một cách duy nhất (@prop:rsys-decomposition), và một cơ sở nghiệm cho thấy $\Phi$ có bất khả quy hay không (@prop:rsys-irreducible-base).
- Một đại số Lie nửa đơn là đơn khi và chỉ khi hệ nghiệm của nó bất khả quy (@thm:rsys-simple-irreducible).
- $A_n$, $B_n$, $C_n$ và $D_n$ có $n(n + 1)$, $2n^2$, $2n^2$ và $2n(n - 1)$ nghiệm (@prop:rsys-classical).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\langle v, \alpha \rangle$ | số $2(v, \alpha)/(\alpha, \alpha)$, tuyến tính theo $v$ | @sec:rsys-axioms |
| $s_\alpha$ | phép phản xạ qua siêu phẳng trực giao với $\alpha$ | @sec:rsys-axioms |
| $\Phi$ | một hệ nghiệm trong không gian euclid $E$ | @sec:rsys-axioms |
| $\alpha^\vee$ | đối nghiệm $2 \alpha/(\alpha, \alpha)$ của một nghiệm $\alpha$ | @sec:rsys-axioms |
| $\Phi^\vee$ | hệ nghiệm đối ngẫu, tập các đối nghiệm | @sec:rsys-axioms |
| $\Delta$ | một cơ sở nghiệm của một hệ nghiệm | @sec:rsys-bases |
| $\Phi^+$ | tập các nghiệm dương đối với một cơ sở nghiệm | @sec:rsys-bases |
| $\Phi^-$ | tập các nghiệm âm đối với một cơ sở nghiệm | @sec:rsys-bases |
| $P_\alpha$ | siêu phẳng trực giao với một nghiệm $\alpha$ | @sec:rsys-chambers |
| $C(\Delta)$ | buồng cơ bản của một cơ sở nghiệm | @sec:rsys-chambers |
| $\operatorname{ht}(\beta)$ | chiều cao của một nghiệm $\beta$, tổng các hệ số của nó | @sec:rsys-heights |
| $Q$ | dàn nghiệm | @sec:rsys-heights |
| $G_2$ | hệ nghiệm hạng 2 với 12 nghiệm | @sec:rsys-rank-two |
| $A_n$, $B_n$, $C_n$, $D_n$ | các hệ nghiệm cổ điển hạng $n$ | @sec:rsys-classical |
