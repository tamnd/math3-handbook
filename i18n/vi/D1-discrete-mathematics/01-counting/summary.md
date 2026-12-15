---
title: Tóm tắt
source: content/D1-discrete-mathematics/01-counting/summary.md
source_hash: "14fed16b"
translator: agent
reviewed_by: ""
---

- Một tập hữu hạn $A$ có $n$ phần tử khi có một song ánh từ $[n] = \{1, \dots, n\}$ tới $A$ (@def:finite-count). Song ánh bảo toàn số phần tử (@prop:cnt-same-size), và đây là nền tảng của mọi phép đếm trong chương.
- Quy tắc cộng: số phần tử của hợp các tập hữu hạn rời nhau bằng tổng số phần tử của chúng (@thm:sum-rule). Quy tắc phần bù đếm những gì một tập bỏ ra ngoài. Các trường hợp chồng lên nhau và các trường hợp bị bỏ sót là hai lỗi thường gặp.
- Quy tắc nhân: $\lvert A \times B \rvert = \lvert A \rvert \cdot \lvert B \rvert$, và ở dạng tổng quát, một dãy $k$ lựa chọn, trong đó lựa chọn thứ $i$ luôn có $n_i$ khả năng, cho $n_1 n_2 \cdots n_k$ kết quả (@thm:product-rule).
- Một từ độ dài $k$ trên bảng chữ cái $A$ là một phần tử của $A^k$ (@def:word). Có $n^k$ từ độ dài $k$ trên $n$ chữ cái, và có $\lvert B \rvert^{\lvert A \rvert}$ hàm từ $A$ tới $B$ (@thm:count-functions).
- Một tập $n$ phần tử có $2^n$ tập con (@thm:count-subsets), nhờ song ánh giữa các tập con và các từ nhị phân. Một chương trình liệt kê chúng bằng cách đếm từ 0 đến $2^n - 1$ ở dạng nhị phân (@alg:enumerate-subsets).
- Một chứng minh song ánh chỉ ra hai tập có cùng số phần tử bằng một song ánh giữa chúng. Phép đảo phần tử 1 chỉ ra rằng $[n]$ có số tập con chẵn bằng số tập con lẻ (@prop:cnt-even-odd).
- Đếm bằng hai cách là đếm một tập các cặp theo hàng và theo cột, và hai tổng bằng nhau (@thm:double-counting). Luôn gọi tên tập mà cả hai vế cùng đếm.
- Phép đếm bắt tay: tổng các bậc bằng hai lần số cái bắt tay (@prop:handshake-count), nên số người có số đếm lẻ là số chẵn.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $[n]$ | tập $\{1, 2, \dots, n\}$ gồm $n$ số nguyên dương đầu tiên | @sec:what-counting-means |
| $\lvert A \rvert$ | số phần tử của một tập hữu hạn $A$ | @sec:what-counting-means |
| $A^{k}$ | tập các từ độ dài $k$ trên bảng chữ cái $A$ | @sec:functions-subsets-words |
| $B^{A}$ | tập các hàm từ $A$ tới $B$ | @sec:functions-subsets-words |
| $\chi_{S}$ | hàm chỉ thị của một tập con $S$, nhận giá trị 1 trên $S$ và 0 ngoài $S$ | @sec:functions-subsets-words |
| $\mathcal{P}(A)$ | tập lũy thừa của $A$, tức tập các tập con của nó | @sec:functions-subsets-words |
| $\lfloor x \rfloor$ | phần nguyên của $x$, số nguyên lớn nhất không vượt quá $x$ | @sec:double-counting |
| $\deg(p)$ | số cái bắt tay có chứa $p$ | @sec:handshake-count |
