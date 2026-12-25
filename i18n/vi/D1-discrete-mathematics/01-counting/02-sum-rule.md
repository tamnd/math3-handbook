---
title: Quy tắc cộng
source: content/D1-discrete-mathematics/01-counting/02-sum-rule.md
source_hash: "76e10ac4"
translator: agent
reviewed_by: ""
---

Một quán cà phê bán 4 loại đồ uống nóng và 3 loại đồ uống lạnh, và bạn gọi một đồ uống. Bạn có $4 + 3 = 7$ lựa chọn, vì mỗi đồ uống hoặc nóng hoặc lạnh, và không đồ uống nào vừa nóng vừa lạnh. Nếu quán tính cà phê đá vừa là đồ uống nóng vừa là đồ uống lạnh, thì tổng 7 sẽ đếm nó hai lần. Quy tắc “cộng số phần tử của các phần” đòi hỏi các phần không có phần tử chung.

@fig:sum-rule cho thấy vì sao quy tắc này đúng. Đánh số các đồ uống nóng từ 1 đến 4. Rồi đánh số các đồ uống lạnh từ 5 đến 7, bằng cách cộng 4 vào số riêng của chúng. Gộp lại, hai danh sách đánh số toàn bộ thực đơn từ 1 đến 7, và không số nào bị dùng hai lần.

::: figure fig:sum-rule {fig=d1-sum-rule width=0.8}
Quy tắc cộng. (a) Hai tập rời nhau $A$ và $B$ có 4 và 3 phần tử. (b) Một phép đếm $A$ bằng các số từ 1 đến 4, tiếp theo là một phép đếm $B$ được dịch đi 4, tạo thành một phép đếm $A \cup B$ bằng các số từ 1 đến 7.
:::

::: theorem thm:sum-rule (Quy tắc cộng)
Cho $A$ và $B$ là hai tập hữu hạn rời nhau. Khi đó $A \cup B$ hữu hạn và
$$ \lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert . $$
Tổng quát hơn, nếu $A_1, \dots, A_k$ là các tập hữu hạn và $A_i \cap A_j = \varnothing$ với mọi $i \ne j$, thì $\lvert A_1 \cup \dots \cup A_k \rvert = \lvert A_1 \rvert + \dots + \lvert A_k \rvert$.
:::

::: proof
Đặt $m = \lvert A \rvert$ và $n = \lvert B \rvert$, và lấy các song ánh $f \colon [m] \to A$ và $g \colon [n] \to B$. Định nghĩa $h \colon [m + n] \to A \cup B$ bởi $h(i) = f(i)$ với $i \le m$ và $h(i) = g(i - m)$ với $i > m$. Đây chính là phép đếm của @fig:sum-rule.

Ánh xạ $h$ là toàn ánh. Một phần tử của $A$ có dạng $f(i)$ với một $i \le m$ nào đó, nên nó bằng $h(i)$. Một phần tử của $B$ có dạng $g(j)$ với một $j \le n$ nào đó, nên nó bằng $h(m + j)$.

Ánh xạ $h$ là đơn ánh. Giả sử $h(i) = h(i')$. Nếu cả $i$ và $i'$ đều không vượt quá $m$, thì $f(i) = f(i')$, và $i = i'$ vì $f$ là đơn ánh. Nếu cả hai đều lớn hơn $m$, thì $g(i - m) = g(i' - m)$ và lại có $i = i'$. Nếu $i \le m < i'$, thì $h(i)$ thuộc $A$ còn $h(i')$ thuộc $B$, nên chúng khác nhau vì $A \cap B = \varnothing$. Trường hợp này không thể xảy ra.

Vậy $h$ là một song ánh và $\lvert A \cup B \rvert = m + n$. Với $k$ tập, ta quy nạp theo $k$. Trường hợp $k = 1$ không có gì phải chứng minh. Với $k \ge 2$, tập $A_1 \cup \dots \cup A_{k-1}$ rời với $A_k$, vì $A_k$ rời với mỗi $A_i$ có $i < k$. Trường hợp hai tập và trường hợp $k - 1$ cho ta $\lvert A_1 \cup \dots \cup A_k \rvert = (\lvert A_1 \rvert + \dots + \lvert A_{k-1} \rvert) + \lvert A_k \rvert$.
:::

::: lean thm:sum-rule
:::

Định lý trên là **quy tắc cộng**. Trong thực hành, nó nói: để đếm một tập, hãy chia tập đó thành các trường hợp không chồng lên nhau và không bỏ sót gì, đếm từng trường hợp, rồi cộng lại.

::: example ex:cnt-grid-squares (Các hình vuông trong một lưới)
Trong một lưới $3 \times 3$ gồm các ô vuông đơn vị, bạn tìm được bao nhiêu hình vuông với mọi kích thước? Chia các hình vuông theo độ dài cạnh. Có 9 hình vuông cạnh 1. Một hình vuông cạnh 2 có góc dưới bên trái ở một trong 4 điểm lưới, và có 1 hình vuông cạnh 3. Không hình vuông nào có hai độ dài cạnh, nên các trường hợp rời nhau, và quy tắc cộng cho $9 + 4 + 1 = 14$ hình vuông.
:::

::: example ex:cnt-repdigits (Các số có mọi chữ số bằng nhau)
Có bao nhiêu số nguyên dương nhỏ hơn 1000 có mọi chữ số bằng nhau? Chia chúng theo số chữ số. Với một chữ số, có 9 số như thế, là $1, \dots, 9$. Với hai chữ số, số đó là $11d$ với $d$ là một chữ số từ 1 đến 9, nên cũng có 9 số. Với ba chữ số, số đó là $111d$, và có thêm 9 số. Tổng cộng là $27$.
:::

Một tập và một tập con của nó cho ta dạng thứ hai của quy tắc. Nếu $B \subseteq A$, thì $A$ là hợp rời nhau của $B$ và $A \setminus B$.

::: corollary cor:cnt-complement (Quy tắc phần bù)
Cho $A$ là một tập hữu hạn và $B \subseteq A$. Khi đó $\lvert A \setminus B \rvert = \lvert A \rvert - \lvert B \rvert$.
:::

::: proof
Các tập $B$ và $A \setminus B$ rời nhau và có hợp là $A$. Theo @thm:sum-rule, $\lvert A \rvert = \lvert B \rvert + \lvert A \setminus B \rvert$.
:::

::: lean cor:cnt-complement
:::

Phần bù có ích khi các đối tượng cần đếm thì nhiều còn các đối tượng còn lại thì ít. Trong các số nguyên thuộc $[100]$, các bội của 5 là $5, 10, \dots, 100$, gồm 20 số, nên có $100 - 20 = 80$ số nguyên thuộc $[100]$ không là bội của 5. Mục sau dùng phần bù để đếm các số có chứa một chữ số cho trước.

::: pitfall pit:cnt-overlap (Các trường hợp chồng lên nhau)
Trong một lớp, 12 học sinh học tiếng Pháp và 9 học sinh học tiếng Tây Ban Nha. Lớp không nhất thiết có 21 học sinh học ngoại ngữ: một học sinh học cả hai thứ tiếng có mặt trong cả hai số đếm. Quy tắc cộng đòi hỏi các trường hợp rời nhau. Chương 5 đưa ra quy tắc cho các tập chồng lên nhau, $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$, và dạng của nó cho nhiều tập.
:::

::: pitfall pit:cnt-missing-case (Một trường hợp bị bỏ sót)
Câu “các hình vuông trong một lưới” còn bao gồm cả các hình vuông nghiêng có các đỉnh là điểm lưới. Trong một lưới $3 \times 3$ có 6 hình vuông như thế, nên số tất cả các hình vuông có đỉnh nằm trên lưới là 20, chứ không phải 14. Trước khi cộng, hãy nói rõ bằng lời các trường hợp là gì, và kiểm tra rằng mỗi đối tượng thuộc đúng một trường hợp.
:::

::: check chk:cnt-sum
1. Một giá sách có 5 cuốn tiểu thuyết, 7 tập thơ và 3 cuốn tập bản đồ. Bạn có bao nhiêu cách lấy một cuốn sách?
2. Một lưới $4 \times 4$ gồm các ô vuông đơn vị có bao nhiêu hình vuông có cạnh nằm trên các đường lưới?
3. Có bao nhiêu số nguyên thuộc $[60]$ không là bội của 4?
:::
