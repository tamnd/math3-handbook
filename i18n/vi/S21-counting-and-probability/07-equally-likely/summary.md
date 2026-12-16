---
title: Tóm tắt
source: content/S21-counting-and-probability/07-equally-likely/summary.md
source_hash: "bf84d72c"
translator: agent
reviewed_by: ""
---

1. Không gian mẫu $\Omega$ của một phép thử là tập tất cả các kết quả của nó. Một biến cố là một tập con của $\Omega$, và nó xảy ra khi kết quả nằm trong nó.
2. Các từ “hoặc”, “và” và “không” trở thành hợp $A \cup B$, giao $A \cap B$ và phần bù $A^{c}$. Biến cố không thể là $\varnothing$, và biến cố chắc chắn là $\Omega$.
3. Khi các kết quả là đồng khả năng, $P(A) = \frac{|A|}{|\Omega|}$, và $0 \le P(A) \le 1$.
4. Hai biến cố là xung khắc khi $A \cap B = \varnothing$. Khi đó $P(A \cup B) = P(A) + P(B)$: công thức cộng.
5. Với mọi biến cố, $P(A^{c}) = 1 - P(A)$ và $P(A \cup B) = P(A) + P(B) - P(A \cap B)$. Nếu $A \subseteq B$, thì $P(A) \le P(B)$.
6. Để tìm một xác suất bằng cách đếm, hãy đếm $\Omega$ và $A$ theo cùng một cách, cả hai đều có thứ tự hoặc cả hai đều không có thứ tự. Hãy chọn không gian mẫu nhỏ nhất có các kết quả đồng khả năng mà vẫn trả lời được câu hỏi.
7. Với “ít nhất một”, hãy đếm phần bù. Không được đếm cùng một lá bài hoặc một người hai lần.
8. Trong một nhóm 23 người, xác suất trùng ngày sinh nhật khoảng 0.507, vì 23 người tạo thành 253 cặp.
9. Các kết quả của một không gian mẫu tự nhiên không nhất thiết đồng khả năng: các tổng của hai con xúc xắc thì không. Trong một mô hình với các trọng số $p(\omega) \ge 0$ có tổng bằng 1, $P(A)$ là tổng các trọng số của các kết quả thuộc $A$, và các quy tắc vẫn đúng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $\Omega$ | không gian mẫu, tập tất cả các kết quả | @sec:eql-space |
| $\lvert A \rvert$ | số kết quả trong biến cố $A$ | @sec:eql-space |
| $P(A)$ | xác suất của biến cố $A$ | @sec:eql-space |
| $A \cup B$ | biến cố “$A$ hoặc $B$” | @sec:eql-space |
| $A \cap B$ | biến cố “$A$ và $B$” | @sec:eql-space |
| $A^{c}$ | phần bù, biến cố “không $A$” | @sec:eql-space |
| $\varnothing$ | tập rỗng, tập không có phần tử nào | @sec:eql-space |
