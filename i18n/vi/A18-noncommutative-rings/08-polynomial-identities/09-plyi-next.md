---
title: "Tiếp theo là gì"
source: content/A18-noncommutative-rings/08-polynomial-identities/09-plyi-next.md
source_hash: "edb711e5"
translator: agent
reviewed_by: ""
---

Các đồng nhất thức của một đại số tạo thành một tập lớn có cấu trúc. Hai định lý mô tả tập này: một cơ sở hữu hạn trong đặc số $0$, và sự tăng trưởng của phần đa tuyến tính của tập này.

## Mọi đồng nhất thức cùng một lúc

Cho $A$ là một $k$-đại số, và cho $\operatorname{Id}(A)$ là tập các $f \in k\langle X \rangle$ sao cho $f(a_1, \dots, a_n) = 0$ với mọi $a_i \in A$, cùng với $0$. Tập này là một iđêan của $k\langle X \rangle$. Tập này cũng đóng với các phép thế: nếu $f \in \operatorname{Id}(A)$, thì việc thay mỗi biến $x_i$ của $f$ bằng một đa thức $g_i$ cho một phần tử của $\operatorname{Id}(A)$. Ta gọi một iđêan có tính chất này là một T-iđêan. Một tập $\mathcal{B} \subseteq \operatorname{Id}(A)$ là một cơ sở của các đồng nhất thức của $A$ nếu $\operatorname{Id}(A)$ là T-iđêan nhỏ nhất chứa $\mathcal{B}$. Theo ngôn ngữ của [@drensky2026, Definitions 1.3 and 1.5], các đại số thỏa mọi đồng nhất thức trong $\mathcal{B}$ tạo thành một đa tạp, và $\mathcal{B}$ là một cơ sở của đa tạp đó.

Với $M_2(k)$, ta đã gặp các đồng nhất thức $s_4$ và @eq:plyi-wagner. Câu hỏi liệu mọi T-iđêan có một cơ sở hữu hạn hay không là bài toán Specht. Kemer đã trả lời câu hỏi này cho các đại số kết hợp trên một trường có đặc số $0$: mọi đa tạp các đại số kết hợp đều có một cơ sở hữu hạn của các đồng nhất thức đa thức của nó [@drensky2026, Theorem 4.15]. Trong đặc số dương, điều này sai: có những đa tạp các đại số kết hợp không có cơ sở hữu hạn nào [@drensky2026, Section 9].

## Sự tăng trưởng

Cho $k$ có đặc số $0$. Các đa thức đa tuyến tính bậc $n$ theo $x_1, \dots, x_n$ tạo thành một không gian $P_n$ có chiều $n!$, với cơ sở $x_{\sigma(1)} \cdots x_{\sigma(n)}$. Đối chiều $c_n(A)$ là chiều của $P_n / (P_n \cap \operatorname{Id}(A))$. Với một PI-đại số, dãy $c_n(A)$ bị chặn bởi một hàm mũ của $n$ [@repovszaicev2020]. Amitsur đã đưa ra giả thuyết rằng với một PI-đại số kết hợp, giới hạn của $\sqrt[n]{c_n(A)}$ tồn tại và là một số nguyên không âm. Giambruno và Zaicev đã chứng minh giả thuyết này. Số nguyên này là PI-số mũ của $A$ [@repovszaicev2020].

Với $A = M_2(\mathbb{Q})$ và $n = 4$, không gian $P_4 \cap \operatorname{Id}(A)$ được sinh bởi $s_4$ (@exr:plyi-compute). Vậy $c_4(M_2(\mathbb{Q})) = 24 - 1 = 23$.

## Chương tiếp theo

Theo @thm:plyi-kaplansky, một PI-đại số nguyên thủy là một đại số ma trận trên một vành chia có chiều hữu hạn trên tâm của nó. Chương 9 tìm những đa thức có giá trị trên $M_n(k)$ nằm trong tâm, và dùng chúng để chứng minh định lý Posner về các PI-đại số nguyên tố.

## Các câu hỏi mở

Bài toán Specht cho các đại số Lie còn mở. Trên một trường có đặc số $0$, mọi đa tạp các đại số Lie có một cơ sở hữu hạn của các đồng nhất thức của nó không? Một bài tổng quan, đăng dưới dạng bản thảo vào tháng 2 năm 2026 và sửa lại vào tháng 9 năm 2026, liệt kê câu hỏi này là còn mở [@drensky2026]; bài này chưa qua phản biện. Vào tháng 12 năm 2026, chúng tôi chưa biết câu trả lời nào.

Với $n$ tổng quát, bậc nhỏ nhất của một đa thức tâm của $M_n(k)$ chưa được biết. Một đa thức tâm của $M_n(k)$ là một đa thức có hạng tử tự do bằng $0$, có các giá trị là ma trận vô hướng và không là một đồng nhất thức của $M_n(k)$. @thm:plyi-amitsur-levitzki cho bậc nhỏ nhất $2n$ của một đồng nhất thức. Về các đa thức tâm, Procesi viết rằng ngay cả các đa thức có bậc nhỏ nhất cũng chưa được biết trong trường hợp tổng quát [@procesi2014b]. Vào tháng 12 năm 2026, chúng tôi chưa biết câu trả lời nào.

::: check chk:plyi-next

1. Chỉ ra rằng $\operatorname{Id}(A)$ là một iđêan của $k\langle X \rangle$.
2. Vì sao $c_n(A) = n!$ với đại số tự do $A = k\langle x_1, x_2, \dots \rangle$, và $c_n(A) = 1$ với một đại số giao hoán có đơn vị $A \neq 0$?
3. Chỉ ra rằng $c_n(A) = 0$ với mọi $n \geq 1$ khi và chỉ khi $A$ thỏa $x_1$, tức là $A = 0$.
:::
