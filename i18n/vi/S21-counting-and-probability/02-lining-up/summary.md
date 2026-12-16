---
title: Tóm tắt
source: content/S21-counting-and-probability/02-lining-up/summary.md
source_hash: "572d5364"
translator: agent
reviewed_by: ""
---

1. Ở đầu chương, mười người khách có thể ngồi thành hàng theo $10! = 3\,628\,800$ thứ tự.
2. Một hoán vị của một tập gồm $n$ đồ vật là một danh sách gồm tất cả các đồ vật của tập, mỗi đồ vật đúng một lần. Có $n! = n (n - 1) \cdots 2 \cdot 1$ hoán vị (@thm:pmn-orders).
3. Giai thừa thỏa mãn $n! = n \cdot (n - 1)!$, và $0! = 1$ (@prop:pmn-step). Hãy giản ước các thừa số chung trước khi tính một thương của các giai thừa.
4. Một chỉnh hợp chập $k$ của $n$ đồ vật là một danh sách gồm $k$ đồ vật khác nhau theo thứ tự. Có $n (n - 1) \cdots (n - k + 1) = \frac{n!}{(n - k)!}$ chỉnh hợp như vậy (@thm:pmn-some). Chỉ dùng chỉnh hợp khi thứ tự là quan trọng.
5. Các đồ vật phải ở cạnh nhau tạo thành một khối. Sắp xếp các khối, rồi sắp xếp các đồ vật bên trong mỗi khối.
6. Với $n_1, \dots, n_r$ đồ vật bằng nhau thuộc $r$ loại, có $\frac{n!}{n_1! \cdots n_r!}$ hoán vị khác nhau (@thm:pmn-repeats). BANANA có 60 hoán vị như vậy. Hãy gắn nhãn cho các đồ vật bằng nhau, đếm, rồi chia.
7. Ở một bàn tròn, $n$ người có $(n - 1)!$ cách ngồi (@thm:pmn-circle). Cố định một người và sắp xếp những người còn lại.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $n!$ | $n$ giai thừa, tích $n (n - 1) \cdots 2 \cdot 1$, với $0! = 1$ | @sec:pmn-factorial |
