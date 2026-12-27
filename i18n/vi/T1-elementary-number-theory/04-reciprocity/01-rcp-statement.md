---
title: Luật và cách dùng
source: content/T1-elementary-number-theory/04-reciprocity/01-rcp-statement.md
source_hash: "de0fa32e"
translator: agent
reviewed_by: ""
---

Chương 3 tính $\left(\frac{a}{p}\right)$ bằng một lũy thừa của $a$. Việc đó tốn khoảng $2 \log_2 p$ phép nhân modulo $p$, và không cho ta biết gì về quy luật: với những số nguyên tố $p$ nào thì 3 là số chính phương? @fig:qres-pattern không cho thấy quy tắc rõ ràng nào theo hàng. Luật của mục này cho ra quy tắc đó.

::: theorem thm:rcp-reciprocity (Luật thuận nghịch bậc hai)
Cho $p$ và $q$ là hai số nguyên tố lẻ khác nhau. Khi đó
$$
\left(\frac{p}{q}\right) \left(\frac{q}{p}\right) = (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}}.
$$
Vậy $\left(\frac{q}{p}\right) = \left(\frac{p}{q}\right)$ khi $p \equiv 1$ hoặc $q \equiv 1 \pmod 4$, và $\left(\frac{q}{p}\right) = -\left(\frac{p}{q}\right)$ khi $p \equiv q \equiv 3 \pmod 4$.
:::

::: lean thm:rcp-reciprocity
:::

Phát biểu này là **luật thuận nghịch bậc hai**. Số mũ $\frac{p-1}{2} \cdot \frac{q-1}{2}$ lẻ khi và chỉ khi cả hai thừa số đều lẻ, tức là khi $p \equiv q \equiv 3 \pmod 4$. Điều này cho dạng thứ hai. @sec:rcp-lattice và @sec:rcp-gauss-proof chứng minh luật theo hai cách. Ở đây ta sử dụng nó. @fig:rcp-table cho thấy các ký hiệu $\left(\frac{p}{q}\right)$ với các số nguyên tố dưới 50: bảng đối xứng, trừ tại các cặp số nguyên tố $\equiv 3 \pmod 4$, ở đó nó đổi dấu.

::: figure fig:rcp-table {fig=t1-rcp-table width=0.75}
Ký hiệu $\left(\frac{p}{q}\right)$ với các số nguyên tố lẻ $p$ (hàng) và $q$ (cột) dưới 50: ô tối cho $+1$, ô sáng cho $-1$. Khi lấy đối xứng qua đường chéo, bảng giữ nguyên giá trị, trừ ở các ô có $p \equiv q \equiv 3 \pmod 4$ (có viền), ở đó giá trị thay đổi.
:::

Một dạng ngắn gọn thường có ích. Với một số nguyên tố lẻ $q$, đặt $q^* = (-1)^{(q-1)/2} q$, nên $q^* = q$ với $q \equiv 1 \pmod 4$ và $q^* = -q$ với $q \equiv 3 \pmod 4$. Khi đó $q^* \equiv 1 \pmod 4$ trong cả hai trường hợp, và
$$
\left(\frac{q^*}{p}\right) = \left(\frac{-1}{p}\right)^{\frac{q-1}{2}} \left(\frac{q}{p}\right) = (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}} \left(\frac{q}{p}\right) = \left(\frac{p}{q}\right).
$$

## Tính toán với luật

Để tính $\left(\frac{a}{p}\right)$, hãy rút gọn $a$ modulo $p$, phân tích nó ra thừa số, và dùng @prop:qres-multiplicative. Các thừa số $-1$ và $2$ được cho bởi @thm:qres-supplements. Với mỗi thừa số nguyên tố lẻ $q$, luật thay $\left(\frac{q}{p}\right)$ bằng $\pm\left(\frac{p}{q}\right)$, và $p$ có thể được rút gọn modulo số nhỏ hơn $q$. Lặp lại cho đến khi các số đủ nhỏ.

::: example ex:rcp-219
219 có là số chính phương modulo số nguyên tố 383 không? Ở đây $219 = 3 \cdot 73$. Vì $383 \equiv 3 \pmod 4$ và $3 \equiv 3 \pmod 4$, luật cho
$$
\left(\frac{3}{383}\right) = -\left(\frac{383}{3}\right) = -\left(\frac{2}{3}\right) = 1.
$$
Vì $73 \equiv 1 \pmod 4$, và $383 = 5 \cdot 73 + 18$,
$$
\left(\frac{73}{383}\right) = \left(\frac{383}{73}\right) = \left(\frac{18}{73}\right) = \left(\frac{2}{73}\right)\left(\frac{3}{73}\right)^2 = 1,
$$
vì $73 \equiv 1 \pmod 8$. Vậy $\left(\frac{219}{383}\right) = 1$, và 219 là số chính phương modulo 383. Luật không cho biết số nào là căn của nó; thuật toán Tonelli-Shanks tìm ra một căn.
:::

Phương pháp này cần các thừa số của $a$. @sec:rcp-jacobi loại bỏ nhu cầu này bằng ký hiệu Jacobi.

## Những số nguyên tố nhận a làm số chính phương

Luật biến một câu hỏi về $p$ modulo nhiều số thành một câu hỏi về $p$ modulo một số.

::: proposition prop:rcp-three-five (Khi nào 3 và 5 là số chính phương)
Cho $p$ là một số nguyên tố.

1. Với $p > 3$, $\left(\frac{3}{p}\right) = 1$ khi và chỉ khi $p \equiv \pm 1 \pmod{12}$.
2. Với $p \neq 2, 5$, $\left(\frac{5}{p}\right) = 1$ khi và chỉ khi $p \equiv \pm 1 \pmod 5$.
:::

::: proof
1. Vì $3^* = -3$, $\left(\frac{-3}{p}\right) = \left(\frac{p}{3}\right)$, bằng 1 khi và chỉ khi $p \equiv 1 \pmod 3$. Khi đó $\left(\frac{3}{p}\right) = \left(\frac{-1}{p}\right)\left(\frac{p}{3}\right)$. Giá trị này bằng 1 khi $p \equiv 1 \pmod 4$ và $p \equiv 1 \pmod 3$, hoặc $p \equiv 3 \pmod 4$ và $p \equiv 2 \pmod 3$. Theo định lý phần dư Trung Hoa, đó là $p \equiv 1$ và $p \equiv 11 \pmod{12}$.
2. Vì $5 \equiv 1 \pmod 4$, $\left(\frac{5}{p}\right) = \left(\frac{p}{5}\right)$. Các số chính phương modulo 5 là 1 và 4.
:::

Cùng lập luận đó dùng được cho mọi $a$. Viết $a$ dưới dạng $\pm 2^e q_1 \cdots q_r$ với các số nguyên tố lẻ $q_i$. Thừa số $\left(\frac{\pm 1}{p}\right)$ phụ thuộc vào $p$ modulo 4, thừa số $\left(\frac{2}{p}\right)$ phụ thuộc vào $p$ modulo 8, và $\left(\frac{q_i}{p}\right) = \left(\frac{-1}{p}\right)^{(q_i-1)/2} \left(\frac{p}{q_i}\right)$ phụ thuộc vào $p$ modulo $4 q_i$. Vậy $\left(\frac{a}{p}\right)$ chỉ phụ thuộc vào lớp của $p$ modulo $4|a|$. Euler tìm ra luật dưới dạng này, từ các bảng các số nguyên tố chia hết $x^2 - a$.

## Lịch sử

Euler tìm ra luật từ các bảng số vào những năm 1740, và phát biểu nó trong một bài báo in năm 1783. Legendre phát biểu nó năm 1785, và bằng ký hiệu của chính ông trong cuốn *Essai* năm 1798 [@legendre1798]. Các chứng minh của ông giả định những sự kiện về số nguyên tố trong cấp số cộng mà ông không chứng minh được. Gauss tự mình tìm ra luật khi còn là sinh viên. Ông chứng minh nó ngày 8 tháng 4 năm 1796, ở tuổi mười tám, và in chứng minh trong cuốn *Disquisitiones Arithmeticae* năm 1801 [@gauss1801], ở đó ông gọi nó là định lý cơ bản. Ông đưa ra một chứng minh thứ hai trong cùng cuốn sách, và sáu chứng minh nữa trong những năm sau.

@fig:rcp-history cho thấy một số chứng minh. Chứng minh của Eisenstein năm 1844 [@eisenstein1844] là chứng minh với các điểm nguyên trong @sec:rcp-lattice. Chứng minh bằng tổng Gauss trong @sec:rcp-gauss-proof theo ý tưởng của các chứng minh thứ tư và thứ sáu của Gauss. Cuốn sách năm 2000 của Lemmermeyer liệt kê 196 chứng minh đã công bố [@lemmermeyer2000], và danh sách của ông vượt quá 300 vào năm 2015. Nhiều chứng minh trong số đó chỉ khác nhau một chút, nhưng luật vẫn tiếp tục thu hút những ý tưởng mới. Các tổng quát hóa của nó cho các lũy thừa bậc cao hơn và cho các trường số dẫn tới lý thuyết trường lớp của thế kỷ hai mươi.

::: figure fig:rcp-history {fig=t1-rcp-history width=0.95}
Một trục thời gian của luật thuận nghịch bậc hai, từ phát biểu của Euler đến con số đếm các chứng minh của Lemmermeyer.
:::

::: check chk:rcp-statement
1. Hãy tính $\left(\frac{13}{17}\right)$, $\left(\frac{7}{19}\right)$ và $\left(\frac{-46}{17}\right)$ bằng luật.
2. 30 có là số chính phương modulo số nguyên tố 71 không?
3. Với những số nguyên tố $p$ nào thì $-3$ là số chính phương modulo $p$? Hãy cho câu trả lời dưới dạng một lớp của $p$.
:::
