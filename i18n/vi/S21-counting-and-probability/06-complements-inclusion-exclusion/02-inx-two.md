---
title: "Hai tập chồng lên nhau"
source: content/S21-counting-and-probability/06-complements-inclusion-exclusion/02-inx-two.md
source_hash: "6941dc60"
translator: agent
reviewed_by: ""
---

Một lớp có 30 học sinh. Trong số đó, 18 em chơi bóng đá và 15 em chơi cờ vua, và 7 em chơi cả hai môn. Có bao nhiêu học sinh chơi ít nhất một trong hai môn? Tổng $18 + 15 = 33$ lớn hơn sĩ số của lớp. Lý do là 7 học sinh chơi cả hai môn nằm trong số 18 và cũng nằm trong số 15, nên tổng đếm mỗi em hai lần. Để đếm mỗi học sinh một lần, ta trừ các em đó một lần: $18 + 15 - 7 = 26$ học sinh chơi ít nhất một môn, và $30 - 26 = 4$ học sinh không chơi môn nào.

## Hợp và giao

::: definition def:inx-union (Hợp và giao)
Cho $A$ và $B$ là các tập con của một tập $U$. **Hợp** $A \cup B$ là tập các phần tử thuộc $A$ hoặc thuộc $B$ hoặc thuộc cả hai. **Giao** $A \cap B$ là tập các phần tử thuộc cả $A$ và $B$.
:::

Trong toán học, “$A$ hoặc $B$” luôn bao gồm trường hợp “cả hai”. Với lớp học trên, gọi $F$ là tập các em chơi bóng đá và $C$ là tập các em chơi cờ vua. Khi đó $F \cup C$ là tập 26 học sinh chơi ít nhất một môn, và $F \cap C$ là tập 7 học sinh chơi cả hai môn. Khi $A \cap B$ không có phần tử nào, ta nói rằng $A$ và $B$ không chồng lên nhau. Khi đó [[addition-principle]] cho $|A \cup B| = |A| + |B|$.

::: definition def:inx-venn (Biểu đồ Venn)
Một **biểu đồ Venn** của các tập con $A$ và $B$ của $U$ vẽ $U$ là một hình chữ nhật, và $A$ và $B$ là hai hình tròn chồng lên nhau bên trong nó. Các hình tròn chia hình chữ nhật thành bốn miền: các phần tử thuộc $A$ và không thuộc $B$, thuộc cả hai, thuộc $B$ và không thuộc $A$, và không thuộc tập nào.
:::

@fig:inx-two vẽ biểu đồ Venn của lớp học, với số học sinh trong mỗi miền. Hãy bắt đầu từ giữa. Phần giao có 7 học sinh. Khi đó $18 - 7 = 11$ học sinh chỉ chơi bóng đá, $15 - 7 = 8$ học sinh chỉ chơi cờ vua, và $30 - 11 - 7 - 8 = 4$ học sinh không chơi môn nào.

::: figure fig:inx-two {fig=s21-inx-two width=0.75}
Biểu đồ Venn của một lớp 30 học sinh. Hình tròn $F$ chứa 18 em chơi bóng đá và hình tròn $C$ chứa 15 em chơi cờ vua. Các số cho biết số học sinh trong mỗi miền: 11 chỉ thuộc $F$, 7 thuộc cả hai, 8 chỉ thuộc $C$, và 4 ở ngoài cả hai hình tròn.
:::

## Quy tắc cho hai tập

::: theorem thm:inx-two (Bao hàm và loại trừ cho hai tập)
Cho $A$ và $B$ là các tập hữu hạn. Khi đó
$$ |A \cup B| = |A| + |B| - |A \cap B|. $$
:::

::: proof
Gọi $a$ là số phần tử thuộc $A$ và không thuộc $B$, đặt $b = |A \cap B|$, và gọi $c$ là số phần tử thuộc $B$ và không thuộc $A$. Ba tập này không chồng lên nhau, và cùng nhau chúng tạo thành $A \cup B$. Vậy theo [[addition-principle]], $|A \cup B| = a + b + c$. Tương tự, $|A| = a + b$ và $|B| = b + c$. Khi đó
$$ |A| + |B| - |A \cap B| = (a + b) + (b + c) - b = a + b + c = |A \cup B|. $$
:::

Nói bằng lời: cộng hai tập, khi đó mỗi phần tử của phần giao được đếm hai lần, rồi trừ phần giao một lần. Tên của quy tắc cũng nói như vậy. Ta bao hàm các tập, rồi loại trừ những gì đã đếm hai lần. Với @prop:inx-complement, số phần tử không thuộc tập nào là
$$ |U| - |A \cup B| = |U| - |A| - |B| + |A \cap B|. $$

::: example ex:inx-two-three (Bội của 2 hoặc 3)
Trong các số từ 1 đến 100, có bao nhiêu số chia hết cho 2 hoặc cho 3?

Các bội của $d$ từ 1 đến $N$ là $d, 2d, 3d, \dots$ đến bội lớn nhất không lớn hơn $N$. Vậy số các bội này bằng phần nguyên của $\frac{N}{d}$. Gọi $A$ là tập các bội của 2 và $B$ là tập các bội của 3, từ 1 đến 100. Khi đó $|A| = 50$ và $|B| = 33$, vì $\frac{100}{3} = 33.3\ldots$. Một số chia hết cho cả 2 và 3 khi và chỉ khi nó chia hết cho 6, nên $|A \cap B| = 16$. Theo @thm:inx-two, $|A \cup B| = 50 + 33 - 16 = 67$. $100 - 67 = 33$ số còn lại không chia hết cho 2 và cũng không chia hết cho 3.
:::

::: example ex:inx-survey (Tìm phần ở giữa)
Trong một nhóm 40 học sinh, 25 em uống trà và 20 em uống cà phê. Tám em không uống thứ nào. Có bao nhiêu em uống cả hai?

Số học sinh uống trà hoặc cà phê là $40 - 8 = 32$. Theo @thm:inx-two, $32 = 25 + 20 - |T \cap K|$, trong đó $T$ và $K$ là các em uống trà và các em uống cà phê. Vậy $|T \cap K| = 45 - 32 = 13$.
:::

Hai công cụ của chương này kết hợp tốt với nhau. Ví dụ tiếp theo dùng @thm:inx-two cho phần bù.

::: example ex:inx-seven-eight (Một chữ số 7 và một chữ số 8)
Có bao nhiêu mã gồm 4 chữ số, từ 0000 đến 9999, chứa ít nhất một chữ số 7 và ít nhất một chữ số 8?

Các mã mà ta không muốn là các mã không có 7 hoặc không có 8. Gọi $A$ là tập các mã không có 7, và $B$ là tập các mã không có 8. Khi đó $|A| = |B| = 9^4 = 6561$. Một mã thuộc $A \cap B$ không có 7 và cũng không có 8, nên $|A \cap B| = 8^4 = 4096$. Theo @thm:inx-two,
$$ |A \cup B| = 6561 + 6561 - 4096 = 9026. $$
Các mã mà ta muốn là phần bù của $A \cup B$, nên có $10\,000 - 9026 = 974$ mã như vậy.
:::

::: pitfall pit:inx-add (Cộng các tập chồng lên nhau)
Mai đếm các số từ 1 đến 100 chia hết cho 2 hoặc cho 3 là $50 + 33 = 83$. Bạn ấy cộng hai tập chồng lên nhau, nên đếm 6, 12, 18 và các bội khác của 6 hai lần. Trước khi cộng hai số đếm, hãy hỏi xem một đối tượng có thể thuộc cả hai hay không. Nếu có thể, hãy trừ đi phần giao.
:::

::: check chk:inx-two
1. Một cuộc khảo sát hỏi 50 người. Trong số đó, 32 người nuôi mèo, 21 người nuôi chó, và 10 người nuôi cả hai. Có bao nhiêu người không nuôi mèo và cũng không nuôi chó? Hãy vẽ biểu đồ Venn.
2. Trong các số từ 1 đến 200, có bao nhiêu số chia hết cho 4 hoặc cho 6?
3. Các tập $A$ và $B$ có $|A| = 12$, $|B| = 9$ và $|A \cup B| = 17$. Tìm $|A \cap B|$.
4. Có bao nhiêu xâu gồm 3 chữ cái, từ A đến Z, bắt đầu bằng một nguyên âm hoặc kết thúc bằng một nguyên âm?
:::
