---
title: "Định lý Easton về hàm continuum"
source: content/F9-forcing/08-easton/index.md
source_hash: "3a09fd84"
translator: agent
reviewed_by: ""
---

Trong Chương 6 ta đã làm cho $2^{\aleph_0}$ lớn. Trong Chương 7 ta đã giữ $2^{\aleph_0} = \aleph_1$ và làm cho $2^{\aleph_1}$ lớn. Nhưng một mô hình có vô hạn bản số, và ta muốn điều khiển tất cả các bản số đó. Các đẳng thức $2^{\aleph_0} = \aleph_3$, $2^{\aleph_1} = \aleph_5$ và $2^{\aleph_2} = \aleph_{\omega + 1}$ có thể đúng cùng một lúc không? Những kế hoạch nào cho các giá trị của $2^\kappa$ là có thể thực hiện được?

ZFC chứng minh hai luật. Các giá trị không giảm, và độ đồng cuối của $2^\kappa$ lớn hơn $\kappa$. Trong luận án của mình, William Easton đã chứng minh rằng đối với các bản số chính quy $\kappa$, đó là những luật duy nhất. Mỗi kế hoạch tuân theo cả hai luật đều đúng trong một mô hình nào đó. Đối với các bản số kỳ dị, câu trả lời lại khác, và ZFC chứng minh được nhiều hơn hẳn về các bản số này.

@fig:east-opening cho thấy các giá trị đầu tiên trong ba mô hình.

::: figure fig:east-opening {fig=f9-east-opening width=0.92}
Giá trị của $2^{\aleph_n}$ với $n \le 5$ trong ba mô hình. Các chấm tròn và nét liền: GCH. Các hình vuông và nét đứt: $2^{\aleph_0} = \aleph_3$ và $2^{\aleph_1} = \aleph_5$. Các hình tam giác và nét chấm: $2^{\aleph_n} = \aleph_{\omega + 1}$ với mỗi $n \le 5$. Hàng của $\aleph_{\omega + 1}$ nằm phía trên một khoảng trống.
:::

Mục 8.1 phát biểu hai luật. Mục 8.2 thay đổi giá trị tại một bản số chính quy. Mục 8.3 thay đổi hai giá trị trong hai bước, và thứ tự sai phá hủy các bản số. Mục 8.4 chứng minh bổ đề làm cho thứ tự trở nên vô hại. Mục 8.5 và Mục 8.6 xây dựng một poset cho cả một kế hoạch và chứng minh định lý Easton. Mục 8.7 là một phác thảo cho trường hợp một lớp thực sự các bản số. Mục 8.8 nghiên cứu các bản số kỳ dị và định lý Silver. Trong Mục 8.9, một chương trình tính $\aleph_\alpha^{\aleph_\beta}$ trong các mô hình của chương này.

## Mục tiêu

Sau chương này bạn có thể:

- kiểm tra một kế hoạch cho hàm continuum bằng hai luật;
- tìm mọi giá trị của $2^\mu$ sau khi cưỡng bức với $\operatorname{Fn}(\lambda \times \kappa, 2, \kappa)$ trên một mô hình của GCH;
- nói những bản số nào bị mất nếu ta cưỡng bức theo thứ tự sai;
- chứng minh bổ đề Easton, và dùng bổ đề này để tìm các tập con mới trong một phần nhỏ của một tích;
- xây dựng tích Easton cho một kế hoạch cho trước, và cắt tích này tại một bản số chính quy;
- tính $2^\kappa$ với một bản số kỳ dị $\kappa$ trong các mô hình này;
- chứng minh định lý Silver bằng các hàm hầu rời nhau và bổ đề Fodor.

## Kiến thức cần có

Bạn cần các Chương 4 đến 7. Từ Chương 5, ta dùng định lý forcing (@thm:fnam-truth, @thm:fnam-definability), các tên đẹp (@def:fnam-nice-name) và định lý về tính phi mâu thuẫn (@thm:fnam-consistency). Từ Chương 7, ta dùng điều kiện $\theta$-xích (@def:pcar-cc), các poset đóng (@def:pcar-closed), định lý về các tập con mới của một bản số (@thm:pcar-add-subsets) và định lý về tích (@thm:pcar-product). Từ F3, ta dùng độ đồng cuối (@def:cof-cofinality), hệ quả của định lý König (@cor:cof-cof-power), các lũy thừa khi có GCH (@prop:cof-gch-powers), các tập dừng (@def:club-stationary) và bổ đề Fodor (@thm:club-fodor).
