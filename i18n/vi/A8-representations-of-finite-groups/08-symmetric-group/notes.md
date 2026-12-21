---
title: "Ghi chú"
source: content/A8-representations-of-finite-groups/08-symmetric-group/notes.md
source_hash: "458b74cf"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1900, Frobenius tính các đặc trưng của các nhóm đối xứng, với một đặc trưng cho mỗi phân hoạch [@frobenius1900]. Ông cho các giá trị của chúng dưới dạng các hệ số của tích các tổng lũy thừa với tích các hiệu của các biến. @exr:symr-frobenius-formula viết điều này thành một tổng có dấu của các đặc trưng $\xi^\alpha$. Năm 1900, Young bắt đầu loạt bài báo của mình về giải tích phép thế [@young1901]. Trong đó ông đặt các số $1, \dots, n$ vào biểu đồ của một phân hoạch và lập các tổng trên các hoán vị của các hàng và các tổng có dấu trên các hoán vị của các cột. Đây là ý tưởng của @exr:symr-column-sums. Trong bài giảng năm 1978 của mình, James phát triển các biểu diễn của $S_n$ từ các tabloid và các môđun hoán vị $M^\lambda$, trên một trường bất kỳ [@james1978]. Chương này đi theo cùng các đối tượng đó trên $\mathbb{C}$, với công thức Mackey thay cho định lý môđun con của ông.

## Đi tiếp từ đây

Chương 9 dựng bên trong $M^\lambda$ một môđun có đặc trưng $\chi^\lambda$, tìm một cơ sở được đánh chỉ số bởi các đường đi đến $\lambda$ trong dàn Young, và chứng minh $\chi^\lambda(1) = f^\lambda$. Chương 9 cũng đếm các bội $m_{\lambda\mu}$ của @prop:symr-triangular, và đưa ra một công thức cho $f^\lambda$ và một quy tắc tính các giá trị của $\chi^\lambda$. Chương 10 đếm các hoán vị có bình phương bằng $1$ bằng các đặc trưng $\chi^\lambda$.

Trong Mathlib [@mathlib2026], kiểu chu trình của một hoán vị là `Equiv.Perm.cycleType`, và `Equiv.Perm.partition` biến nó thành một `Nat.Partition`. Định lý `Equiv.Perm.isConj_iff_cycleType_eq` là A3, @thm:alt-conjugacy, được dùng trong @exr:symr-lean-inverse. Các biểu đồ Young là `YoungDiagram`, và biểu đồ liên hợp là `YoungDiagram.transpose`. Các môđun $M^\lambda$, thứ tự trội trên các phân hoạch và các đặc trưng $\chi^\lambda$ chưa có trong Mathlib.

## Sách khác

[@sagan2001, Chapter 2] dựng các nhóm con Young, các tabloid và các môđun $M^\lambda$, và chứng minh bổ đề về hàng và cột cho thứ tự trội. Sau đó sách đi tiếp đến các môđun Specht, biểu diễn tự nhiên của Young, quy tắc rẽ nhánh và quy tắc Young. [@james1978] làm việc trên một trường bất kỳ và nghiên cứu trường hợp modula. [@fultonharris1991, Lecture 4] dựng các biểu diễn của $S_n$ từ các phần tử đối xứng hóa Young và chứng minh công thức của Frobenius.
