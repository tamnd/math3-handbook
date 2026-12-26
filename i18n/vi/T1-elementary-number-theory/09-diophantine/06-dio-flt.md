---
title: Định lý lớn Fermat
source: content/T1-elementary-number-theory/09-diophantine/06-dio-flt.md
source_hash: "73ce9a4f"
translator: agent
reviewed_by: ""
---

Khoảng năm 1637, Fermat đọc bài toán của Diophantus yêu cầu tách một số chính phương thành tổng của hai số chính phương. Ở lề cuốn sách của mình, ông viết rằng một lập phương không thể tách thành hai lập phương, và không lũy thừa bậc cao hơn nào tách được thành hai lũy thừa cùng bậc. Ông nói thêm rằng ông có một chứng minh tuyệt diệu, mà lề sách quá hẹp để chứa. Con trai ông in ghi chú này trong một ấn bản Diophantus năm 1670 [@weil1984].

::: definition def:dio-flt (Định lý lớn Fermat)
**Định lý lớn Fermat** là khẳng định rằng với mọi số nguyên $n \geq 3$, phương trình $x^n + y^n = z^n$ không có nghiệm nguyên dương.
:::

::: lean def:dio-flt
:::

Không có chứng minh nào của Fermat cho $n$ tổng quát được biết đến. Chứng minh của ông cho $n = 4$ là phép xuống thang của @thm:dio-fermat-four. Theo @prop:dio-flt4, chỉ cần xét $n = 4$ và các số nguyên tố lẻ $n = p$. Nếu $p \mid n$, một nghiệm với $n$ cho một nghiệm với $p$, gồm $x^{n/p}$, $y^{n/p}$, $z^{n/p}$.

@fig:dio-flt-history cho thấy các bước chính trong 358 năm sau đó.

::: figure fig:dio-flt-history {fig=t1-dio-flt-history width=0.95}
Một trục thời gian của định lý lớn Fermat, không theo tỉ lệ. Trường hợp $n = 3$ của Euler nằm trong cuốn Algebra của ông [@euler1770], các số nguyên tố chính quy của Kummer trong [@kummer1850], và chứng minh cuối cùng trong [@wiles1995; @taylorwiles1995].
:::

## Từng số mũ riêng lẻ

Euler xử lý $n = 3$ trong cuốn Algebra năm 1770 [@euler1770]. Chứng minh của ông là một phép xuống thang trong các số dạng $a + b\sqrt{-3}$. Nó dùng, không kèm chứng minh, một sự kiện về các lập phương dạng này, và sự kiện đó cần tính phân tích duy nhất của các số nguyên của $\mathbb{Q}(\sqrt{-3})$. Sự kiện đó đúng, và lập luận của Euler có thể được hoàn thiện. Khoảng năm 1825, Dirichlet và Legendre giải quyết $n = 5$, và năm 1839 Lamé giải quyết $n = 7$. Mỗi số mũ mới cần những lập luận mới và dài hơn.

## Kummer và các số nguyên chia đường tròn

Với một số nguyên tố lẻ $p$, cho $\zeta \neq 1$ là một căn phức bậc $p$ của đơn vị. Khi đó
$$
x^p + y^p = (x + y)(x + \zeta y)(x + \zeta^2 y) \cdots (x + \zeta^{p - 1} y) .
$$
Nếu vành $\mathbb{Z}[\zeta]$ có tính phân tích duy nhất, một lập luận như lập luận của @prop:dio-mordell-minus-two sẽ đi được xa. Nhưng với $p = 23$ thì không. Kummer sửa lập luận bằng các số lý tưởng của ông. Năm 1850, ông chứng minh định lý cho mọi số nguyên tố chính quy $p$, tức là số nguyên tố không chia hết tử số nào của các số Bernoulli $B_2, B_4, \dots, B_{p-3}$ [@kummer1850]. Dưới 100, chỉ có 37, 59 và 67 là không chính quy. Các số lý tưởng của Kummer dẫn đến các iđêan của T2.

## Chứng minh của Wiles

Chứng minh cuối cùng đi qua các đường cong elliptic. Trong thập niên 1980, Frey gợi ý rằng một nghiệm $a^p + b^p = c^p$ sẽ cho đường cong $y^2 = x(x - a^p)(x + b^p)$, một đường cong quá kỳ lạ để có thể là modular. Ribet chứng minh rằng nó không thể là modular. Vậy định lý sẽ suy ra từ giả thuyết của Taniyama và Shimura rằng mọi đường cong elliptic trên $\mathbb{Q}$ đều là modular, áp dụng cho các đường cong nửa ổn định thuộc loại này.

Andrew Wiles công bố một chứng minh cho trường hợp này trong các bài giảng tại Cambridge vào tháng 6 năm 1993. Một lỗ hổng xuất hiện ở một bước. Cùng với Richard Taylor, ông lấp lỗ hổng đó năm 1994, và hai bài báo được công bố năm 1995 [@wiles1995; @taylorwiles1995]. T4 giới thiệu các đường cong elliptic, các dạng modular và đề cương của chứng minh.

## Ba số mũ khác nhau

Điều gì xảy ra khi ba số mũ có thể khác nhau? Đẳng thức $3^3 + 6^3 = 3^5$ là một ví dụ, và ở đó cả ba cơ số đều chia hết cho 3. *Giả thuyết Beal* nói rằng đây không phải là chuyện ngẫu nhiên: nếu $x^i + y^j = z^k$ với các số nguyên dương $x, y, z$ và các số mũ $i, j, k \geq 3$, thì có một số nguyên tố chia hết cả $x$, $y$ và $z$. Điều kiện về các số mũ là cần thiết, như $1 + 2^3 = 3^2$ cho thấy.

Giả thuyết này chứa định lý Fermat với $n \geq 3$. Nếu $x^n + y^n = z^n$ và một số nguyên tố $p$ chia hết cả ba số, thì $x/p$, $y/p$, $z/p$ là một nghiệm nhỏ hơn. Lặp lại việc này cho đến khi không còn ước nguyên tố chung nào, và điều đó mâu thuẫn với giả thuyết.

Tính đến tháng 12 năm 2026, chưa có chứng minh nào đã được bình duyệt. Một bản thảo của OpenAI, đề ngày 14 tháng 12 năm 2026, tuyên bố một chứng minh [@openai2026db]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó.

::: check chk:dio-flt
1. Chứng tỏ rằng một nghiệm của $x^6 + y^6 = z^6$ cho một nghiệm của $x^3 + y^3 = z^3$.
2. Phân tích $x^3 + y^3$ trên $\mathbb{Z}[\zeta]$ với $\zeta = (-1 + \sqrt{-3})/2$.
3. Những số mũ $n \leq 20$ nào được @prop:dio-flt4 giải quyết?
:::
