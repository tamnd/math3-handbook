---
title: "Kiểu, tính bão hòa và mô hình thuần nhất"
source: content/F8-model-theory/07-types-saturation/index.md
source_hash: "3377fbb7"
translator: agent
reviewed_by: ""
---

Số $\sqrt{2}$ nằm ở đâu trên đường thẳng hữu tỉ? Đó không phải là một số hữu tỉ, nhưng các số hữu tỉ biết số ấy phải ở đâu. Số ấy nằm trên mỗi số hữu tỉ $q$ thỏa mãn $q^2 < 2$ và nằm dưới mỗi số hữu tỉ dương $r$ thỏa mãn $r^2 > 2$. Mỗi phần hữu hạn của mô tả này đúng với một số hữu tỉ nào đó, và không số hữu tỉ nào thỏa mãn toàn bộ mô tả. @fig:mtyp-opening cho thấy mô tả này như một dãy các khoảng khép dần về khoảng trống.

::: figure fig:mtyp-opening {fig=f8-mtyp-opening width=0.82}
Đường thẳng hữu tỉ ở gần $\sqrt{2}$. Mỗi dấu ngoặc là một điều kiện $q < x < r$ với hai đầu hữu tỉ, và mỗi tập hữu hạn các điều kiện có các nghiệm hữu tỉ. Tất cả các điều kiện cùng nhau chỉ để lại khoảng trống tại $\sqrt{2}$. Hình vẽ cho thấy sáu dấu ngoặc và bỏ qua những dấu ngoặc khác.
:::

Một tập công thức loại này là một *kiểu*. Một kiểu mô tả một phần tử có thể có mặt trong một cấu trúc hoặc không. Đường thẳng thực lấp khoảng trống này, và một mở rộng sơ cấp nào đó của thứ tự các số hữu tỉ cũng lấp khoảng trống ấy. Trường số thực để ngỏ những khoảng trống khác, chẳng hạn vị trí của một phần tử lớn hơn mọi số nguyên.

Chương này nghiên cứu các kiểu của một cấu trúc và những cấu trúc lấp được mọi khoảng trống có cỡ cho trước của mình. Đó là các mô hình *bão hòa*. Các mô hình này đủ lớn để chứa mỗi mô hình nhỏ của lý thuyết của chúng, và đủ đối xứng để mỗi ánh xạ sơ cấp bộ phận nhỏ mở rộng được thành một tự đẳng cấu. Các chương sau làm việc bên trong một mô hình như vậy.

Mục 7.1 xét các khoảng trống của đường thẳng hữu tỉ và của trường số thực. Mục 7.2 định nghĩa các kiểu và chỉ ra rằng mỗi kiểu được thực hiện trong một mở rộng sơ cấp. Mục 7.3 biến tập các kiểu thành một không gian compact, và Mục 7.4 dùng không gian này để tách các kiểu bằng công thức. Mục 7.5 định nghĩa các mô hình bão hòa và dựng chúng. Mục 7.6 so sánh các mô hình bão hòa, thuần nhất và phổ dụng. Mục 7.7 dựng mô hình lớn mà các chương sau sử dụng. Mục 7.8 xác định những trường đóng đại số nào và những thứ tự thực nào là bão hòa. Mục 7.9 biến tính bão hòa thành một tiêu chuẩn khử lượng từ và áp dụng tiêu chuẩn này cho thứ tự của các số nguyên.

## Mục tiêu

Sau chương này bạn có thể:

1. mô tả mọi kiểu trên một tập trong một thứ tự trù mật, trong một trường đóng đại số và trong trường số thực;
2. chứng minh rằng một kiểu được thực hiện trong một mở rộng sơ cấp, và làm việc với không gian các kiểu;
3. chứng minh rằng một công thức tương đương với một công thức có dạng cho trước bằng cách tách các kiểu;
4. dựng các mô hình bão hòa dưới một giả thiết về các bản số, và chứng minh rằng các mô hình ấy là duy nhất;
5. chuyển qua lại giữa các mô hình bão hòa, thuần nhất và phổ dụng;
6. làm việc bên trong một mô hình lớn, và tính các bao đóng bằng các tự đẳng cấu;
7. chứng minh tính chất khử lượng từ bằng phép tiến lùi giữa các mô hình bão hòa.

## Kiến thức cần có

Từ F2, bạn cần định lý compact (@thm:lsk-compactness), tính chất [[quantifier-elimination|khử lượng từ]] của các thứ tự trù mật (@thm:dfn-dlo-qe) và định lý Cantor về các thứ tự trù mật đếm được (@thm:dfn-cantor). Mục 7.3 dùng định lý Stone (@thm:bool-stone). Từ F3, bạn cần các bản số kế tiếp (@thm:cof-successor-regular), các quy tắc về lũy thừa của bản số (@prop:crd-power-laws) và đệ quy siêu hạn (@thm:tfr-recursion). Từ Chương 1, bạn cần các sơ đồ (@prop:mstr-diagram), các [[partial-elementary-map|ánh xạ sơ cấp bộ phận]] và việc mở rộng chúng (@thm:mstr-extend-map), các [[elementary-chain|xích sơ cấp]] (@thm:mstr-elementary-chain), các cấu trúc con sơ cấp nhỏ (@thm:mstr-downward) và [[definable-closure|bao đóng định nghĩa được]] (@def:mstr-closure). Mục 7.8 dùng Chương 5 (@thm:acfm-elimination) và Chương 6 (@thm:rcfm-tarski, @cor:rcfm-line). Mục 7.4 và 7.9 dùng Chương 4 (@thm:qelm-separation, @ex:qelm-empty).
