---
title: 'Phương trình $\bar\partial$ và các đánh giá $L^2$ của Hörmander'
source: content/N15-several-complex-variables/05-l2-estimates/index.md
source_hash: "02deb94e"
translator: agent
reviewed_by: ""
---

Ta tìm một hàm chỉnh hình có giá trị 1 tại một điểm và có chuẩn nhỏ. Một hàm cắt $\chi$ có các tính chất này, nhưng không phải là hàm chỉnh hình: sai số của hàm cắt là $\bar\partial \chi$. Nếu ta giải được $\bar\partial u = \bar\partial \chi$ với một hàm $u$ nhỏ và bằng 0 tại điểm đó, thì $\chi - u$ là hàm chỉnh hình và có giá trị 1 tại đó.

Vậy nhiệm vụ là giải $\bar\partial u = f$ với một cận. Bất đẳng thức của chương này là
$$ \int_\Omega \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le \frac1c \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda . $$ {#eq:dbar-goal}
Ở đây $\Omega$ là một tập mở giả lồi, $f$ là một dạng kiểu $(0, 1)$ thỏa mãn $\bar\partial f = 0$, và mọi trị riêng của dạng Levi của trọng $\varphi$ đều không nhỏ hơn $c > 0$. Hằng số không chứa kích thước, cũng không chứa hình dạng của $\Omega$. Ta được phép chọn $\varphi$. Một trọng có cực điểm tại một điểm buộc $u$ phải bằng 0 tại điểm đó. Trọng thứ ba trong @fig:dbar-weights có một cực điểm như vậy.

::: figure fig:dbar-weights {fig=n15-dbar-weights width=0.75}
Trọng $e^{-\varphi}$ dọc theo trục thực của mặt phẳng, với $\varphi = \lvert z \rvert^2$, với $\varphi = 2 \lvert z \rvert^2$ và với $\varphi = \lvert z \rvert^2 + \log \lvert z \rvert^2$. Trọng thứ ba dần đến vô cùng tại điểm 0.
:::

Chứng minh không cần nhân nào. Một bổ đề về các không gian Hilbert biến một bất đẳng thức cho toán tử liên hợp thành một nghiệm. Tích phân từng phần cho ta bất đẳng thức đó, và các đạo hàm cấp hai của $\varphi$ xuất hiện từ một hoán tử. Trong trường hợp nhiều biến, biên của $\Omega$ gây ra khó khăn, và các trọng tăng nhanh ở gần biên loại bỏ những khó khăn này.

## Mục tiêu

Sau chương này bạn có thể:

- tìm toán tử liên hợp của một toán tử đóng, và giải thích vì sao một bất đẳng thức cho toán tử liên hợp cho ta một nghiệm;
- tính nghiệm có chuẩn nhỏ nhất của $\bar\partial u = f$ trên mặt phẳng, trên đĩa và trên hình cầu;
- dẫn ra đồng nhất thức cơ bản, và giải thích ba trọng trong chứng minh của Hörmander;
- dùng định lý Hörmander với một trọng do bạn chọn, kể cả đối với các dạng bậc cao hơn và đối với các trọng có cực điểm;
- buộc một nghiệm bằng 0 tại một điểm, và xây dựng các hàm chỉnh hình bằng cách này.

## Kiến thức cần có

Từ Chương 1 ta dùng @prop:hsev-dbar, @prop:hsev-mean, @eq:hsev-mean và @eq:hsev-l2-mean. Từ Chương 2 ta dùng:

- biến đổi Cauchy @eq:hart-transform và phương trình trên một đa đĩa, @cor:hart-polydisc;
- trong các ví dụ, @prop:hart-punctured và @thm:hart-extension.

Từ Chương 4 ta dùng @prop:plsh-levi-form, @prop:plsh-operations, @prop:plsh-calculus, @ex:plsh-standard và trên hết là @thm:plsh-exhaustion.

N7 cho ta các kết quả sau:

- về không gian Hilbert: @thm:hilb-decomposition, @prop:hilb-perp-perp, @thm:hilb-riesz-frechet và @def:omap-closed-operator;
- về giới hạn yếu: @prop:wtop-sequential và @cor:wtop-lower-semicontinuous;
- về phân bố: @def:lcvx-derivative, @prop:lcvx-function-determined, @prop:lcvx-solve và @thm:lcvx-mollifier-density.

Từ N6 ta dùng @thm:mct-monotone, @thm:mct-fatou, @thm:mct-dominated, @thm:lsp-riesz-fischer, @prop:lsp-mollify, @thm:cvar-polar và định lý Fubini. G4 cho ta @lem:pou-compact-exhaustion và @prop:pou-cutoff, và N5 cho ta @thm:laur-riemann-removable cho một bài tập.

Tích trong $(g, f)$ của hai hàm là tuyến tính theo $f$. Như trước, $\Delta$ là đĩa đơn vị, $B_n$ là hình cầu đơn vị và $\lambda$ là độ đo Lebesgue. Chương trình nằm ở `examples/N15/dbar/`.
