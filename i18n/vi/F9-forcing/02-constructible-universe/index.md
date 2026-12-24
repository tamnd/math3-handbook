---
title: "Vũ trụ xây dựng được L"
source: content/F9-forcing/02-constructible-universe/index.md
source_hash: "b5c86d90"
translator: agent
reviewed_by: ""
---

Tập $V_3$ có bốn phần tử $0$, $1 = \{0\}$, $\{1\}$ và $2 = \{0, 1\}$, nên nó có 16 tập con. Ta có thể chỉ ra mỗi tập con bằng một công thức không? @fig:cstr-opening làm điều đó cho 14 tập con, với bảy công thức và các phủ định của chúng.

::: figure fig:cstr-opening {fig=f9-cstr-opening width=0.95}
16 tập con của $V_3$, xếp thành tám cặp. Trong mỗi hàng, bốn chấm thay cho $0$, $1$, $\{1\}$ và $2$, và các chấm đặc là các phần tử của tập con. Công thức chọn ra tập con ở bên trái, và phủ định của nó chọn ra phần bù ở bên phải. Còn một công thức dành cho bạn đọc.
:::

Với các tập vô hạn, câu trả lời thay đổi. Tầng $V_{\omega + 1}$ của phân cấp tích lũy chứa tất cả các tập con của $V_\omega$, và số tập con này nhiều hơn số công thức. Ở đây “tất cả” nghĩa là gì? Các tiên đề của lý thuyết tập hợp để ngỏ điều này, và đó là một lý do khiến chúng không quyết định được giả thuyết continuum.

Kurt Gödel cho từ “tất cả” một nghĩa hẹp hơn. Một tầng mới chỉ nhận những tập con mà một công thức có thể chỉ ra. Các tầng theo quy tắc này là $L_0, L_1, L_2, \dots$, và chúng tiếp tục qua mọi số thứ tự. Chương này dựng hợp $\mathbf{L}$ của chúng và chỉ ra rằng $\mathbf{L}$ là một mô hình của ZF. Lớp này còn có một tính chất mà không mô hình trong nào khác có: nó nằm trong mỗi mô hình trong.

Mục 2.1 tìm một công thức cho mỗi tập con của $V_3$, và một tập con của $V_\omega$ không có công thức nào. Mục 2.2 định nghĩa tập các tập con định nghĩa được, và Mục 2.3 dựng các tầng. Mục 2.4 chứng minh các tiên đề của ZF trong $\mathbf{L}$. Mục 2.5 chỉ ra rằng mỗi mô hình trong tìm được cùng một $\mathbf{L}$. Mục 2.6 đưa ra một câu phân biệt các tầng của $\mathbf{L}$ với mọi tập bắc cầu khác. Mục 2.7 thêm một tập cho trước vào phép dựng. Mục 2.8 gọi tên các tập bằng số thứ tự và thu được một mô hình của tiên đề chọn. Trong Mục 2.9, một chương trình tìm các tập con định nghĩa được của các tập hữu hạn.

## Mục tiêu

Sau chương này bạn có thể:

- viết một công thức định nghĩa một tập con cho trước của một tập bắc cầu nhỏ;
- nói một tập cho trước xuất hiện ở tầng nào của $\mathbf{L}$;
- chứng minh từng tiên đề của ZF trong $\mathbf{L}$, trong đó tiên đề tách dùng sự phản chiếu;
- giải thích vì sao phép dựng $\mathbf{L}$ cho cùng một lớp trong mỗi mô hình trong, và vì sao $\mathbf{V} = \mathbf{L}$ phi mâu thuẫn tương đối với ZF;
- nhận ra một tầng $L_\delta$ trong số các tập bắc cầu bằng một câu;
- phân biệt $\mathbf{L}[A]$ với $\mathbf{L}(A)$;
- chứng minh rằng tiên đề chọn đúng trong $\mathbf{HOD}$, và rằng tiên đề này phi mâu thuẫn tương đối với ZF;
- tìm các tập con định nghĩa được của một tập hữu hạn bằng một chương trình.

## Kiến thức cần có

Bạn cần Chương 1: sự tương đối hóa, phép thử các tiên đề trong một lớp bắc cầu (@prop:absm-axiom-tests), và tính tuyệt đối của phép đệ quy và của quan hệ thỏa mãn (@thm:absm-recursion, @prop:absm-recursive-notions). Từ F2, bạn cần các [[definable-set|tập định nghĩa được]] (@def:dfn-definable) và định lý Tarski về chân lý (@thm:inc-tarski). Từ F3, bạn cần số thứ tự, bản số và nguyên lý phản chiếu (@thm:cum-reflection).
