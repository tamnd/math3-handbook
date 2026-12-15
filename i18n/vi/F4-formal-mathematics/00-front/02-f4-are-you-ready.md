---
title: Bạn đã sẵn sàng chưa?
source: content/F4-formal-mathematics/00-front/02-f4-are-you-ready.md
source_hash: "bc892180"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ F1 Chứng minh và A1 Đại số tuyến tính. Bài có 15 câu hỏi. Hãy làm Câu 1 đến 9 và 12 đến 15 với bút chì, còn Câu 10 và 11 thì bằng cách đọc. Phần lớn mọi người cần khoảng 40 phút. Đáp án nằm ở cuối sách, trong @sec:f4-answers, và mỗi đáp án nêu tên mục của F1 hay A1 dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 1 đến 11 cần từ Chương 1 trở đi. Câu 12 đến 15 cần cho Chương 9.

## Mệnh đề và lượng từ

1. $(p \to q) \to (\neg q \to \neg p)$ có phải là một hằng đúng không? Hãy giải thích.
2. Hãy viết phủ định của mệnh đề “với mọi $\varepsilon > 0$ có một $N$ sao cho $|a_n| < \varepsilon$ với mọi $n \ge N$”, mà không có chữ “không” nào đứng trước một lượng từ.

## Chứng minh và quy nạp

3. Chứng minh rằng bình phương của một số nguyên lẻ là số lẻ.
4. Chứng minh bằng quy nạp rằng $1 + 3 + 5 + \dots + (2n - 1) = n^2$ với mọi số tự nhiên $n \ge 1$.
5. Giai thừa được định nghĩa bởi $0! = 1$ và $(n + 1)! = (n + 1) \cdot n!$. Hãy tính $4!$ từ định nghĩa này, từng bước một. Định lý nào của F1 nói rằng một định nghĩa như vậy cho đúng một hàm trên các số tự nhiên?

## Tập hợp, hàm số và quan hệ

6. Chứng minh rằng $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ với mọi tập hợp $A$, $B$ và $C$.
7. Cho $f : \mathbb{R} \to \mathbb{R}$ với $f(x) = x^2$. Hãy tìm ảnh $f([-1, 2])$ và nghịch ảnh $f^{-1}([1, 4])$. $f$ có phải là đơn ánh không?
8. Chứng minh rằng hợp của hai đơn ánh là một đơn ánh.
9. Trên các số nguyên, đặt $a \sim b$ khi 3 chia hết $a - b$. Chứng minh rằng $\sim$ là một quan hệ tương đương, và liệt kê các lớp tương đương của nó.

## Lean

10. Hãy đọc chứng minh này. Hãy nói bằng lời mỗi dòng tactic trong ba dòng của nó làm gì, và mục tiêu là gì sau dòng `constructor`.

```lean
example (p q : Prop) (hp : p) (hq : q) : p ∧ q := by
  constructor
  · exact hp
  · exact hq
```

11. Một tệp Lean có một định lý mà chứng minh là `sorry`. Tệp có biên dịch được không? Lệnh `#print axioms` in ra gì cho định lý này?

## Đại số tuyến tính

12. Chứng tỏ rằng tập các vectơ $(x, y, z)$ trong $\mathbb{R}^3$ với $x + y + z = 0$ là một không gian con. Hãy tìm một cơ sở của nó và số chiều của nó.
13. Hãy định nghĩa hạt nhân và ảnh của một ánh xạ tuyến tính $T : V \to W$. Chứng minh rằng hạt nhân là một không gian con của $V$.
14. Hãy phát biểu định lý hạng và số khuyết. Ánh xạ tuyến tính $T : \mathbb{R}^4 \to \mathbb{R}^2$ được cho bởi $T(x_1, x_2, x_3, x_4) = (x_1 + x_2, x_3 + x_4)$. Hãy tìm số chiều của hạt nhân và của ảnh của nó.
15. Hãy viết ma trận của ánh xạ tuyến tính $T(x, y) = (x + 2y, 3x)$ trong cơ sở chính tắc của $\mathbb{R}^2$. Sau đó viết ma trận của $T \circ T$.
