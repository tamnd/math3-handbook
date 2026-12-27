---
title: "Hàm chỉnh hình nhiều biến và công thức Cauchy trên đa đĩa"
source: content/N15-several-complex-variables/01-holomorphic-functions/index.md
source_hash: "bb77c9c3"
translator: agent
reviewed_by: ""
---

Xét hàm thực $\frac{xy}{x^2 + y^2}$ trên mặt phẳng, và cho hàm này giá trị 0 tại gốc tọa độ. Cố định $y$ và thay đổi $x$: bạn thấy một hàm trơn theo $x$. Cố định $x$ và thay đổi $y$: bạn thấy một hàm trơn theo $y$. Bây giờ hãy đi đến gốc tọa độ dọc theo đường thẳng $y = x$. Hàm có giá trị $\frac12$ trên suốt đường đi, rồi nhảy xuống 0.

@fig:hsev-real cho thấy bước nhảy từ đâu mà có. Hàm này là hằng trên mỗi nửa đường thẳng xuất phát từ gốc tọa độ, và trên các nửa đường thẳng khác nhau nó có thể có các giá trị khác nhau. Vậy một hàm của hai biến thực có thể trơn theo từng biến mà thậm chí không liên tục.

::: figure fig:hsev-real {fig=n15-hsev-real width=0.8}
Các đường mức của $\frac{xy}{x^2 + y^2}$ là các nửa đường thẳng có đầu mút ở gốc tọa độ. Các số ở rìa hình là các giá trị của hàm trên những nửa đường thẳng đó. Trên hai trục, giá trị là 0. Giá trị tại gốc tọa độ cũng là 0, nhưng mỗi số từ $-\frac12$ đến $\frac12$ đều là giá trị của hàm tại những điểm gần gốc tọa độ bao nhiêu tùy ý.
:::

Bây giờ lấy một hàm $f(z, w)$ của hai biến phức. Giả sử $f$ chỉnh hình theo $z$ với mỗi $w$ cố định, và chỉnh hình theo $w$ với mỗi $z$ cố định. Liệu $f$ có thể có một bước nhảy như vậy không? Chương này chứng minh rằng không thể, nếu $f$ bị chặn ở gần mỗi điểm. Trường hợp tổng quát phải đợi đến Mục 4.3.

Công cụ là công thức Cauchy. Với hai biến, ta dùng công thức này hai lần. Khi đó các giá trị trên tích của hai đường tròn cho ta các giá trị trên tích của hai đĩa. Tích của hai đường tròn này là một phần nhỏ của biên: nó có số chiều 2, còn toàn bộ biên có số chiều 3. Từ công thức này, ta có chuỗi lũy thừa, các ước lượng và các giới hạn, gần giống như với một biến.

Nhưng các không điểm không còn cô lập: các không điểm của $zw$ lấp đầy hai đường thẳng phức. Phương trình $\bar\partial u = f$ có nhiều phương trình hơn số hàm chưa biết. Và mục cuối chứng minh rằng hình cầu và tích của hai đĩa là khác nhau: không có phép đổi biến chỉnh hình nào biến miền này thành miền kia.

## Mục tiêu

Sau chương này bạn có thể:

- nói hàm chỉnh hình $n$ biến là gì theo bốn cách, và từ mỗi cách suy ra các cách còn lại;
- viết một hàm chỉnh hình trên một đa đĩa dưới dạng một tích phân trên một hình xuyến, và tính tích phân này trên một lưới;
- tìm chuỗi lũy thừa của một hàm và các đa đĩa mà trên đó chuỗi hội tụ;
- quyết định những định lý nào của trường hợp một biến còn đúng trong $\mathbb{C}^n$;
- dùng định lý hàm ngược và định lý hàm ẩn cho các ánh xạ chỉnh hình;
- tách một dạng vi phân thành các kiểu của nó, và kiểm tra điều kiện đối với phương trình $\bar\partial u = f$;
- viết ra các tự đẳng cấu của hình cầu, và chứng minh rằng hình cầu và đa đĩa không song chỉnh hình với nhau.

## Kiến thức cần có

N5 trình bày lý thuyết cho trường hợp một biến:

- đạo hàm: @def:hol-complex-differentiable, @prop:hol-rules, @def:hol-wirtinger;
- các định lý Cauchy: @thm:cint-cauchy-disc, @thm:cif-integral-formula, @prop:cif-mean-value, @def:cif-locally-uniform, @thm:cif-weierstrass, @prop:cif-trapezoid-error;
- không điểm và giá trị: @thm:cif-identity, @thm:cif-maximum-modulus, @thm:argp-hurwitz, @thm:argp-open-mapping;
- ánh xạ: @thm:conf-schwarz-lemma, @thm:conf-disc-automorphisms, @prop:argp-univalent-derivative.

Từ N2 ta dùng @def:multi-index, @thm:c1-implies-differentiable, @thm:chain-rule-rn, @thm:inverse-function, @thm:volume-ball và các dạng trên các tập mở với @prop:df-wedge-rules, @prop:df-d-product, @thm:d-squared-zero, @thm:pullback-commutes-d. Từ N3 ta dùng @thm:mcont-heine-cantor, @prop:nsp-derivative-limit, @thm:asc-arzela-ascoli, @cor:mcont-nearest-point. Từ N6 ta dùng @thm:fub-tonelli, @thm:fub-fubini, @prop:cvar-rotation, @thm:cvar-change-of-variables, @thm:cvar-polar, @thm:lsp-holder và @thm:mct-parameter-derivative.

Một mục cần đến các không gian Fréchet của N7, @def:lcvx-frechet. Các đa tạp con của $\mathbb{R}^m$ được lấy từ G4, @def:sie-slice-chart. Từ A2 ta dùng @lem:inv-block-det, @thm:cip-cauchy-schwarz và @thm:cip-unitary-equivalent.

Một *miền* là một tập mở, liên thông và khác rỗng. Chữ $n$ là số các biến phức, và $n \ge 1$ nếu không nói gì khác. Với $n = 2$, ta viết các tọa độ là $(z, w)$. “Trơn” có nghĩa là thuộc lớp $C^\infty$. Các chương trình nằm ở `examples/N15/torus/`.
