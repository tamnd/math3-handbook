---
title: Tóm tắt
source: content/F7-type-theory/06-girard-normalization/summary.md
source_hash: "5f76c388"
translator: agent
reviewed_by: ""
---

- Mệnh đề của Tait cho $\forall X.A$ sẽ định nghĩa tập của một kiểu từ các tập của các thể hiện của nó, trong đó có chính kiểu ấy (@eq:girsn-tait-forall, @fig:girsn-circle). Chỉ cần xét các hạng thức thuần theo phong cách Curry (@lem:girsn-erasure).
- Một ứng viên khả quy là một tập hạng thức có CR1, CR2 và CR3 (@def:girsn-neutral, @def:girsn-candidate). SN là ứng viên lớn nhất và $\mathrm{N}_0$ là ứng viên nhỏ nhất, và các ứng viên đóng dưới mũi tên và dưới các giao khác rỗng (@prop:girsn-sn-candidate, @prop:girsn-arrow, @prop:girsn-forall, @fig:girsn-lattice). `Least` tìm $\mathrm{N}_0$ bên trong một tập hạng thức hữu hạn.
- Một kiểu được diễn giải là một ứng viên, với $\forall X$ là phép giao trên mọi ứng viên (@def:girsn-interpretation, @thm:girsn-candidates), và phép thế trong kiểu khớp với diễn giải (@prop:girsn-substitution).
- Mọi hạng thức có kiểu nằm trong diễn giải của kiểu của nó (@thm:girsn-adequacy), nên mọi hạng thức của Hệ F là chuẩn hóa mạnh (@thm:girsn-girard, @fig:girsn-opening). `Longest` tính $\nu$, độ dài của phép rút gọn dài nhất.
- Không hạng thức đóng nào có kiểu $\forall X.X$, nên logic mệnh đề bậc hai là phi mâu thuẫn (@thm:girsn-consistency). Chứng minh lượng hóa trên mọi tập hạng thức, và số học bậc hai không chứng minh được định lý này (@thm:girsn-unprovable, @fig:girsn-strength).
- Hệ F định nghĩa được các hàm mà số học bậc hai chứng minh được là toàn phần (@thm:girsn-representable), trong đó có hàm Ackermann-Péter, mà việc chuẩn hóa nó cần nhiều hơn một số bước đệ quy nguyên thủy (@prop:girsn-ackermann).
- Trong Lean, các ứng viên là các vị từ `T → Prop`, và phép giao trên tất cả chúng lại là một vị từ như vậy vì `Prop` là phi vị từ (@sec:girsn-lean).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Lambda(M)$ | số ký hiệu $\Lambda$ trong một hạng thức | @sec:girsn-failure |
| $\mathcal{C}$ | tập mọi ứng viên khả quy | @sec:girsn-candidates |
| $R \to S$ | mũi tên của hai tập hạng thức | @sec:girsn-candidates |
| $\mathrm{N}_0$ | ứng viên nhỏ nhất | @sec:girsn-candidates |
| $\rho[X \mapsto R]$ | một phép gán được thay đổi tại $X$ | @sec:girsn-interpretation |
| $[\![A]\!]\rho$ | diễn giải của một kiểu bằng các ứng viên | @sec:girsn-interpretation |
| $\mathsf{PA}_2$ | số học bậc hai | @sec:girsn-consistency |
