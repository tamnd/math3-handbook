---
title: Bạn đã sẵn sàng chưa?
source: content/F2-logic/00-front/02-f2-are-you-ready.md
source_hash: "812c8547"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ F1 Chứng minh. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 40 phút. Đáp án nằm ở cuối sách, trong @sec:f2-answers, và mỗi đáp án nêu tên mục của F1 dạy kỹ năng đó. Các câu hỏi dùng ký hiệu của F1, với $\Rightarrow$ cho “kéo theo” và T và F cho các giá trị chân lý.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 1 đến 3 và 7 đến 10 cần từ Chương 1 trở đi. Câu 4 đến 6 cần cho Chương 5 và 6. Câu 11 cần cho Chương 2 và 7, câu 12 đến 14 cần cho Chương 4, 7, 8 và 11, còn câu 15 cần cho Chương 10.

## Mệnh đề

1. Lập bảng chân trị của $((p \Rightarrow q) \wedge (q \Rightarrow r)) \Rightarrow (p \Rightarrow r)$. Nó có phải là một hằng đúng không?
2. Chứng minh rằng $p \Rightarrow q$ và $\neg q \Rightarrow \neg p$ tương đương logic, còn $p \Rightarrow q$ và $q \Rightarrow p$ thì không. Rồi viết mệnh đề phản đảo của “nếu $n^2$ chẵn thì $n$ chẵn”.
3. Viết một mệnh đề chỉ dùng $p$, $q$, $\neg$ và $\wedge$ và tương đương logic với $p \vee q$. Làm tương tự cho $p \Rightarrow q$.

## Lượng từ

4. Viết phủ định của $\forall \varepsilon > 0 \; \exists \delta > 0 \; \forall x \; (|x| < \delta \Rightarrow |f(x)| < \varepsilon)$, với $\neg$ được chuyển vào trong cho tới khi nó chỉ đứng trước một vị từ, hoặc không còn nữa.
5. Trên miền $\mathbb{N}$, mệnh đề nào trong hai mệnh đề $\forall x \, \exists y \, (x < y)$ và $\exists y \, \forall x \, (x < y)$ là đúng? Hãy nêu lý do cho mỗi câu trả lời, và nói vì sao thứ tự của các lượng từ là quan trọng.
6. Cho $P(x)$ và $Q(y)$ là các vị từ trên một miền có ít nhất một đối tượng, và cho $S$ là một mệnh đề trong đó $x$ không xuất hiện. Chứng minh rằng $(\exists x \, P(x)) \Rightarrow S$ và $\forall x \, (P(x) \Rightarrow S)$ có cùng giá trị chân lý. Rồi tìm một mệnh đề ở dạng prenex, với mọi lượng từ đứng ở đầu, có cùng giá trị chân lý với $\exists x \, P(x) \Rightarrow \forall y \, Q(y)$.

## Chứng minh

7. Chứng minh bằng cách xét trường hợp rằng $n^2 + n$ chẵn với mọi số nguyên $n$. Rồi chứng minh bằng phản chứng rằng không có số hữu tỉ dương nhỏ nhất.

## Quy nạp và đệ quy

8. Chứng minh bằng quy nạp rằng $1 + 2 + 4 + \dots + 2^{n-1} = 2^n - 1$ với mọi $n \ge 1$.
9. Cho $a_1 = 1$, $a_2 = 3$ và $a_n = a_{n-1} + 2a_{n-2}$ với $n \ge 3$. Chứng minh bằng quy nạp mạnh rằng $a_n = (2^{n+1} + (-1)^n)/3$ với mọi $n \ge 1$.
10. Cho $f(0) = 1$ và $f(n + 1) = 2f(n) + 1$ với mọi $n \in \mathbb{N}$. Tính $f(4)$, và chứng minh rằng $f(n) = 2^{n+1} - 1$ với mọi $n$. Định lý nào của F1 nói rằng hai phương trình này xác định đúng một hàm $f : \mathbb{N} \to \mathbb{N}$?

## Quan hệ

11. Trên $\mathbb{Z}$, cho $a \sim b$ khi 4 chia hết $a - b$. Chứng minh rằng $\sim$ là một quan hệ tương đương. Quy tắc $[a] \mapsto [a^2]$ có phải là một hàm xác định tốt từ tập thương $\mathbb{Z}/{\sim}$ vào chính nó không? Quy tắc $[a] \mapsto$ (số dư của $a$ khi chia cho 8) có phải là một hàm xác định tốt từ $\mathbb{Z}/{\sim}$ vào $\mathbb{N}$ không? Hãy nêu lý do cho mỗi câu trả lời.

## Tập đếm được và tập không đếm được

12. Với mỗi $n \ge 1$, cho $A_n = \{m/n : m \in \mathbb{Z}\}$. Chứng minh rằng mỗi $A_n$ là đếm được, và kết luận rằng $\mathbb{Q}$ là đếm được.
13. Cho $\Sigma$ là một tập ký hiệu đếm được. Chứng minh rằng tập mọi xâu hữu hạn gồm các ký hiệu của $\Sigma$ là đếm được. Kết luận rằng có đếm được các mệnh đề dựng từ các chữ $p_0, p_1, p_2, \dots$ với $\neg$, $\wedge$, $\vee$, $\Rightarrow$ và các dấu ngoặc.
14. Chứng minh rằng tập mọi hàm từ $\mathbb{N}$ vào $\{0, 1\}$ là không đếm được. Dùng câu 13 để chỉ ra rằng có một tập số tự nhiên không được mô tả bởi xâu hữu hạn nào gồm các ký hiệu của một tập đếm được $\Sigma$.

## Các số tự nhiên

15. Cho $E = \{0, 2, 4, \dots\}$ là tập các số tự nhiên chẵn, với $z = 0$ và $s(n) = n + 2$. $(E, z, s)$ có phải là một hệ Peano không? Rồi cho $a$ là một đối tượng không phải số tự nhiên, cho $P = \mathbb{N} \cup \{a\}$ và $z = 0$, và cho $s(n) = n + 1$ với $n \in \mathbb{N}$ và $s(a) = a$. Điều kiện nào trong ba điều kiện của một hệ Peano đúng với $(P, z, s)$, và điều kiện nào không đúng?
