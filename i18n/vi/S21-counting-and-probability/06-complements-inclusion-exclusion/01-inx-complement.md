---
title: "Tất cả trừ đi những gì bạn không muốn"
source: content/S21-counting-and-probability/06-complements-inclusion-exclusion/01-inx-complement.md
source_hash: "23737946"
translator: agent
reviewed_by: ""
---

Một chiếc điện thoại được khóa bằng một mã gồm 4 chữ số, từ 0000 đến 9999. Có bao nhiêu mã chứa ít nhất một chữ số 7? Đếm trực tiếp phải chia thành nhiều trường hợp: các mã có một chữ số 7, có hai chữ số 7, có ba chữ số 7 và có bốn chữ số 7, và trong mỗi trường hợp các chữ số 7 ở những vị trí khác nhau. Đếm theo chiều ngược lại thì ngắn. Một mã không có chữ số 7 có 9 lựa chọn cho mỗi chữ số, nên theo [[multiplication-principle]] có $9^4 = 6561$ mã như vậy. Tất cả các mã có $10^4 = 10\,000$ mã. Mỗi mã hoặc có chữ số 7 hoặc không có chữ số 7, nên số mã có ít nhất một chữ số 7 là
$$ 10\,000 - 6561 = 3439. $$

## Phần bù của một tập

Ta viết $|A|$ cho số phần tử của một tập hữu hạn $A$. Chẳng hạn, nếu $A = \{2, 4, 6, 8\}$ thì $|A| = 4$. Trong một bài toán đếm, tất cả các đối tượng của bài toán tạo thành một tập hữu hạn $U$, chẳng hạn tập tất cả các mã. Các đối tượng mà ta muốn tạo thành một tập con $A$ của $U$. Các đối tượng của $U$ không thuộc $A$ tạo thành phần bù của $A$, và ta viết nó là $A^c$. @fig:inx-complement vẽ một tập và phần bù của nó.

::: figure fig:inx-complement {fig=s21-inx-complement width=0.8}
Hình chữ nhật là tập $U$ của tất cả 10 000 mã. Hình tròn được tô màu là tập $A$ của các mã có ít nhất một chữ số 7. Phần còn lại của hình chữ nhật là phần bù $A^c$, gồm 6561 mã không có chữ số 7.
:::

::: proposition prop:inx-complement (Số phần tử của một phần bù)
Cho $A$ là một tập con của một tập hữu hạn $U$. Khi đó
$$ |A| = |U| - |A^c|. $$
:::

::: proof
Mỗi phần tử của $U$ hoặc thuộc $A$ hoặc thuộc $A^c$, và không phần tử nào thuộc cả hai. Vậy theo [[addition-principle]], $|U| = |A| + |A^c|$. Trừ $|A^c|$ ở cả hai vế.
:::

::: definition def:inx-complementary (Đếm phần bù)
Đếm một tập $A$ bằng cách đếm phần bù $A^c$ của nó và tính $|U| - |A^c|$ là **đếm phần bù**.
:::

Đếm phần bù có ích khi phần bù dễ đếm hơn chính tập đó. Những cụm từ như “ít nhất một”, “không phải tất cả” và “một số” là dấu hiệu của điều này. Tập “ít nhất một chữ số 7” có nhiều trường hợp, nhưng phần bù “không có chữ số 7” của nó chỉ có một trường hợp.

::: example ex:inx-repeat (Một chữ số lặp lại)
Có bao nhiêu số từ 100 đến 999 có ít nhất một chữ số lặp lại, chẳng hạn 717 hoặc 335?

Có $999 - 100 + 1 = 900$ số như vậy. Hãy đếm phần bù, tức là các số có ba chữ số khác nhau. Chữ số đầu tiên có 9 lựa chọn, từ 1 đến 9. Chữ số thứ hai có 9 lựa chọn: 10 chữ số trừ chữ số đầu tiên. Chữ số thứ ba có 8 lựa chọn. Vậy $9 \cdot 9 \cdot 8 = 648$ số có ba chữ số khác nhau, và $900 - 648 = 252$ số có một chữ số lặp lại.
:::

::: example ex:inx-committee (Một ban có nam)
Một câu lạc bộ có 6 nữ và 4 nam. Có bao nhiêu ban gồm 4 thành viên có ít nhất một nam?

Có tất cả $\binom{10}{4} = 210$ ban. Các ban không có nam gồm 4 nữ, và có $\binom{6}{4} = 15$ ban như vậy. Vậy $210 - 15 = 195$ ban có ít nhất một nam.
:::

## Đếm cùng một trường hợp hai lần

Một bộ bài trên tay là một tập gồm 5 lá bài từ một cỗ bài 52 lá. Có bao nhiêu bộ bài trên tay chứa ít nhất một lá át? Đếm phần bù cho đáp số ngay. Có tất cả $\binom{52}{5} = 2\,598\,960$ bộ bài trên tay. Một bộ không có lá át có 5 lá nằm trong 48 lá không phải át, nên có $\binom{48}{5} = 1\,712\,304$ bộ như vậy. Vậy
$$ \binom{52}{5} - \binom{48}{5} = 2\,598\,960 - 1\,712\,304 = 886\,656 $$
bộ bài trên tay có ít nhất một lá át.

::: pitfall pit:inx-double (Một lá át trước)
Lan đếm các bộ bài trên tay có ít nhất một lá át theo một cách khác. “Trước hết chọn một lá át, có 4 cách. Sau đó chọn 4 lá còn lại từ 51 lá còn lại, có $\binom{51}{4} = 249\,900$ cách. Vậy có $4 \cdot 249\,900 = 999\,600$ bộ.” Đáp số của Lan quá lớn. Hãy xét bộ gồm át bích, át cơ, và 2, 3, 4 nhép. Phương pháp của Lan tạo ra bộ này hai lần: một lần với át bích là lá át đầu tiên, và một lần với át cơ là lá át đầu tiên. @fig:inx-aces vẽ hai cách này. Một bộ có ba lá át xuất hiện ba lần, và một bộ có bốn lá át xuất hiện bốn lần.
:::

::: figure fig:inx-aces {fig=s21-inx-aces width=0.9}
Phương pháp của Lan tạo ra cùng một bộ bài trên tay theo hai cách. Ở trên, lá át đầu tiên là át bích, và át cơ nằm trong 4 lá còn lại. Ở dưới, lá át đầu tiên là át cơ. Hai lựa chọn cho cùng một bộ.
:::

Lỗi này cho thấy phép thử cho một phương pháp đếm: hãy tìm một đối tượng mà phương pháp tạo ra theo hai cách. Nếu có một đối tượng như vậy, phương pháp đó đếm thừa. Có hai cách chữa. Cách thứ nhất là đếm phần bù, như ở trên. Cách thứ hai là chia các đối tượng thành các nhóm, sao cho mỗi đối tượng thuộc đúng một nhóm, rồi cộng số đối tượng của các nhóm. Với các lá át, các nhóm là các bộ có đúng 1, 2, 3 và 4 lá át. Một bộ có đúng $k$ lá át có $k$ lá át từ 4 lá và $5 - k$ lá khác từ 48 lá, nên [[multiplication-principle]] cho $\binom{4}{k}\binom{48}{5-k}$ bộ.

| Số lá át | Số bộ |
| --- | --- |
| 1 | $\binom{4}{1}\binom{48}{4} = 4 \cdot 194\,580 = 778\,320$ |
| 2 | $\binom{4}{2}\binom{48}{3} = 6 \cdot 17\,296 = 103\,776$ |
| 3 | $\binom{4}{3}\binom{48}{2} = 4 \cdot 1128 = 4512$ |
| 4 | $\binom{4}{4}\binom{48}{1} = 1 \cdot 48 = 48$ |
| Tổng | $886\,656$ |

Hai cách chữa cho cùng một số, như phải thế. Số đếm của Lan thừa $999\,600 - 886\,656 = 112\,944$. @exr:inx-lan giải thích hiệu số này.

::: check chk:inx-complement
1. Có bao nhiêu mã gồm 4 chữ số, từ 0000 đến 9999, có ít nhất một chữ số là 0 hoặc 1?
2. Có bao nhiêu xâu gồm 5 chữ cái, từ 26 chữ cái A đến Z, có ít nhất một nguyên âm? Các nguyên âm là A, E, I, O và U.
3. Một lớp có 12 nữ và 10 nam. Có bao nhiêu đội gồm 5 học sinh có ít nhất một nữ?
4. Tom nói: “Để đếm các đội 3 người từ 5 nữ và 5 nam có ít nhất một nữ, trước hết chọn một nữ theo 5 cách, rồi chọn thêm 2 học sinh từ 9 người theo 36 cách. Vậy có 180 đội.” Hãy tìm một đội mà Tom đếm hai lần, và tìm đáp số đúng.
:::
