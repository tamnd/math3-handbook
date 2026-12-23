---
title: "Các cấu xạ phẳng"
source: content/G13-schemes/11-flat-morphisms/index.md
source_hash: "a4447488"
translator: agent
reviewed_by: ""
---

Hypebol $xy = t$ phụ thuộc vào một số $t$. Khi $t$ tiến đến $0$, nó trở thành hợp của hai trục (@fig:flm-opening). Phương trình tại $t = 0$ đúng là điều ta chờ đợi ở thành viên cuối cùng của họ. Bây giờ hãy xem phép nổ mặt phẳng tại gốc tọa độ như một họ gồm các thớ của nó. Trên mỗi điểm trừ gốc tọa độ, thớ là một điểm. Trên gốc tọa độ, thớ là cả một đường thẳng xạ ảnh. Ở đây thành viên cuối cùng không có gì chung với các thành viên khác.

::: figure fig:flm-opening {fig=g13-flm-opening width=0.95}
Bên trái: các đường cong $xy = t$ với một vài $t > 0$, và hai trục với $t = 0$. Bên phải: một số thớ của phép nổ mặt phẳng. Thớ trên một điểm khác gốc tọa độ là một điểm, và thớ trên gốc tọa độ là một đường thẳng xạ ảnh, được vẽ thành một đường tròn.
:::

Cả hai họ đều được cho bởi các đa thức, và cả hai không gian toàn phần đều là các mặt trơn. Vậy khác nhau ở đâu? Câu trả lời là một điều kiện của đại số, đó là *tính phẳng*. A7 đã nghiên cứu nó cho các môđun. Ở đây nó quyết định những họ nào là tốt, và nó có những hệ quả mà bạn có thể nhìn thấy. Số chiều của các thớ không nhảy, các tập mở có ảnh mở, và các đường cong trong không gian giữ được bậc của mình.

Câu hỏi thứ hai đi theo hướng ngược lại. Ta thường chỉ biết một đối tượng sau một mở rộng trường, hoặc trên các mảnh của một phủ. Khi nào thì nó đến từ một đối tượng ở bên dưới? Với các mở rộng phẳng có một câu trả lời chính xác, gọi là *phép hạ xuống*.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định xem một cấu xạ có phẳng hay không, trên các thớ của bó, trên các tập afin, hoặc trên một đường cong qua các thành phần của nó;
- tính số chiều của một thớ từ các số chiều của nguồn và của đáy;
- chứng minh rằng một cấu xạ phẳng kiểu hữu hạn là mở, và một cấu xạ trơn là phẳng;
- tìm giới hạn phẳng của một họ các đường cong hoặc các điểm, bằng tay và bằng một cơ sở Gröbner;
- dùng đa thức Hilbert để kiểm tra xem một họ có thể phẳng hay không;
- dựng một môđun ở dưới từ một môđun ở trên cùng với một dữ liệu hạ xuống;
- mô tả các dạng thực của các đối tượng phức bằng các ánh xạ nửa tuyến tính, và tìm một đường conic không có điểm thực mà trở thành một đường thẳng xạ ảnh.

## Kiến thức cần có

Bạn cần các Chương 1 đến 5, 7 và 9 của cuốn sách này, và từ Chương 10 các lược đồ chính quy (@def:smo-regular) và các cấu xạ trơn (@def:smo-smooth). Các bó tựa mạch lạc (@def:qcoh-quasi-coherent) xuất hiện trong định nghĩa của tính phẳng. Công cụ chính là A7, Chương 12: các [[flat-ring-homomorphism|đồng cấu vành phẳng]], các [[faithfully-flat-module|môđun phẳng trung thành]], tính đi xuống và công thức chiều. @sec:flm-limits và @sec:flm-computing dùng các [[groebner-basis|cơ sở Gröbner]] (A7, Chương 13). @sec:flm-galois dùng nhóm Galois của một mở rộng trường (A5, Chương 6).
