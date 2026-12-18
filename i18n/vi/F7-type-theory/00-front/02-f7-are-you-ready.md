---
title: Bạn đã sẵn sàng chưa?
source: content/F7-type-theory/00-front/02-f7-are-you-ready.md
source_hash: "171669ab"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ F2 Logic và F4 Toán học hình thức. Bài có 15 câu hỏi. Hãy làm chín câu đầu bằng bút chì và không dùng máy tính. Với các câu 10 đến 15, bạn có thể dùng Lean để kiểm tra câu trả lời sau khi đã viết chúng ra. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:f7-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Các câu 1 đến 5 cần từ Chương 2 trở đi. Các câu 6 đến 8 cần cho các Chương 3 và 7. Câu 9 cần cho các Chương 6 và 13. Các câu 10 đến 15 cần cho các Chương 7 đến 12.

## Suy diễn tự nhiên

1. Hãy đưa ra một phép suy dẫn trong suy diễn tự nhiên của $(p \to q) \to ((q \to r) \to (p \to r))$. Hãy nói bước nào rút bỏ mỗi giả thiết.
2. Hãy đưa ra một phép suy dẫn của $\neg \neg (p \vee \neg p)$ không dùng RAA.
3. F2 đã đưa ra một bảng ba giá trị $0 < \frac{1}{2} < 1$ với $a \to b = 1$ nếu $a \le b$ và $a \to b = b$ nếu $a > b$. Hãy tính giá trị của luật Peirce $((p \to q) \to p) \to p$ khi $p$ có giá trị $\frac{1}{2}$ và $q$ có giá trị $0$. Kết quả cho thấy điều gì?
4. Hãy phát biểu định lý suy diễn cho hệ Hilbert của F2.
5. Cho $\varphi$ là một công thức dựng từ các biến mệnh đề chỉ với $\to$. Gọi $c(\varphi)$ là số ký hiệu $\to$ trong $\varphi$, và $v(\varphi)$ là số lần xuất hiện của các biến. Hãy chứng minh bằng quy nạp trên các công thức rằng $v(\varphi) = c(\varphi) + 1$.

## Logic bậc nhất

6. Trong công thức $\exists y \, R(x, y)$, biến nào tự do và biến nào ràng buộc? Hạng thức $y$ có thế được cho $x$ trong công thức đó không? Điều gì sai nếu ta thay $x$ bằng $y$ mà không cẩn thận?
7. Một sinh viên suy ra $\forall x \, P(x)$ từ giả thiết mở $P(x)$ bằng quy tắc ${\forall}\mathrm{I}$. Bước đó vi phạm điều kiện nào? Hãy đưa ra một cấu trúc cho thấy bước đó không đúng đắn.
8. Hãy đưa ra một phép suy dẫn của $\exists x \, P(x) \to \neg \forall x \, \neg P(x)$ không dùng RAA.
9. Hãy phát biểu định lý bất toàn thứ hai của Gödel theo dạng của F2.

## Lean

10. Hãy cho biết kiểu của các hạng thức `fun (n : ℕ) => n + 1` và `fun (α : Type) (a : α) => a`. Kiểu của hạng thức thứ hai nằm trong vũ trụ nào?
11. Hãy viết `Prop`, `Type` và `Type 1` theo dạng `Sort u`. Vì sao Lean không có `Type : Type`?
12. Hãy viết một hạng thức, không phải một chứng minh bằng tactic, có kiểu `p ∧ q → q ∧ p`, trong đó `p q : Prop`.
13. Hàm đệ quy nguyên thủy `Nat.rec` cho một hàm `f : ℕ → ℕ` với `f 0 = z` và `f (n + 1) = s n (f n)`. Lấy `z = 5` và `s n r = r + 2`. Hãy tính `f 3`, và đưa ra một công thức cho `f n`.
14. Cho `n : ℕ` là một biến. Trong các đẳng thức `2 + 2 = 4`, `n + 0 = n` và `0 + n = n`, Lean chứng minh được đẳng thức nào bằng `rfl`? Vì sao một trong số chúng thất bại?
15. Hãy nêu tên ba tiên đề chuẩn của Lean. `#print axioms` cho thấy gì đối với một định lý? Chứng minh của `Classical.em` dùng tiên đề nào trong ba tiên đề đó?
