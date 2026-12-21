---
title: "Lý thuyết Mackey"
source: content/A8-representations-of-finite-groups/06-mackey-theory/index.md
source_hash: "156ece0c"
translator: agent
reviewed_by: ""
---

Chương 5 đã cảm sinh đặc trưng $\varepsilon$ của $H = \{1, (1\ 2)\}$ lên $S_3$ và tìm được $\operatorname{Ind}\varepsilon = \operatorname{sgn} + \chi$, một đặc trưng khả quy. Chương đó cũng cảm sinh một đặc trưng của $C_3$ và tìm được đặc trưng bất khả quy $\chi$. Điều gì phân định hai trường hợp này? Hãy xếp sáu phần tử của $S_3$ theo các tập $HgH$. Tập $H$ có $2$ phần tử, và tập $H(1\ 3)H$ chứa $4$ phần tử còn lại (@fig:mck-opening). Mỗi tập như vậy cho một số hạng trong chuẩn của một đặc trưng cảm sinh, và tập $H$ luôn cho $\langle \psi, \psi \rangle$. Chuẩn bằng $1$ chỉ khi các số hạng còn lại bằng $0$.

::: figure fig:mck-opening {fig=a8-mck-opening width=0.95}
Sáu phần tử của $S_3$ trong một lưới, mỗi hàng ứng với một lớp kề trái $gH$ và mỗi cột ứng với một lớp kề phải $Hg$ của $H = \{1, (1\ 2)\}$. Lớp kép $H$ là ô được tô màu có cỡ $2$, và lớp kép $H(1\ 3)H$ chứa $4$ phần tử còn lại. Khác với các lớp kề, hai lớp kép có cỡ khác nhau.
:::

Chương này tính thu hẹp của một biểu diễn cảm sinh về một nhóm con thứ hai. Câu trả lời của Mackey là một tổng chạy trên các lớp kép $KsH$, và nó cho một phép thử để một biểu diễn cảm sinh là bất khả quy. Khi nhóm con là chuẩn tắc, định lý của Clifford mô tả thu hẹp của một biểu diễn bất khả quy, và nhóm quán tính của một đặc trưng đưa việc nghiên cứu $G$ về một nhóm nhỏ hơn. Với một tích nửa trực tiếp có một nhóm con chuẩn tắc abel, điều này cho mọi đặc trưng bất khả quy: đó là phương pháp nhóm nhỏ. Các mục cuối tìm mọi đặc trưng bất khả quy của $\mathrm{GL}_2$ trên một trường hữu hạn cùng bậc của chúng, như A4, Mục 10.8 đã hứa. Một gói Go tìm các lớp kép và các bậc với các số nguyên tố nhỏ.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các lớp kép của hai nhóm con và đếm số phần tử của chúng;
- phát biểu và chứng minh công thức Mackey cho đặc trưng và cho môđun;
- kiểm tra một biểu diễn cảm sinh có bất khả quy hay không bằng tiêu chuẩn Mackey;
- dùng định lý Clifford và nhóm quán tính để thu hẹp một biểu diễn về một nhóm con chuẩn tắc;
- liệt kê các đặc trưng bất khả quy của một tích nửa trực tiếp có một nhóm con chuẩn tắc abel;
- tìm các đặc trưng bất khả quy của $\mathrm{GL}_2$ trên một trường hữu hạn cùng bậc của chúng.

## Kiến thức cần có

Từ Chương 3, bạn cần các đặc trưng và tích trong của chúng (@def:chor-character, @def:chor-inner-product), và các hệ thức trực giao (@thm:chor-orthogonality). Bạn cũng cần phép thử $\langle \chi, \chi \rangle = 1$ (@thm:chor-irreducibility), số các đặc trưng bất khả quy (@thm:chor-basis), và tổng các bình phương của các bậc (@cor:chor-sum-squares). Từ Chương 4, bạn cần phép nâng từ một nhóm thương (@prop:ctab-lift) và các hạt nhân (@def:ctab-kernel). Từ Chương 5, bạn cần các đặc trưng cảm sinh (@thm:indr-induced-character), luật thuận nghịch Frobenius (@thm:indr-frobenius-reciprocity), công thức tích (@prop:indr-push-pull) và các tác động bắc cầu kép (@thm:indr-doubly-transitive). Từ A3, bạn cần [[coset|các lớp kề]], định lý quỹ đạo và nhóm con ổn định (@thm:act-orbit-stabilizer) và [[semidirect-product|các tích nửa trực tiếp]] (@def:sdp-semidirect). Từ A4, bạn cần các lớp của $\mathrm{GL}_2$ trên một trường hữu hạn (@prop:canf-classes-gl2), và từ A6, bạn cần [[induced-module|môđun cảm sinh]] (@def:hadj-induced-module).
