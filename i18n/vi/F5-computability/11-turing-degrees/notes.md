---
title: "Ghi chú"
source: content/F5-computability/11-turing-degrees/notes.md
source_hash: "56049294"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong bài giảng năm 1944, Post hỏi liệu có một tập c.e. không quyết định được nằm dưới $K$ hay không, và ông đưa ra các tập sáng tạo, đơn và siêu đơn trong quá trình tìm kiếm [@post1944]. Năm 1954 Kleene và Post định nghĩa các bậc Turing như một cấu trúc và dựng các bậc không so sánh được nằm dưới $\mathbf{0}'$ bằng các mở rộng hữu hạn [@kleenepost1954]. Năm 1955 Myhill chứng minh rằng các tập sáng tạo là đầy đủ $1$ và các tập tương đương $1$ thì đẳng cấu tính được [@myhill1955]. Muchnik năm 1956 và Friedberg năm 1957 trả lời bài toán Post một cách độc lập bằng phương pháp ưu tiên [@muchnik1956; @friedberg1957]. Sacks chứng minh định lý tách năm 1963 và định lý trù mật năm 1964 [@sacks1963; @sacks1964]. Lachlan và Yates tìm ra các cặp cực tiểu một cách độc lập năm 1966 [@lachlan1966; @yates1966].

## Đi tiếp từ đây

Chương 12 gặp các xâu không nén được, tập của chúng là đối c.e. nhưng không quyết định được. Chương 13 chỉ ra rằng mọi tập c.e. là tập các tham số $a$ mà với chúng $p(a, x_1, \dots, x_k) = 0$ có nghiệm trong các số tự nhiên, với một đa thức $p$ nào đó. Vậy các bậc của chương này xuất hiện trong lý thuyết số. Phương pháp tổn thương vô hạn và cấu trúc của các bậc c.e. thuộc về tập sách sau đại học về tính toán được.

## Sách khác

[@rogers1967] trình bày chi tiết các bậc m, các tập sáng tạo và các định lý của Myhill. [@odifreddi1989] bao quát các quan hệ khả quy nằm giữa m và $T$. [@soare1987] và [@soare2016] phát triển phương pháp ưu tiên từ tổn thương hữu hạn tới định lý trù mật. [@mathlib2026] có `TuringDegree` với thứ tự bộ phận `TuringDegree.instPartialOrder`, `TuringEquivalent`, và `partrec_iff_forall_turingReducible`. Nó cũng có `ManyOneEquiv` và `ManyOneDegree`, với phép nối là phép cộng và `ManyOneDegree.add_le`.
