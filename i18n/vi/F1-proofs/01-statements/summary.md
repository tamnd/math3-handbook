---
title: Tóm tắt
source: content/F1-proofs/01-statements/summary.md
source_hash: "8a38dbca"
translator: agent
reviewed_by: ""
---

- Một mệnh đề là một câu đúng hoặc sai, nhưng không thể vừa đúng vừa sai (@def:statement). Giá trị chân lý của nó là T hoặc F. Một câu hỏi, một câu mệnh lệnh và một câu có một chữ tự do như $x + 1 = 3$ không phải là mệnh đề.
- Các phép nối $\neg$, $\wedge$, $\vee$ dựng nên các mệnh đề mới, và giá trị chân lý của kết quả chỉ phụ thuộc vào giá trị chân lý của các phần (@def:connective). Chữ “hoặc” trong toán học bao gồm cả trường hợp cả hai cùng đúng.
- Một công thức có $n$ chữ có bảng chân trị gồm $2^n$ hàng, mỗi hàng ứng với một cách chọn giá trị chân lý cho các chữ.
- Phép kéo theo $p \Rightarrow q$ chỉ sai khi $p$ đúng và $q$ sai (@def:implication). Một phép kéo theo có giả thiết sai thì đúng. “$p$ chỉ khi $q$” và “$q$ là điều kiện cần để có $p$” có nghĩa là $p \Rightarrow q$.
- Phép tương đương $p \Leftrightarrow q$ đúng khi $p$ và $q$ có cùng giá trị chân lý. Nó tương đương với $(p \Rightarrow q) \wedge (q \Rightarrow p)$.
- Hai công thức là tương đương logic, $A \equiv B$, khi chúng trùng nhau ở mọi hàng của bảng chân trị (@def:logical-equivalence). Ta chứng minh một tương đương bằng một bảng hoặc bằng một chuỗi các luật.
- Luật De Morgan: $\neg(p \wedge q) \equiv \neg p \vee \neg q$ và $\neg(p \vee q) \equiv \neg p \wedge \neg q$ (@prop:de-morgan-logic). Ngoài ra $p \Rightarrow q \equiv \neg p \vee q$ và $\neg(p \Rightarrow q) \equiv p \wedge \neg q$ (@prop:implication-as-or).
- Một phép kéo theo tương đương với mệnh đề phản đảo $\neg q \Rightarrow \neg p$ của nó (@prop:contrapositive), nhưng không tương đương với mệnh đề đảo $q \Rightarrow p$ hay mệnh đề phản $\neg p \Rightarrow \neg q$ của nó.
- Một hằng đúng là công thức đúng ở mọi hàng, và một hằng sai là công thức sai ở mọi hàng (@def:tautology). Một suy luận là hợp lệ khi kết luận của nó đúng ở mỗi hàng mà mọi tiền đề của nó đều đúng. Modus ponens, modus tollens và quy tắc bắc cầu là hợp lệ. Khẳng định kết luận và phủ định giả thiết thì không.
- Trong Lean, `theorem name : statement := proof` phát biểu một kết quả và chứng minh nó, và Lean chỉ chấp nhận dòng đó khi chứng minh là đúng.

## Ký hiệu

| Ký hiệu | Nghĩa | Mục |
| --- | --- | --- |
| $\neg p$ | không $p$, phủ định của $p$ | @sec:not-and-or |
| $p \wedge q$ | $p$ và $q$, hội của $p$ và $q$ | @sec:not-and-or |
| $p \vee q$ | $p$ hoặc $q$ (hoặc cả hai), tuyển của $p$ và $q$ | @sec:not-and-or |
| $p \Rightarrow q$ | nếu $p$ thì $q$; phép kéo theo từ $p$ đến $q$ | @sec:if-then |
| $p \Leftrightarrow q$ | $p$ khi và chỉ khi $q$; phép tương đương | @sec:if-then |
| $A \equiv B$ | các công thức $A$ và $B$ tương đương logic | @sec:equivalence |
| `¬ ∧ ∨ → ↔` | các phép nối trong Lean | @sec:lean |
