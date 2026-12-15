---
title: "Bài toán về phần và cái nguyên"
source: content/S5-fractions/11-fraction-stories/02-part-whole-stories.md
source_hash: "099e3db2"
translator: agent
reviewed_by: ""
---

Trong nhiều bài toán có một cái nguyên và một phần của nó. Bài toán cho ta biết hai trong ba điều: cái nguyên, phân số và phần. Ta tìm điều thứ ba. Ở @sec:read-draw-work-check ta đã biết cái nguyên và tìm phần. Bây giờ ta tìm cái nguyên.

## Tìm cái nguyên

Trong một lớp học, $\frac{2}{3}$ số học sinh là bạn gái. Có 18 bạn gái. Lớp học có bao nhiêu học sinh?

Mẫu số là 3, nên thanh cho cả lớp có 3 đơn vị. Các bạn gái là 2 đơn vị. Ta viết 18 ở dưới 2 đơn vị tô màu, và viết “?” ở trên cả thanh. Hãy nhìn @fig:fst-find-whole.

::: figure fig:fst-find-whole {fig=s5-story-find-whole width=0.7}
Cả lớp là 3 đơn vị bằng nhau. 2 đơn vị tô màu là 18 bạn gái, nên mỗi đơn vị là 9.
:::

Hai đơn vị là 18 học sinh, nên 1 đơn vị là $18 \div 2 = 9$ học sinh. Cả lớp là 3 đơn vị, nên lớp có $3 \times 9 = 27$ học sinh. Kiểm tra: $\frac{2}{3}$ của 27 là $2 \times 9 = 18$. Lớp học có 27 học sinh.

Ta có thể nói cách làm trong một dòng: chia phần cho tử số, rồi nhân với mẫu số.

::: proposition prop:fst-whole-from-part (Tìm cái nguyên từ một phần)
Nếu $\frac{a}{b}$ của một số là $p$, thì số đó là $p \div a \times b$.
:::

::: proof (Vì sao lại như vậy)
Vẽ số đó thành một thanh gồm $b$ đơn vị bằng nhau. $\frac{a}{b}$ của số đó là $a$ đơn vị, và bài toán nói rằng phần đó là $p$. Vậy một đơn vị là $p \div a$. Cả thanh là $b$ đơn vị, nên số đó là $(p \div a) \times b$. Trong @fig:fst-find-whole, $a = 2$, $b = 3$ và $p = 18$, nên số đó là $18 \div 2 \times 3 = 27$.
:::

Quy tắc này là phép chia của Chương 10: số đó là $p \div \frac{a}{b} = p \times \frac{b}{a}$. Thanh cho thấy vì sao. Nhưng trong một bài toán, hãy vẽ thanh trước. Thanh cho thấy số nào là $p$.

## Tìm cái nguyên từ phần còn lại

Đôi khi bài toán cho biết phần còn lại. Lan có một số hạt cườm. $\frac{3}{7}$ số hạt cườm màu đỏ, và 28 hạt cườm còn lại màu xanh. Lan có bao nhiêu hạt cườm?

Vẽ một thanh gồm 7 đơn vị, và tô màu 3 đơn vị cho các hạt cườm đỏ. Các hạt cườm xanh là 4 đơn vị còn lại. Viết 28 ở dưới 4 đơn vị đó. Hãy nhìn @fig:fst-rest.

::: figure fig:fst-rest {fig=s5-story-rest width=0.9}
Hạt cườm của Lan là 7 đơn vị bằng nhau. 3 đơn vị tô màu là hạt đỏ. 4 đơn vị còn lại là 28 hạt xanh.
:::

Bốn đơn vị là 28 hạt cườm, nên 1 đơn vị là $28 \div 4 = 7$ hạt cườm. Thanh là 7 đơn vị, nên Lan có $7 \times 7 = 49$ hạt cườm. Kiểm tra: $\frac{3}{7}$ của 49 là 21 hạt đỏ, và $49 - 21 = 28$ hạt xanh. Lan có 49 hạt cườm.

::: pitfall pit:fst-wrong-part (Số đó là phần nào?)
Trong bài toán về hạt cườm của Lan, số 28 là phần màu xanh, không phải phần màu đỏ. Phần màu xanh là $\frac{4}{7}$ số hạt cườm. Nếu bạn viết 28 ở dưới 3 đơn vị màu đỏ, kết quả sẽ sai. Trước khi viết một số lên thanh, hãy hỏi: số này thuộc về những đơn vị nào?
:::

::: example ex:fst-time (Một phần của một giờ)
Ben làm bài tập về nhà trong 45 phút. Đó là $\frac{3}{4}$ giờ. Hãy kiểm tra điều này bằng một thanh. Một giờ là 60 phút. Một thanh gồm 4 đơn vị cho 60 phút có 15 phút trong mỗi đơn vị. Ba đơn vị là 45 phút. Vậy 45 phút là $\frac{3}{4}$ giờ.
:::

::: check chk:fst-part-whole
1. Ben đã đọc $\frac{3}{5}$ cuốn sách của mình. Ben đã đọc 60 trang. Cuốn sách có bao nhiêu trang?
2. $\frac{1}{4}$ số cây trong một công viên là cây già. 36 cây còn lại là cây non. Công viên có bao nhiêu cây?
3. Dùng @prop:fst-whole-from-part: $\frac{5}{6}$ của một số là 40. Số đó là bao nhiêu?
:::
