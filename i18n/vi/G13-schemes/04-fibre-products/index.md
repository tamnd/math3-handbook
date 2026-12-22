---
title: "Các cấu xạ và tích thớ"
source: content/G13-schemes/04-fibre-products/index.md
source_hash: "122a44ae"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{R}$ phương trình $x^2 + y^2 = 1$ là một đường tròn. Trên $\mathbb{F}_5$ nó có $4$ nghiệm, trên $\mathbb{F}_7$ nó có $8$, và trên $\mathbb{F}_{11}$ nó có $12$ (@fig:fpr-opening). Trên $\mathbb{F}_2$ nó có $2$ nghiệm. Ở đó đường tròn là một đường thẳng, và đường thẳng này được làm dày. Ta có một phương trình với hệ số nguyên, và nhiều đường cong. Có một đối tượng duy nhất nào nằm sau tất cả chúng không?

::: figure fig:fpr-opening {fig=g13-fpr-opening width=0.95}
Các nghiệm của $x^2 + y^2 = 1$ trong $\mathbb{R}$, $\mathbb{F}_5$, $\mathbb{F}_7$ và $\mathbb{F}_{11}$. Các số dư được vẽ từ $-(p - 1)/2$ đến $(p - 1)/2$. Chương trình tìm được $4$, $8$ và $12$ nghiệm trong các trường hữu hạn.
:::

Đối tượng ấy là một lược đồ $C$ trên $\operatorname{Spec}\mathbb{Z}$. Mỗi đường cong ở trên thu được từ $C$ khi ta đổi cơ sở từ $\mathbb{Z}$ sang một vành khác. Phép dựng làm việc này là tích thớ. Đó là khái niệm hình vuông tích thớ của F6, lấy trong phạm trù các lược đồ, và nó có nhiều công dụng. Thớ của một cấu xạ trên một điểm, giao của hai đường cong và tích của hai đa tạp đều là các tích thớ.

Một cấu xạ là một họ các lược đồ, mỗi điểm của cơ sở cho một lược đồ. Đây là cách nhìn của Phần II của cuốn sách. Trong chương này ta dựng các tích thớ, tìm các điểm của chúng, và dùng chúng để định nghĩa các lược đồ con đóng cùng với các giao của chúng. Sau đó ta hỏi những tính chất nào của một lược đồ vẫn còn khi trường trở nên lớn hơn.

## Mục tiêu

Sau chương này, bạn có thể:

- dựng tích thớ của hai lược đồ, và gọi tên các điểm của nó cùng với các trường thặng dư của chúng;
- tính các thớ của một cấu xạ, cùng với các hàm lũy linh trên chúng;
- đổi cơ sở của một lược đồ, và cho biết những tính chất nào vẫn còn;
- mô tả các lược đồ con đóng của một lược đồ afin bằng các iđêan, và lấy giao của chúng;
- đặt cấu trúc rút gọn lên một tập đóng, và tìm ảnh của một cấu xạ như một lược đồ;
- quyết định xem một lược đồ trên một trường có rút gọn, bất khả quy hay liên thông hình học hay không;
- tính các thớ của một đa thức trên $\mathbb{Z}$ với nhiều số nguyên tố.

## Kiến thức cần có

Bạn cần các Chương 1 đến 3 của cuốn sách này. Đó là phép dán các lược đồ, các ánh xạ đến một lược đồ afin, các điểm với giá trị trong một vành và tiêu chuẩn cho các lược đồ afin. Từ F6 bạn cần các [[pullback-square|hình vuông tích thớ]] và bổ đề Yoneda. Từ A6 bạn cần [[tensor-product-algebras|tích tensor của các đại số]], và từ A5 các [[perfect-field|trường hoàn chỉnh]] và các mở rộng tách được. Các danh sách cùng với nhãn có trong @sec:g13-recall.
