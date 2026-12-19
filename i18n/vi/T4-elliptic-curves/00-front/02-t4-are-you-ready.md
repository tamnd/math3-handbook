---
title: Bạn đã sẵn sàng chưa?
source: content/T4-elliptic-curves/00-front/02-t4-are-you-ready.md
source_hash: "e9dc1ce6"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ T1 Lý thuyết số sơ cấp, A5 Lý thuyết Galois và N5 Giải tích phức, với một câu hỏi từ A3 Nhóm. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:t4-answers, và mỗi đáp án nêu tên mục của T1, A3, A5 hoặc N5 dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 3, 4, 9 và 10 cần từ Chương 1 trở đi. Câu 1, 2 và 5 cần cho Chương 3, 5 và 6, và Câu 6 và 11 cần cho Chương 4 và 5. Câu 7 và 8 cần cho Chương 6 và 7, và Câu 12 đến 15 cần cho Chương 8 đến 10.

## Lý thuyết số

1. 3 có là số chính phương modulo 7 không? Hãy trả lời bằng cách liệt kê các số chính phương modulo 7. Rồi kiểm tra câu trả lời bằng tiêu chuẩn Euler và bằng luật thuận nghịch bậc hai.
2. Tìm các căn bậc hai của 2 modulo 7. Hãy nâng một trong số chúng thành một căn bậc hai của 2 modulo 49 bằng bổ đề Hensel.
3. Hãy phác thảo chứng minh bằng phương pháp xuống thang của Fermat rằng $x^4 + y^4 = z^2$ không có nghiệm nguyên dương. Số nguyên dương nào nhỏ đi ở mỗi bước?
4. Vẽ đường thẳng qua $(-1, 0)$ với hệ số góc $t$, và tìm giao điểm thứ hai của nó với đường tròn $x^2 + y^2 = 1$. Bạn được điểm hữu tỉ nào khi $t = 1/2$?
5. Tìm cấp của 2 modulo 11. 2 có là căn nguyên thủy modulo 11 không?

## Đại số

6. Một nhóm abel có các phần tử sinh $a$, $b$ và $c$ và các hệ thức $4a + 6b = 0$ và $6a + 4b = 0$. Hãy viết nó thành một tổng trực tiếp của các nhóm cyclic. Hạng của nó và cấp của nhóm con xoắn của nó là bao nhiêu?
7. Chứng minh rằng $\mathbb{F}_9 = \mathbb{F}_3[x]/(x^2 + 1)$ là một trường. Viết $i$ cho lớp của $x$, và tìm cấp của $1 + i$ trong nhóm $\mathbb{F}_9^\times$.
8. Chứng minh rằng ánh xạ Frobenius $a \mapsto a^3$ của $\mathbb{F}_9$ biến $a + bi$ thành $a - bi$. Nhóm Galois của $\mathbb{F}_9$ trên $\mathbb{F}_3$ là gì, và trường mà nó giữ cố định là trường nào?
9. Tìm biệt thức của $x^3 - x$ từ các nghiệm của nó. Hãy kiểm tra lại bằng công thức $-4p^3 - 27q^2$ cho biệt thức của $x^3 + px + q$.
10. Tìm bậc $[\mathbb{Q}(\sqrt2, \sqrt3) : \mathbb{Q}]$ và một cơ sở của $\mathbb{Q}(\sqrt2, \sqrt3)$ trên $\mathbb{Q}$.
11. Tìm trường phân rã của $x^3 - 2$ trên $\mathbb{Q}$, bậc của nó trên $\mathbb{Q}$, và nhóm Galois của nó.

## Hàm eliptic

12. Cho $\Lambda = \mathbb{Z} + \mathbb{Z}i$. Tìm diện tích của một hình bình hành cơ bản của $\Lambda$. $1 + 2i$ và $1 + 3i$ có cũng tạo thành một cơ sở của $\Lambda$ không?
13. Các cực điểm của hàm Weierstrass $\wp$ của một dàn nằm ở đâu, và cấp của chúng là bao nhiêu? Giải thích vì sao không có hàm eliptic nào có đúng một cực điểm trong một hình bình hành cơ bản với cực điểm đó là cực điểm đơn.
14. Tại những điểm nào của $\mathbb{C}$ nằm ngoài $\Lambda$ thì $\wp'$ triệt tiêu? Chứng minh rằng các giá trị của $\wp$ tại các điểm này là ba nghiệm của $4x^3 - g_2x - g_3$.
15. Giải thích vì sao $g_3 = 0$ với dàn $\mathbb{Z} + \mathbb{Z}i$. Rồi tìm bất biến j của nó, $j = 1728\, g_2^3/(g_2^3 - 27g_3^2)$.
