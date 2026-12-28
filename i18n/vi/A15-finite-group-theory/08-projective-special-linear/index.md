---
title: "Các nhóm tuyến tính đặc biệt xạ ảnh"
source: content/A15-finite-group-theory/08-projective-special-linear/index.md
source_hash: "e627f8d5"
translator: agent
reviewed_by: ""
---

Mặt phẳng Fano có bảy điểm và bảy đường thẳng, với ba điểm trên mỗi đường thẳng và đúng một đường thẳng đi qua mỗi cặp hai điểm. Hãy hoán vị các điểm của nó sao cho mỗi đường thẳng đi tới một đường thẳng. Có 168 cách làm như vậy. Bây giờ lấy tám điểm $0, 1, \dots, 6, \infty$ và các ánh xạ $x \mapsto (ax + b)/(cx + d)$ modulo 7, trong đó $ad - bc$ là một bình phương khác 0. Cũng có 168 ánh xạ như thế. @fig:pslq-opening cho thấy cả hai tập điểm.

::: figure fig:pslq-opening {fig=a15-pslq-opening width=0.95}
Hai nhóm có 168 phần tử. Bên trái: mặt phẳng Fano với bảy vectơ khác không của $\mathbb{F}_2^3$. Bảy đường thẳng của nó là sáu đoạn thẳng và đường tròn. Bên phải: tám điểm của đường thẳng xạ ảnh trên $\mathbb{F}_7$. Các mũi tên nét liền biểu diễn $x \mapsto x + 1$, và các đoạn nét đứt biểu diễn $x \mapsto -1/x$.
:::

Nhóm thứ nhất gồm các ma trận $3 \times 3$ trên một trường có hai phần tử, còn nhóm thứ hai đến từ các ma trận $2 \times 2$ trên một trường có bảy phần tử. Vậy mà chúng đẳng cấu, và không có nhóm đơn nào khác có 168 phần tử. Cả hai thuộc họ $\mathrm{PSL}_n(q)$. Sau các nhóm cyclic cấp nguyên tố và các nhóm thay phiên, đây là họ thứ ba của các nhóm đơn hữu hạn trong cuốn sách này. Nhiều họ khác được dựng theo cách tương tự.

Mục 8.1 so sánh hai nhóm. Mục 8.2 định nghĩa các nhóm và tính cấp của chúng. Mục 8.3 tìm các phần tử sinh đơn giản, là các phép co dịch, và Mục 8.4 suy ra từ một bổ đề của Iwasawa rằng các nhóm này là nhóm đơn. Mục 8.5 dùng các dây chuyền không gian con để mô tả các $p$-nhóm con Sylow và để cắt nhóm thành các ô. Mục 8.6 so sánh các nhóm nhỏ. Mục 8.7 nghiên cứu các nhóm con khi $n = 2$ và chứng minh một định lý của Galois. Mục 8.8 tìm các tự đẳng cấu khi $n = 2$, và Mục 8.9 tính toán với các ma trận dưới dạng hoán vị.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính cấp của $\mathrm{SL}_n(q)$ và $\mathrm{PSL}_n(q)$, và viết một ma trận có định thức 1 thành một tích các phép co dịch;
- chứng minh bằng bổ đề Iwasawa rằng một nhóm là nhóm đơn;
- tìm ô $BwB$ của một ma trận và số phần tử của ô ấy;
- nhận ra các nhóm $\mathrm{PSL}_n(q)$ nhỏ đẳng cấu với những nhóm thay phiên nào, và nhận ra một nhóm đơn cấp 168;
- phân loại các phần tử của $\mathrm{PSL}_2(q)$ theo các điểm bất động của chúng, và dùng cách phân loại này để nghiên cứu các nhóm con;
- mô tả mọi tự đẳng cấu của $\mathrm{PSL}_2(q)$.

## Kiến thức cần có

Từ A3, bạn cần các tác động lên lớp kề (@prop:act-coset-action), các định lý Sylow (@thm:syl-second, @thm:syl-third), cấp của $\mathrm{GL}_n(p)$ (@prop:syl-gl-order), và các nhóm giải được (@thm:solv-sn, @thm:solv-closure). Bạn cũng cần các nhóm thay phiên đơn (@thm:alt-an-simple) và thuật toán Schreier-Sims (@alg:alt-schreier-sims). Từ A8, bạn cần phép đếm một lớp kép (@prop:mck-double-coset-size) và trường hợp $n = 2$ của phân tích Bruhat (@prop:mck-bruhat). Từ A4, Mục 8.2 dùng đặc số của một trường (@thm:idom-characteristic), ánh xạ $x \mapsto x^p$ (@prop:idom-frobenius-hom) và các đa thức bất khả quy trên $\mathbb{F}_p$ (@cor:irrt-exists). Theo A3, một nhóm hữu hạn gồm các phần tử khả nghịch của một trường là nhóm cyclic (@prop:fab-field-cyclic).

Từ Chương 1, bạn cần các tác động nguyên thủy và 2-bắc cầu (@lem:prim-transitive, @thm:prim-normal-transitive, @prop:prim-two-transitive) và nhóm $\mathrm{PGL}_2(q)$ cùng tác động @eq:prim-fractional của nó (@prop:prim-pgl2). Từ Chương 4, bạn cần định lý Burnside về phần bù chuẩn tắc (@thm:tnsf-burnside) và các nhóm đơn cấp nhỏ (@thm:tnsf-below-168, @eq:tnsf-survivors, @prop:tnsf-a5-cover). Mục 8.8 so sánh các kết quả với Mục 7.7 về $S_n$ và $A_6$ (@thm:gfit-aut-symmetric, @thm:gfit-s6, @ex:gfit-a6).
