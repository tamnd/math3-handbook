---
title: "Các điều kiện Mal'cev dẫn đến đâu"
source: content/A14-lattices-universal-algebra/08-malcev-conditions/08-mlc-next.md
source_hash: "a003b45b"
translator: agent
reviewed_by: ""
---

Mục này phát biểu các kết quả và các liên kết mà không chứng minh.

Một điều kiện Mal'cev mạnh $(f_1, \dots, f_r; \Sigma)$ định nghĩa một đa tạp $\mathcal{U}$ theo các ký hiệu $f_j$. Một đa tạp $\mathcal{V}$ thỏa mãn điều kiện đó khi và chỉ khi có các hạng thức của $\mathcal{V}$ cho các $f_j$ làm cho mỗi thành viên của $\mathcal{V}$ thành một thành viên của $\mathcal{U}$. Khi đó người ta nói rằng $\mathcal{U}$ *diễn giải được* trong $\mathcal{V}$. Lipparini giải thích các hạng thức Day từ các hạng thức của Jónsson theo cách này [@lipparini2024, p. 5]. Lipparini cũng nhắc đến dàn các kiểu diễn giải của García và Taylor [@lipparini2024, p. 62; @garciataylor1984].

Chương 9 nghiên cứu các đa tạp có dàn tương đẳng phân phối. Điều kiện Mal'cev của các đa tạp này dùng các hạng thức của Jónsson. Một đa tạp vừa có tương đẳng phân phối vừa có tương đẳng giao hoán là một đa tạp *số học*. Pixley tìm ra một hạng thức cho tính chất này [@burrissankappanavar1981, Chapter II, Definition 12.4 and Theorem 12.5, p. 80]. Các đại số Boole có một hạng thức như thế, và đồng nhất thức $p(x, y, x) \approx x$ của @ex:mlc-boolean là một phần của nó. Chương 10 nghiên cứu các clone (lớp đóng các phép toán), tức là các tập gồm mọi phép toán hạng thức của các đại số, và các ánh xạ giữa chúng. Các ánh xạ này biến các hạng thức thỏa mãn một điều kiện Mal'cev mạnh thành các hạng thức thỏa mãn điều kiện đó.

Chứng minh của @thm:mlc-herrmann dùng hoán tử của hai tương đẳng. Trong một nhóm, đó là hoán tử của hai nhóm con chuẩn tắc. Freese và McKenzie phát triển hoán tử cho các đa tạp có tương đẳng môđula [@freesemckenzie1987], và Kearnes và Kiss nghiên cứu các điều kiện yếu hơn [@kearneskiss2013]. Lipparini nghiên cứu các xích hạng thức phải dài bao nhiêu, chẳng hạn với các hạng thức Day [@lipparini2024] và trong định lý của Mitschke [@lipparini2022]. Cuốn A22, Thỏa mãn ràng buộc, bàn về phần đại số của các Chương 8 đến 10.

Mathlib có tích các quan hệ `Relation.Comp`, nhóm con chuẩn tắc `Subgroup.Normal`, và dàn môđula `IsModularLattice`. Mathlib có các instance cho các môđun con và cho các nhóm con của một nhóm giao hoán. Sách này không tìm thấy hạng thức Mal'cev nào, cũng không tìm thấy điều kiện Mal'cev nào trong Mathlib tại commit fc4f59e577f ngày 16 tháng 11 năm 2026 [@mathlib2026].

::: check chk:mlc-next

1. Đa tạp các đại số Boole có phải là $n$-giao hoán với ít nhất một $n$ không?
2. Hãy nêu một đa tạp có tương đẳng môđula nhưng không có tương đẳng giao hoán.
:::
