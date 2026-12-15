---
title: Bài toán đàn gia súc của Archimedes
source: content/T1-elementary-number-theory/08-pell/07-pell-cattle.md
source_hash: "1557e0e4"
translator: agent
reviewed_by: ""
---

Năm 1773, Lessing công bố một bài thơ Hy Lạp mà ông tìm thấy trong thư viện ở Wolfenbüttel [@lenstra2002]. Trong 22 cặp câu thơ bi ca, gửi Eratosthenes, bài thơ hỏi số gia súc của thần Mặt Trời. Ngày nay nó thường được xem là của Archimedes. Đáp số của nó là một nghiệm của một phương trình Pell, và mục này đi theo trình bày của Lenstra [@lenstra2002].

## Các điều kiện

Có bốn đàn bò đực: trắng, đen, đốm và nâu, với $W$, $X$, $Y$ và $Z$ con. Số bò cái cùng các màu đó là $w$, $x$, $y$ và $z$. Bảy điều kiện đầu tiên là tuyến tính:
$$
\begin{aligned} W &= \left(\tfrac12 + \tfrac13\right) X + Z, & X &= \left(\tfrac14 + \tfrac15\right) Y + Z, & Y &= \left(\tfrac16 + \tfrac17\right) W + Z, \\ w &= \left(\tfrac13 + \tfrac14\right)(X + x), & x &= \left(\tfrac14 + \tfrac15\right)(Y + y), \\ y &= \left(\tfrac15 + \tfrac16\right)(Z + z), & z &= \left(\tfrac16 + \tfrac17\right)(W + w). \end{aligned}
$$
Số bò đực thỏa mãn ba điều kiện đầu tiên khi và chỉ khi $(W, X, Y, Z) = m(2226, 1602, 1580, 891)$ với một số nguyên dương $m$. Khi đó số bò cái là các số nguyên khi và chỉ khi $4657 \mid m$. Với $m = 4657 l$, số bò cái là $l(7206360, 4893246, 3515820, 5439213)$. Bài thơ nói rằng ai giải được đến đây là người có năng lực nhưng chưa phải là người thông thái.

Để thông thái, cần thêm hai điều kiện: $W + X$ là một số chính phương, và $Y + Z$ là một số tam giác. Ở đây $W + X = 4657 \cdot 3828 \, l$ và $4657 \cdot 3828 = 2^2 \cdot 3 \cdot 11 \cdot 29 \cdot 4657$. Vậy $W + X$ là số chính phương khi và chỉ khi $l = a t^2$ với $a = 3 \cdot 11 \cdot 29 \cdot 4657$ và một số nguyên $t$. Một số $T$ là số tam giác khi và chỉ khi $8T + 1$ là số chính phương. Với $T = Y + Z = 4657 \cdot 2471 \, l$, điều này trở thành
$$
h^2 - D t^2 = 1, \qquad D = 2 \cdot 3 \cdot 7 \cdot 11 \cdot 29 \cdot 353 \cdot (2 \cdot 4657)^2 = 410286423278424 .
$$
Theo @thm:pell-existence, bài toán có vô hạn nghiệm.

## Độ lớn của đáp số

Chu kỳ của $\sqrt D$ có độ dài 203254, nên @alg:pell-fundamental nằm ngoài khả năng tính bằng tay. Năm 1880, Amthor dùng nhân tử chính phương của $D$. Viết $D = D_0 \cdot 9314^2$ với $D_0 = 4729494$. Chu kỳ của $\sqrt{D_0}$ chỉ có độ dài 92, và nó cho nghiệm cơ bản $u$ của $x^2 - D_0 y^2 = 1$, một số nguyên có 45 chữ số. Một nghiệm $u^n = h + 9314 t\sqrt{D_0}$ là nghiệm của phương trình đàn gia súc khi và chỉ khi $9314$ chia hết hệ số của $\sqrt{D_0}$. Số $n$ nhỏ nhất như vậy là 2329 [@lenstra2002].

Vậy $h$ nhỏ nhất có 103273 chữ số, và số gia súc nhỏ nhất là $50389082 \, a t^2$. Amthor tìm ra rằng nó có 206545 chữ số. Ông cho bốn chữ số đầu của nó là 7766, nhưng chữ số thứ tư sai. Toàn bộ số này được tính lần đầu năm 1965 bởi Williams, German và Zarnke tại Đại học Waterloo [@williams1965]. Nó bắt đầu bằng 77602714 và kết thúc bằng 55081800, và bản in của nó dài 47 trang [@lenstra2002].

Lenstra chỉ ra rằng đáp số có một dạng đóng ngắn gọn [@lenstra2002]. Với
$$
w = 300426607914281713365\sqrt{609} + 84129507677858393258\sqrt{7766},
$$
ta có $w^2 = u$, và nghiệm thứ $j$ có $l = k_j$ với
$$
k_j = \frac{\left(w^{4658 j} - w^{-4658 j}\right)^2}{368238304} .
$$
Tổng số gia súc trong nghiệm đó là $50389082 \, k_j$. Vậy một bài toán mà đáp số không thể viết ra trên một trang lại có một đáp số viết được trong hai dòng. Sự khác biệt giữa giải một phương trình và viết nghiệm của nó bằng các chữ số là chủ đề của bài tổng quan của Lenstra.

::: check chk:pell-cattle
1. Kiểm tra rằng $(W, X, Y, Z) = (2226, 1602, 1580, 891)$ thỏa mãn ba điều kiện về bò đực.
2. Vì sao $T$ là số tam giác khi và chỉ khi $8T + 1$ là số chính phương?
3. Kiểm tra rằng $609 \cdot 7766 = 4729494$.
:::
