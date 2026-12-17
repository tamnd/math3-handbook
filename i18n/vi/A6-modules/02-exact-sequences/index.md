---
title: Dãy khớp và bổ đề con rắn
source: content/A6-modules/02-exact-sequences/index.md
source_hash: "1ec5ac32"
translator: agent
reviewed_by: ""
---

Lấy hai dãy khớp ngắn của các môđun, đặt dãy này trên dãy kia, cùng ba ánh xạ đi xuống từ dãy thứ nhất đến dãy thứ hai. Mỗi ánh xạ có một hạt nhân và một đối hạt nhân, tất cả là sáu môđun. Bổ đề con rắn nối chúng thành một dãy khớp, và mối nối ở giữa là một ánh xạ từ một hạt nhân bên phải đến một đối hạt nhân bên trái. @fig:exsq-opening vẽ đường đi của ánh xạ này qua biểu đồ, và chính đường đi đó cho bổ đề cái tên của nó.

::: figure fig:exsq-opening {fig=a6-exsq-opening width=0.95}
Bổ đề con rắn. Hai hàng khớp ngắn $0 \to A \to B \to C \to 0$ và $0 \to A' \to B' \to C' \to 0$ được nối với nhau bởi các ánh xạ $a$, $b$ và $c$. Phía trên chúng là các hạt nhân của các ánh xạ này, phía dưới là các đối hạt nhân. Ánh xạ nối $\delta$ chạy từ $\ker c$ qua biểu đồ đến $\operatorname{coker} a$.
:::

A2 và A4 đã dùng dãy khớp để nói rằng một môđun được dựng từ một môđun con và một môđun thương. Chương này biến dãy khớp thành một công cụ chứng minh. Một phép săn biểu đồ lần theo một phần tử qua biểu đồ, từng bước một, và nhờ đó chứng minh bổ đề năm và bổ đề con rắn. Sau đó bổ đề con rắn được dùng để đếm: nó cho chỉ số của một ánh xạ hợp, và nó biến một dãy khớp ngắn của các phức thành một dãy khớp dài của đồng điều. Xen giữa các phần đó, chương hỏi khi nào một dãy khớp ngắn chẻ ra, và có bao nhiêu cách dựng một môđun từ hai môđun cho trước. Gói Go của chương tính đồng điều của một phức các $\mathbb{Z}$-môđun tự do từ các dạng chuẩn Smith, và tính sáu số hạng của một con rắn cho các nhóm abel hữu hạn.

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra xem một dãy các môđun có khớp không, tìm hạt nhân và đối hạt nhân của một ánh xạ, và vẽ một biểu đồ giao hoán cho một bài toán;
- chứng minh bổ đề năm và bổ đề con rắn bằng phép săn biểu đồ, và tính đồng cấu nối trong các ví dụ;
- quyết định xem một dãy khớp ngắn có chẻ ra không, và chứng minh rằng mọi dãy khớp ngắn trên một vành chia đều chẻ ra;
- liệt kê các mở rộng của $\mathbb{Z}/p$ bởi $\mathbb{Z}/p$ sai khác tương đương, và phân biệt các mở rộng tương đương với các mở rộng có số hạng giữa đẳng cấu;
- tính chỉ số của một ánh xạ có hạt nhân và đối hạt nhân hữu hạn, và chứng minh rằng chỉ số của một ánh xạ hợp bằng tích các chỉ số;
- tính đồng điều của một phức nhỏ các $\mathbb{Z}$-môđun tự do, và dùng dãy khớp dài của đồng điều.

## Kiến thức cần có

Từ A4, Chương 8, bạn cần [[module|môđun]], [[quotient-module|môđun thương]], các định lý đẳng cấu (@thm:modh-isomorphism-theorems), [[short-exact-sequence|dãy khớp ngắn]] và bổ đề chẻ ra (@thm:modh-split). Từ A4, Chương 9, bạn cần dạng chuẩn Smith của một ma trận nguyên (@thm:snf-smith). Từ A2, Chương 2, bạn cần [[exact-sequence|dãy khớp]] của các không gian vectơ. Từ Chương 1, bạn cần môđun trái trên một vành bất kỳ.
