---
title: Dãy số thực
source: content/N1-calculus/02-sequences/01-seq-sequences.md
source_hash: "4767ba0c"
translator: agent
reviewed_by: ""
---

Một dãy số thực là một hàm từ tập các số nguyên dương vào $\mathbb{R}$ (F1, Chương 5). Ta viết $a_n$ cho giá trị của nó tại $n$, gọi $a_n$ là số hạng thứ $n$ và $n$ là chỉ số của nó, và viết cả dãy là $(a_n)$ hoặc $(a_n)_{n \ge 1}$. Đôi khi chỉ số bắt đầu từ 0, như trong $(r^n)_{n \ge 0}$; không điều gì trong chương này phụ thuộc vào chỉ số bắt đầu từ đâu.

## Ba cách cho một dãy

Ta có thể cho một dãy bằng công thức của số hạng thứ $n$, bằng một quy tắc tạo mỗi số hạng từ các số hạng đứng trước, hoặc bằng một mô tả.

::: example ex:seq-first-terms (Các số hạng đầu)
1. Công thức $a_n = (n + 1)/n$ cho $2, \tfrac32, \tfrac43, \tfrac54, \dots$.
2. Công thức $b_n = (-1)^n$ cho $-1, 1, -1, 1, \dots$. Dãy có vô số số hạng nhưng chỉ có hai giá trị.
3. Quy tắc $c_1 = 1$, $c_{n+1} = \tfrac12 (c_n + 2/c_n)$ cho $1, \tfrac32, \tfrac{17}{12}, \tfrac{577}{408}, \dots$. Đây là các xấp xỉ của Heron cho $\sqrt{2}$, mà Chương 3 sẽ nghiên cứu: $\tfrac{577}{408} = 1.4142156\dots$ đã đúng tới năm chữ số thập phân.
4. Mô tả “$d_n$ là $\sqrt{2}$ cắt bỏ sau $n$ chữ số thập phân” cho $1.4, 1.41, 1.414, 1.4142, \dots$. Ta biết từng số hạng, nhưng không có công thức theo $n$.
:::

Một quy tắc loại thứ ba là một hệ thức truy hồi, và F1, Chương 7 chỉ ra rằng nó xác định đúng một dãy. Một hệ thức truy hồi có thể dễ phát biểu nhưng khó giải: @exr:seq-golden-ratio và bài tập cuối cùng của chương thuộc loại này.

## Hai hình vẽ

@fig:seq-sequence-plot vẽ dãy $a_n = 1 + (-1)^{n+1}/n$ theo hai cách. Trên trục số, bạn thấy các số hạng nằm ở đâu, và thấy chúng dồn quanh 1. Trên đồ thị các điểm $(n, a_n)$, bạn còn thấy chúng xuất hiện theo thứ tự nào. Phần lớn các hình của chương này là đồ thị loại thứ hai.

::: pitfall pit:seq-not-a-set
Một dãy không phải là tập các giá trị của nó. Dãy $(-1)^n$ có tập giá trị $\{-1, 1\}$, và dãy $-1, 1, 1, 1, \dots$ cũng vậy. Đó là hai dãy khác nhau, và chỉ dãy thứ hai ổn định dần. Một dãy giữ thứ tự các số hạng của nó, và các số hạng có thể lặp lại.
:::

## Phần đuôi

Một dãy có ổn định dần hay không chỉ phụ thuộc vào các số hạng ở xa. Với một chỉ số $N$, **phần đuôi** của $(a_n)$ từ $N$ là dãy $a_N, a_{N+1}, a_{N+2}, \dots$. Nếu hai dãy trùng nhau kể từ một chỉ số nào đó, thì chúng có cùng các phần đuôi từ chỉ số đó. Mục tiếp theo định nghĩa giới hạn sao cho nó chỉ phụ thuộc vào phần đuôi. Khi đó bạn có thể sửa, thêm hoặc bỏ hữu hạn số hạng của một dãy mà không làm thay đổi giới hạn của nó (@rem:seq-tails).

::: check chk:seq-sequences
1. Viết năm số hạng đầu của $a_n = (-1)^n n/(n + 1)$.
2. Cho $c_1 = 2$ và $c_{n+1} = c_n^2 - 2 c_n + 2$. Tìm $c_2$, $c_3$ và $c_{10}$.
3. Cho hai dãy khác nhau có cùng tập giá trị $\{0, 1\}$.
:::
