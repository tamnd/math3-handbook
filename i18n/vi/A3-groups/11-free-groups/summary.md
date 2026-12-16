---
title: Tóm tắt
source: content/A3-groups/11-free-groups/summary.md
source_hash: "c5d1d6c7"
translator: agent
reviewed_by: ""
---

- Một từ là một chuỗi các chữ cái $x$ và $x^{-1}$ với $x \in S$ (@def:pres-word). Xóa một cặp $x x^{-1}$ hoặc $x^{-1} x$ là rút gọn một từ, và mọi từ có đúng một dạng rút gọn (@def:pres-reduced, @thm:pres-reduced-unique). Một ngăn xếp tìm ra nó trong một lần duyệt (@alg:pres-reduce).
- Nhóm tự do $F(S)$ là tập các từ rút gọn với phép ghép nối rồi rút gọn (@def:pres-free-group, @prop:pres-free-is-group). Đồ thị Cayley của nó là một cây. Mọi ánh xạ từ $S$ tới một nhóm mở rộng được thành đúng một đồng cấu trên $F(S)$ (@thm:pres-universal). Vì vậy mọi nhóm là một nhóm thương của một nhóm tự do (@prop:pres-every-group), và hạng của một nhóm tự do được xác định tốt (@prop:pres-rank).
- Một phép trình bày $\langle S \mid R \rangle$ là $F(S)$ modulo bao đóng chuẩn tắc của các từ quan hệ $R$ (@def:pres-normal-closure, @def:pres-presentation, @def:pres-relator). Theo định lý von Dyck, các phần tử của một nhóm thỏa các hệ thức xác định một đồng cấu từ nhóm được trình bày (@thm:pres-dyck). Các ví dụ là $D_n = \langle r, s \mid r^n, s^2, (sr)^2 \rangle$ (@prop:pres-dihedral), $\mathbb{Z}^2 = \langle a, b \mid a b a^{-1} b^{-1} \rangle$ (@prop:pres-z2) và $Q_8$, và một phép trình bày của nhóm tầm thường có thể trông không tầm thường.
- Phương pháp Todd-Coxeter điền một bảng lớp kề từ các từ quan hệ (@def:pres-coset-table, @alg:pres-todd-coxeter). Khi bảng khép lại, số hàng của nó là chỉ số của nhóm con (@prop:pres-todd-coxeter). Cùng với định lý von Dyck, nó tìm ra cấp của $A_4 = \langle a, b \mid a^2, b^3, (ab)^3 \rangle$ và của $A_5$.
- Mọi nhóm con của một nhóm tự do đều tự do (@thm:pres-nielsen-schreier). Các mũi tên nằm ngoài một cây khung của đồ thị Schreier cho một cơ sở, và một nhóm con có chỉ số $n$ trong $F_k$ có hạng $n(k - 1) + 1$ (@prop:pres-schreier-index).
- Bài toán từ hỏi một từ có bằng $e$ hay không (@def:pres-word-problem). Nó giải được với các nhóm tự do, với $\mathbb{Z}^2$, với các nhóm hữu hạn và với các nhóm bện, và một số phép trình bày hữu hạn không có thuật toán nào cho nó (@thm:pres-novikov-boone). Nhóm bện $B_3 = \langle \sigma_1, \sigma_2 \mid \sigma_1 \sigma_2 \sigma_1 = \sigma_2 \sigma_1 \sigma_2 \rangle$ có đồng cấu toàn ánh lên $S_3$ và lên $\mathbb{Z}$.
