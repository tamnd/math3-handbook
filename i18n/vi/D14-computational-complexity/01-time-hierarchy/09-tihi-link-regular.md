---
title: "Liên kết: một băng và các ngôn ngữ chính quy"
source: content/D14-computational-complexity/01-time-hierarchy/09-tihi-link-regular.md
source_hash: "c8ea67db"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của D2 Tổ hợp. Các chương sau không phụ thuộc vào mục này.

## Ít thời gian trên một băng {#sec:tihi-link-one-tape link=D2}

D2 Tổ hợp đếm các từ bằng [[finite-automaton|ôtômat hữu hạn]] (@def:tfm-automaton). Một máy như vậy đọc đầu vào của nó một lần từ trái sang phải và không có bộ nhớ nào ngoài các trạng thái. Các tập mà ôtômat hữu hạn quyết định là các [[regular-language|ngôn ngữ chính quy]]. Một ôtômat cần $n$ bước. Một máy một băng làm được gì với thời gian nhiều hơn một chút?

Không làm được gì hơn, như J. Hartmanis đã chứng minh năm 1968 [@hartmanis1968]. @exr:tihi-crossing dẫn bạn đi qua một chứng minh.

::: theorem thm:tihi-regular (Ít thời gian trên một băng) {lean="none: Mathlib chưa có các lớp thời gian"}
Nếu một máy một băng, với đầu vào được viết trên băng đó, quyết định $A$ trong thời gian $o(n \log n)$, thì $A$ là một ngôn ngữ chính quy.
:::

*Dãy vượt qua* tại một ranh giới giữa hai ô là danh sách các trạng thái của máy ở những lúc đầu đọc vượt qua ranh giới đó, theo thứ tự thời gian. F5 đã dùng các danh sách này cho cận dưới của mình với các xâu đối xứng. Nếu các dãy vượt qua tại hai ranh giới của một từ bằng nhau, ta có thể cắt bỏ phần nằm giữa hai ranh giới, và máy không nhận ra điều đó.

Thời gian là tổng độ dài của mọi dãy vượt qua. Nếu thời gian là $o(n \log n)$, nhiều dãy trong số đó ngắn đến mức có một dãy xuất hiện lặp đi lặp lại. Khi đó các phép cắt như vậy cho thấy mọi dãy vượt qua có độ dài bị chặn, và một ôtômat hữu hạn quyết định được $A$.

Cận này là tốt nhất có thể. Tập $\{ 0^k 1^k : k \geq 0 \}$ không chính quy, nhưng một máy một băng quyết định được tập này trong thời gian $O(n \log n)$. Máy kiểm tra rằng không có chữ số $0$ nào đứng sau một chữ số $1$, rồi quét qua từ nhiều lần. Trong mỗi lần quét, máy so sánh tính chẵn lẻ của số chữ số không và của số chữ số một còn lại, và cứ hai chữ số $0$ thì xóa một, cứ hai chữ số $1$ thì xóa một. Sau khoảng $\log n$ lần quét, không còn gì trên băng. Hai số ban đầu bằng nhau khi và chỉ khi mọi lần so sánh tính chẵn lẻ đều cho kết quả giống nhau.

Với một băng thứ hai, định lý này sai. Máy Pal2 của @sec:tihi-opening quyết định các xâu đối xứng trong $3n + 4$ bước, mà các xâu đối xứng không tạo thành một ngôn ngữ chính quy.

::: check chk:tihi-link-one-tape
1. Một máy một băng quyết định một tập không chính quy. Ta biết gì về thời gian $T(n)$ của máy này?
2. Máy cho tập $\{ 0^k 1^k : k \geq 0 \}$ cần bao nhiêu lần quét với $0^5 1^5$, nếu trong mỗi loại chữ cái, một lần quét xóa chữ cái thứ nhất rồi cứ cách một chữ cái lại xóa một chữ cái?
:::
