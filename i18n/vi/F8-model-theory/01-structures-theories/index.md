---
title: "Cấu trúc, lý thuyết và ánh xạ sơ cấp"
source: content/F8-model-theory/01-structures-theories/index.md
source_hash: "3ad879b5"
translator: agent
reviewed_by: ""
---

Các số nguyên chẵn cùng với thứ tự của chúng trông giống như các số nguyên cùng với thứ tự của chúng. Nếu ta chia mỗi số chẵn cho 2, thứ tự thứ nhất biến thành thứ tự thứ hai. Vậy hai thứ tự này thỏa mãn cùng các câu. Nhưng hãy đặt các số chẵn trở lại giữa mọi số nguyên, như trong @fig:mstr-opening. Hai số 0 và 2 kề nhau ở hàng trên, còn ở hàng dưới có điểm 1 nằm giữa chúng.

::: figure fig:mstr-opening {fig=f8-mstr-opening width=0.95}
Thứ tự của các số nguyên chẵn nằm phía trên thứ tự của mọi số nguyên, trong đoạn từ $-4$ đến $6$. Các đường đứt nét nối mỗi số chẵn với chính nó. Ở hàng trên không có điểm nào nằm giữa 0 và 2, còn ở hàng dưới có điểm 1. Cả hai hàng kéo dài mãi về hai phía.
:::

Vậy phép bao hàm từ các số nguyên chẵn vào các số nguyên không giữ nguyên chân trị của mọi công thức về các điểm của nó. Hai cấu trúc có thể thỏa mãn cùng các câu, và cấu trúc này có thể nằm trong cấu trúc kia, thế mà các phần tử của cấu trúc nhỏ vẫn thay đổi tính chất khi ở trong cấu trúc lớn. Chương này nghiên cứu những ánh xạ không làm thay đổi gì. Đó là các ánh xạ sơ cấp của F2.

Mục 1.1 xét hai thứ tự trong hình và đặt ra ba câu hỏi dẫn dắt cả cuốn sách. Mục 1.2 và Mục 1.3 đưa tên của các phần tử vào ngôn ngữ, và biến một cấu trúc thành một danh sách các câu. Nhờ danh sách này, Mục 1.4 mở rộng các ánh xạ, và Mục 1.5 dựng một cấu trúc bằng cách lấy hợp của một xích. Mục 1.6 tìm một mô hình ở mỗi cỡ, và Mục 1.7 đếm các mô hình ở cùng một cỡ. Mục 1.8 hỏi một tập xác định được những phần tử nào. Mục 1.9 tạo ra các phần tử mới từ các tập định nghĩa được.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định trong các ví dụ xem một phép bao hàm giữa các cấu trúc có sơ cấp hay không, và nếu không thì đưa ra một công thức chứng tỏ điều đó;
- thêm vào một ngôn ngữ các tên cho những phần tử, rồi lại bỏ các tên ấy đi;
- chuyển một bài toán mở rộng thành một tập câu, và giải bài toán ấy bằng tính compact;
- mở rộng một ánh xạ sơ cấp bộ phận thành một phép nhúng sơ cấp của cả cấu trúc;
- dựng một cấu trúc con sơ cấp hoặc một mở rộng sơ cấp có cỡ cho trước;
- chứng minh bằng tiêu chuẩn Vaught rằng một lý thuyết là đầy đủ;
- đếm các mô hình có cỡ cho trước đối với các tập, các không gian vectơ, các thứ tự trù mật và các trường đóng đại số;
- tính bao đóng định nghĩa được và bao đóng đại số của một tập trong các cấu trúc đơn giản;
- làm việc với các lớp của một quan hệ tương đương định nghĩa được như với các phần tử, và kiểm tra xem một bộ gồm các phần tử của cấu trúc ban đầu có thay thế được một lớp hay không.

## Kiến thức cần có

Từ F2, bạn cần ngôn ngữ, cấu trúc và chân lý (@def:fol-structure, @def:fol-satisfaction), và [[compactness-theorem|tính compact]] (@thm:lsk-compactness). Bạn cũng cần [[elementary-substructure|cấu trúc con sơ cấp]] cùng với tiêu chuẩn Tarski-Vaught (@def:lsk-elementary-substructure, @thm:lsk-tarski-vaught). [[definable-set|Tập định nghĩa được]] nằm ở @def:dfn-definable, còn [[complete-theory|lý thuyết đầy đủ]] nằm ở @def:dfn-complete-theory. Từ F3, bạn cần tổng và tích của các bản số vô hạn (@thm:crd-hessenberg). Các ví dụ dùng cơ sở của không gian vectơ (@thm:fld-basis-exists) và [[transcendence-degree|bậc siêu việt]] của một trường (@thm:aclo-degree-invariant).
