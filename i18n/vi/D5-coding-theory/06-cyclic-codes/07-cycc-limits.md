---
title: "Các đối xứng của mã cyclic"
source: content/D5-coding-theory/06-cyclic-codes/07-cycc-limits.md
source_hash: "cd178ca4"
translator: agent
reviewed_by: ""
---

Chương 2 đã định nghĩa nhóm tự đẳng cấu cho các mã nhị phân (@def:lcod-automorphism). Với $q > 2$, trong mục này ta chỉ dùng các hoán vị của các vị trí, không nhân thêm với vô hướng.

## Phép nhân vị trí

Với $u$ thỏa mãn $\gcd(u, n) = 1$, gọi $\mu_u$ là phép hoán vị chuyển chữ cái tại vị trí $i$ tới vị trí $ui$.

::: proposition prop:cycc-multiplier (Phép nhân vị trí) {lean="none: rests on thm:cycc-zeros"}
Cho $\gcd(n, q) = 1$, và cho $C$ là một mã cyclic độ dài $n$ trên $\mathbb{F}_q$ với tập xác định $T$.

1. Với $\gcd(u, n) = 1$, phép $\mu_u$ biến $C$ lên mã cyclic có tập xác định $u^{-1} T$.
2. Phép hoán vị $\mu_q$ biến $C$ lên chính nó.
3. Phép dịch vòng và $\mu_q$ sinh ra một nhóm gồm $n m$ hoán vị biến $C$ lên chính nó, trong đó $m$ là cấp của $q$ modulo $n$.
:::

::: proof
1. Đặt $c' = \mu_u(c)$. Như trong @eq:cycc-multiplier, $C'_j = C_{uj}$ với mọi $j$. Vậy $C'_j = 0$ với mọi $j \in u^{-1} T$ đúng khi $C_j = 0$ với mọi $j \in T$. Giờ hãy dùng phần 2 của @thm:cycc-zeros.
2. Tập $T$ là hợp của các lớp kề chia đường tròn, nên $q^{-1} T = T$.
3. Các ánh xạ $i \mapsto q^a i + b$ trên $\mathbb{Z}/n\mathbb{Z}$ đóng với phép hợp thành, và phép dịch vòng cùng $\mu_q$ sinh ra chúng. Ánh xạ xác định $b$, tức giá trị của nó tại 0, rồi xác định $q^a$ modulo $n$. Vậy có $n m$ ánh xạ như vậy.
:::

Viết theo đa thức, $\mu_q$ là ánh xạ $c(x) \mapsto c(x^q)$. Với $\mathcal{G}_{23}$ theo thứ tự cyclic của nó, điều này cho $23 \cdot 11 = 253$ tự đẳng cấu. Trong các mã thặng dư bậc hai, mỗi $\mu_u$ với $u \in Q$ là một tự đẳng cấu, vì $u^{-1} Q = Q$.

## Định lý Gleason và Prange

Một mã thặng dư bậc hai mở rộng có nhiều đối xứng hơn. Viết $\infty$ cho vị trí được thêm vào. Vị trí này chứa tổng của các chữ cái còn lại, nên mỗi từ của mã mở rộng có trọng số chẵn. Các vị trí giờ là $\mathbb{Z}/p\mathbb{Z} \cup \{\infty\}$.

::: proposition prop:cycc-gleason-prange (Gleason và Prange) {lean="none: the action of the projective special linear group on the extended quadratic residue codes is not in Mathlib; the proof is long"}
Cho $C$ là một mã thặng dư bậc hai nhị phân có độ dài nguyên tố $p$, và cho $a, b, c, d \in \mathbb{Z}/p\mathbb{Z}$ với $ad - bc = 1$. Khi đó phép hoán vị $i \mapsto (a i + b)/(c i + d)$ của các vị trí là một tự đẳng cấu của mã mở rộng $\widehat{C}$. Ở đây $\infty$ đi tới $a/c$, một vị trí $i$ với $ci + d = 0$ đi tới $\infty$, và với $c = 0$, vị trí $\infty$ được giữ cố định.
:::

Ta không chứng minh mệnh đề này. Một chứng minh có trong [@macwilliams1977, Chapter 16]. Với $c = 0$, các ánh xạ là $i \mapsto a^2 i + ab$, và chúng đến từ phép dịch vòng và từ $\mu_u$ với $u = a^2 \in Q$. Ánh xạ mới là $i \mapsto -1/i$. Với mười hai mã trong bảng của Mục 6.6, phép thử `TestResidue` áp dụng nó vào một cơ sở và xác nhận kết quả.

::: corollary cor:cycc-odd-distance (Khoảng cách tối thiểu là số lẻ) {lean="none: rests on prop:cycc-gleason-prange"}
Khoảng cách tối thiểu của một mã thặng dư bậc hai nhị phân là một số lẻ. Vậy @thm:cycc-square-root đúng với khoảng cách tối thiểu $d$.
:::

::: proof
Gọi $w$ là trọng số nhỏ nhất của một từ khác không của $\widehat{C}$. Số này chẵn. Các ánh xạ của @prop:cycc-gleason-prange có thể chuyển mỗi vị trí tới mọi vị trí khác. Một trong số chúng chuyển một chữ cái khác không của một từ như vậy tới vị trí $\infty$. Xóa chữ cái này, ta được một từ mã của $C$ có trọng số $w - 1$. Không có từ mã khác không nào của $C$ có trọng số nhỏ hơn, vì phép mở rộng tăng trọng số nhiều nhất 1. Vậy khoảng cách tối thiểu là $w - 1$.
:::

Với $p = 23$, các ánh xạ của @prop:cycc-gleason-prange tạo thành một nhóm có $23 (23^2 - 1)/2 = 6072$ phần tử. Nhóm tự đẳng cấu của $\mathcal{G}_{24}$ là nhóm Mathieu $M_{24}$ có $244823040$ phần tử [@macwilliams1977].

## Những gì còn mở và những gì tiếp theo

Các mã thặng dư bậc hai dài có tốc độ gần $1/2$, nhưng cận căn bậc hai chỉ cho $d/p$ vào khoảng $1/\sqrt{p}$, một đại lượng dần tới 0. Có những mã cyclic với độ dài dần tới vô cùng mà tốc độ và khoảng cách tương đối $d/n$ của chúng luôn lớn hơn một số dương nào đó không? Tính đến tháng 12 năm 2026, đây là một câu hỏi mở. Martínez-Pérez và Willems [@martinezperez2006] nghiên cứu câu hỏi này.

Chương này bỏ qua các mã cyclic có nghiệm lặp, tức khi $\gcd(n, q) > 1$. Các kết quả của Mục 6.2 và 6.3 vẫn đúng với chúng, trừ số đếm $2^s$, nhưng có thể không có lũy đẳng nào (@exr:cycc-repeated). Chương này cũng bỏ qua các cận từ các không điểm liên tiếp và việc giải mã, vốn có trong Chương 7 và 8.

## Bình phương modulo một số nguyên tố {#sec:cycc-link-t1 link=T1}

T1 nghiên cứu các [[quadratic-residue|thặng dư bậc hai]], những đối tượng đã cho các mã này tên gọi của chúng. Ở đó, tiêu chuẩn Euler và luật thuận nghịch bậc hai cho biết, với mọi cặp số nguyên tố $q$ và $p$, số $q$ có phải là một bình phương modulo $p$ hay không. Với $q = 3$, câu trả lời là $p \equiv \pm 1 \pmod{12}$, và $p = 11$ là trường hợp đầu tiên.

::: check chk:cycc-limits
1. Cho $C$ là một mã cyclic nhị phân độ dài 15. Có bao nhiêu tự đẳng cấu được cho bởi @prop:cycc-multiplier?
2. Với một mã cyclic nhị phân độ dài 7 có $T = \{1, 2, 4\}$, hãy tìm mã $\mu_3(C)$.
3. Mã mở rộng với $p = 47$ có trọng số nhỏ nhất 12. Khẳng định nào cho khoảng cách tối thiểu 11 của mã thặng dư bậc hai?
:::
