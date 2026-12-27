---
title: Nếu thì và khi và chỉ khi
source: content/F1-proofs/01-statements/03-if-then.md
source_hash: "6f23ead2"
translator: agent
reviewed_by: ""
---

Một người bạn hứa với bạn: “Nếu mai trời mưa, mình sẽ mang ô.” Ngày mai đến, và một trong bốn điều sau xảy ra, như ở @fig:stmt-promise-cases. Trời mưa và bạn ấy mang ô. Trời mưa và bạn ấy để ô ở nhà. Trời khô ráo và bạn ấy vẫn mang ô. Trời khô ráo và chiếc ô nằm ở nhà. Trong những trường hợp nào bạn ấy đã thất hứa?

::: figure fig:stmt-promise-cases {fig=f1-promise-cases width=1}
Bốn trường hợp của lời hứa “nếu trời mưa, mình sẽ mang ô”. Chỉ có trường hợp (b), trời mưa mà không mang ô, là thất hứa. Trong các trường hợp (c) và (d) trời không mưa, và lời hứa không nói gì về những ngày khô ráo, nên lời hứa vẫn được giữ.
:::

Chỉ trong trường hợp thứ hai. Trong trường hợp thứ nhất, lời hứa được giữ. Trong hai trường hợp cuối, trời không mưa, và lời hứa không khẳng định gì về những ngày khô ráo: bạn ấy có thể mang ô hoặc không. Một lời hứa không bị phá được coi là đã được giữ. Toán học chọn đúng như vậy cho chữ “nếu”.

::: definition def:implication (Phép kéo theo)
Cho $p$ và $q$ là các mệnh đề. **Phép kéo theo** $p \Rightarrow q$, đọc là “nếu $p$ thì $q$” hoặc “$p$ kéo theo $q$”, là mệnh đề sai khi $p$ đúng và $q$ sai, và đúng trong ba trường hợp còn lại. Trong $p \Rightarrow q$, mệnh đề $p$ là giả thiết và $q$ là kết luận.
:::

::: lean def:implication
:::

| $p$ | $q$ | $p \Rightarrow q$ |
| --- | --- | --- |
| T | T | T |
| T | F | F |
| F | T | T |
| F | F | T |

Hai hàng cuối làm phần lớn người đọc ngạc nhiên lúc đầu: khi giả thiết sai, phép kéo theo đúng, dù kết luận thế nào. Sau đây là lý do từ chính toán học. Ta muốn mệnh đề “với mỗi số nguyên $n$, nếu $n > 2$ thì $n^2 > 4$” là đúng. Nó tạo ra một phép kéo theo cho mỗi số nguyên $n$, và tất cả các phép kéo theo đó phải đúng.

1. Với $n = 3$, phép kéo theo là “nếu $3 > 2$ thì $9 > 4$”. Cả hai phần đều đúng: hàng thứ nhất.
2. Với $n = 1$, nó là “nếu $1 > 2$ thì $1 > 4$”. Cả hai phần đều sai: hàng cuối.
3. Với $n = -3$, nó là “nếu $-3 > 2$ thì $9 > 4$”. Giả thiết sai và kết luận đúng: hàng thứ ba.

Nếu hàng thứ ba hoặc hàng cuối cho F, thì mệnh đề về mọi số nguyên sẽ sai, do $n = -3$ hoặc $n = 1$. Nhưng mệnh đề đó đúng: không có số nguyên nào lớn hơn 2 có bình phương bằng 4 hoặc nhỏ hơn. Vậy các hàng có giả thiết sai phải cho T. Một phép kéo theo chỉ khẳng định điều gì đó về những trường hợp mà giả thiết của nó đúng.

::: example ex:stmt-implications (Các phép kéo theo và giá trị chân lý của chúng)
1. “Nếu $2 + 2 = 4$ thì 7 là số nguyên tố” đúng: hàng thứ nhất.
2. “Nếu 7 là số nguyên tố thì $7$ là số chẵn” sai: hàng thứ hai.
3. “Nếu $2 + 2 = 5$ thì 7 là số chẵn” đúng: hàng cuối.
4. “Nếu $2 + 2 = 4$ thì mặt trăng không có không khí” đúng, theo hàng thứ nhất, dù hai phần chẳng liên quan gì đến nhau.
:::

Ví dụ thứ tư cho thấy $p \Rightarrow q$ không nói rằng $p$ gây ra $q$, hay $q$ suy ra từ $p$ vì một lý do nào đó. Nó chỉ nói rằng trường hợp “$p$ đúng và $q$ sai” không xảy ra. Trong một chứng minh, ta luôn đưa ra lý do cho một phép kéo theo, nhưng tính đúng sai của phép kéo theo không phụ thuộc vào lý do đó.

## Hình vẽ của các phép nối

Một hình vẽ giúp ta nhớ bốn bảng. Hãy hình dung mọi tình huống có thể xảy ra, chẳng hạn mọi ngày trong một năm, là các điểm của một hình chữ nhật. Mệnh đề $p$ đúng vào một số ngày, tạo thành một miền $P$ của hình chữ nhật, và $q$ đúng vào các ngày của một miền $Q$. Khi đó mỗi công thức theo $p$ và $q$ đúng trên một miền nào đó, gọi là tập đúng của nó, và @fig:stmt-venn-connectives tô đậm miền này. Phủ định đúng ở ngoài $P$. Hội đúng ở nơi $P$ và $Q$ chồng lên nhau, và tuyển đúng ở nơi có ít nhất một trong hai miền phủ lên điểm đó. Phép kéo theo $p \Rightarrow q$ chỉ sai trên phần của $P$ nằm ngoài $Q$, tức là những ngày có mưa mà không có ô, nên nó đúng ở mọi nơi khác.

::: figure fig:stmt-venn-connectives {fig=f1-venn-connectives width=1}
Tập đúng của bốn công thức. Trong mỗi ô, hình chữ nhật chứa mọi tình huống, hình tròn bên trái $P$ chứa các tình huống mà $p$ đúng, và hình tròn bên phải $Q$ chứa các tình huống mà $q$ đúng. Miền tô đậm là nơi công thức đúng. (d) Phép kéo theo $p \Rightarrow q$ chỉ sai trên phần của $P$ nằm ngoài $Q$.
:::

Hình vẽ của $p \Rightarrow q$ cho ta cách nhìn thứ hai về nó: phép kéo theo đúng trong mọi tình huống khi và chỉ khi $P$ nằm trong $Q$. Chương 4 chuyển hình vẽ này sang ngôn ngữ tập hợp.

## Nhiều cách nói “nếu”

Toán học diễn đạt $p \Rightarrow q$ theo nhiều cách. Sáu câu dưới đây có cùng một nghĩa.

1. Nếu $p$ thì $q$.
2. $q$ nếu $p$.
3. $p$ chỉ khi $q$.
4. $p$ là điều kiện đủ để có $q$.
5. $q$ là điều kiện cần để có $p$.
6. $q$ mỗi khi $p$.

Dạng thứ ba là dạng người đọc hiểu sai nhiều nhất. “Một số chia hết cho 4 chỉ khi nó là số chẵn” nói rằng: nếu một số chia hết cho 4 thì nó là số chẵn. Câu này không nói rằng mỗi số chẵn đều chia hết cho 4. Chữ “chỉ” chuyển khẳng định sang phía bên kia: là số chẵn là điều kiện cần để chia hết cho 4, vì thiếu nó thì không thể chia hết. Chữ “trừ khi” là thêm một dạng nữa: “$p$ trừ khi $q$” nghĩa là $\neg q \Rightarrow p$. “Chương trình dừng lại trừ khi dữ liệu vào là một số” nghĩa là: nếu dữ liệu vào không phải là một số thì chương trình dừng lại.

## Mệnh đề đảo và phép tương đương

Đổi chỗ hai phần của $p \Rightarrow q$, bạn được $q \Rightarrow p$, gọi là **mệnh đề đảo** của $p \Rightarrow q$. Một phép kéo theo và mệnh đề đảo của nó có thể có giá trị chân lý khác nhau. Với một số nguyên $n$, phép kéo theo “nếu $n$ chia hết cho 4 thì $n$ là số chẵn” đúng với mỗi $n$. Mệnh đề đảo của nó, “nếu $n$ là số chẵn thì $n$ chia hết cho 4”, sai với $n = 6$. Khi cả một phép kéo theo và mệnh đề đảo của nó đều đúng, ta nối chúng bằng thêm một phép nối nữa.

::: definition def:stmt-biconditional (Phép tương đương)
Cho $p$ và $q$ là các mệnh đề. **Phép tương đương** $p \Leftrightarrow q$, đọc là “$p$ khi và chỉ khi $q$”, là mệnh đề đúng khi $p$ và $q$ có cùng giá trị chân lý, và sai khi chúng có giá trị chân lý khác nhau.
:::

::: lean def:stmt-biconditional
:::

| $p$ | $q$ | $p \Leftrightarrow q$ |
| --- | --- | --- |
| T | T | T |
| T | F | F |
| F | T | F |
| F | F | T |

Tên gọi nói lên việc nó làm. “$p$ khi $q$” là $q \Rightarrow p$, và “$p$ chỉ khi $q$” là $p \Rightarrow q$. Vậy “$p$ khi và chỉ khi $q$” là hai phép kéo theo đi cùng nhau, và @sec:equivalence chứng minh rằng bảng trên là bảng của $(p \Rightarrow q) \wedge (q \Rightarrow p)$. Sách tiếng Anh viết tắt “if and only if” thành “iff”, và các sách cũng nói “$p$ là điều kiện cần và đủ để có $q$” cho cùng mệnh đề đó. Một định nghĩa thường dùng “nếu” ở chỗ nó muốn nói “khi và chỉ khi”. Câu “một số nguyên là số chẵn nếu nó bằng hai lần một số nguyên” định nghĩa các số nguyên chẵn, nên các số nguyên không bằng hai lần một số nguyên nào thì không phải là số chẵn.

::: example ex:stmt-iff (Các phép tương đương)
1. “Một số tự nhiên chia hết cho 10 khi và chỉ khi chữ số cuối của nó là 0” đúng với mỗi số tự nhiên.
2. Với một số thực $x$, mệnh đề “$x^2 = 1$ khi và chỉ khi $x = 1$” sai với $x = -1$: vế trái đúng và vế phải sai.
3. Với một số nguyên $n$, “$n$ là số chẵn khi và chỉ khi $n^2$ là số chẵn” đúng với mỗi $n$. Chương 3 chứng minh điều này.
:::

::: pitfall pit:stmt-converse
Lỗi thường gặp nhất khi đọc một phép kéo theo là đọc thành mệnh đề đảo của nó. “Nếu một hàm khả vi thì nó liên tục” là một định lý của giải tích; “nếu một hàm liên tục thì nó khả vi” là sai. Trước khi dùng một phép kéo theo, hãy tìm giả thiết và kết luận của nó, và kiểm tra rằng điều bạn biết chính là giả thiết.
:::

::: pitfall pit:stmt-only-if
“$p$ chỉ khi $q$” không phải là “$q \Rightarrow p$”. Hãy thử dạng này trên một trường hợp bạn biết: “bạn đỗ kỳ thi chỉ khi bạn dự thi” là đúng, nhưng “nếu bạn dự thi thì bạn đỗ” thì không.
:::

::: check chk:stmt-if-then
1. Tìm giá trị chân lý của “nếu $3 < 2$ thì $3 = 5$” và của “$3 < 2$ khi và chỉ khi $3 = 5$”.
2. Hãy viết “một tam giác là tam giác đều chỉ khi nó là tam giác cân” dưới dạng “nếu ... thì ...”. Hãy viết mệnh đề đảo của nó. Mệnh đề nào trong hai mệnh đề đó đúng?
3. Với những giá trị chân lý nào của $p$ và $q$ thì $p \Rightarrow q$ đúng và $q \Rightarrow p$ sai?
4. Có người hứa: “con được ăn tráng miệng chỉ khi con ăn hết phần cơm”. Bạn ăn hết phần cơm và không được ăn tráng miệng. Lời hứa có bị phá không?
:::
