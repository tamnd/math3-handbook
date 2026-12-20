---
title: "Tập đếm được một cách hiệu quả và định lý đệ quy"
source: content/F5-computability/08-computably-enumerable/index.md
source_hash: "34a80178"
translator: agent
reviewed_by: ""
---

Chương 6 đã liệt kê tập dừng $K$ bằng cách chạy đan xen, dù không chương trình nào quyết định được nó. @fig:cenum-opening cho thấy danh sách đó. Mỗi phần tử của $K$ xuất hiện sau một thời gian hữu hạn, nhưng một số chưa xuất hiện vẫn có thể xuất hiện về sau. Chương này nghiên cứu các tập mà một chương trình có thể liệt kê theo cách này, tức các tập đếm được một cách hiệu quả. Chúng là các tập mà F2 gọi là liệt kê được, và các định lý của một lý thuyết có tập tiên đề liệt kê được tạo thành một tập như vậy.

::: figure fig:cenum-opening {fig=f5-cenum-opening width=1.0}
Chạy đan xen liệt kê $K$. Hàng trên: các số từ $0$ đến $29$ theo thứ tự của chúng. Hàng dưới: $29$ phần tử của $K$ mà các giai đoạn từ $0$ đến $30$ liệt kê, theo thứ tự các lần chạy của chúng dừng. Một đường nối mỗi số với vị trí của nó trong danh sách. Các đường cắt nhau tại $9$ và $10$, tại $20$ và $21$ và tại $27$ và $28$, còn $22$, có chương trình $\mathrm{dec}(0, 1)$ không bao giờ dừng, không có đường nào.
:::

Nửa sau của chương nói về các chương trình dùng chính số hiệu của mình. Định lý đệ quy Kleene nói rằng mọi phép biến đổi tính được trên các chương trình đều giữ nguyên hàm của một chương trình nào đó. Nó cho các chương trình in ra chính văn bản của mình, và một chứng minh thứ hai của định lý Rice.

Gói Go `examples/F5/ce` liệt kê các tập, quyết định một tập từ hai bộ liệt kê, chứa một chương trình Go in ra chính văn bản của nó, và chạy điểm bất động của định lý đệ quy.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa các tập đếm được một cách hiệu quả và chứng minh rằng bốn dạng của định nghĩa là tương đương;
- chứng minh rằng một tập quyết định được khi và chỉ khi nó và phần bù của nó đều đếm được một cách hiệu quả, và xác định vị trí của $K$ và phần bù của nó;
- chứng tỏ rằng các định lý của một lý thuyết có tập tiên đề liệt kê được tạo thành một tập đếm được một cách hiệu quả, và rằng một lý thuyết đầy đủ như vậy là quyết định được;
- dùng định lý Rice-Shapiro để chứng tỏ rằng một lớp hàm không có tập chỉ số liệt kê được;
- phát biểu và chứng minh định lý đệ quy Kleene, và viết một chương trình in ra chính văn bản của nó;
- chứng minh rằng có thể có hai tập đếm được một cách hiệu quả rời nhau mà không tập quyết định được nào tách chúng.

## Kiến thức cần có

Từ Chương 6 bạn cần các miền xác định $W_e$ (@def:halt-index), tập dừng $K$ (@def:halt-halting-set, @thm:halt-halting), hàm phổ dụng $\Phi$ (@thm:halt-universal), định lý s-m-n (@thm:halt-smn), bổ đề độn (@prop:halt-padding) và chạy đan xen (@prop:halt-dovetail). Từ Chương 7 bạn cần các phép quy dẫn nhiều-một (@def:rice-many-one), $K \equiv K_0$ (@prop:rice-k-k0), tính đầy đủ của $K$ (@exr:rice-k-complete), định lý Rice (@thm:rice-rice) và định lý Church (@thm:rice-church). Từ Chương 4 bạn cần vị từ T của Kleene (@def:murec-t-predicate), dạng chuẩn Kleene (@thm:murec-normal-form) và đồ thị của các hàm tính được (@exr:murec-graph). Từ Chương 5 bạn cần tổ hợp tử điểm bất động (@thm:lcalc-fixed-point). Từ F2 bạn cần việc liệt kê các câu hằng đúng (@prop:henk-listable), các lý thuyết đầy đủ (@def:dfn-complete-theory) và bổ đề đường chéo (@thm:inc-diagonal).
