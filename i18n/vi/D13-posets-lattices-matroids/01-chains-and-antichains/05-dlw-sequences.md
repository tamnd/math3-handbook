---
title: "Dãy số và đoạn"
source: content/D13-posets-lattices-matroids/01-chains-and-antichains/05-dlw-sequences.md
source_hash: "1e11c401"
translator: agent
reviewed_by: ""
---

Định lý Erdős-Szekeres trong D1 là một phát biểu về các dãy con tăng và các dãy con giảm. Ở đây nó trở thành một phát biểu về các xích và các phản xích của một tập sắp thứ tự gồm các điểm trong mặt phẳng, và @cor:dlw-chain-or-antichain chứng minh lại nó. Cùng ý tưởng ấy cho một sự kiện về các đoạn của đường thẳng.

Cho $a_1, a_2, \dots, a_n$ là một dãy các số thực khác nhau. *Tập sắp thứ tự các điểm* của dãy có các phần tử $1, \dots, n$, và trong đó $i < j$ khi $i < j$ theo thứ tự thông thường của các số và $a_i < a_j$. Hãy hình dung chỉ số $i$ là điểm $(i, a_i)$ của mặt phẳng. Khi đó $i < j$ trong tập sắp thứ tự khi điểm của $j$ nằm bên phải điểm của $i$ và ở phía trên điểm đó. Trong quan hệ này không chỉ số nào đứng trước chính nó, và quan hệ có tính bắc cầu, nên nó là một thứ tự ngặt.

Cho $i < j$ theo thứ tự thông thường của các số. Hai điểm so sánh được khi $a_i < a_j$, và không so sánh được khi $a_i > a_j$, vì các số khác nhau. Vậy một xích của tập sắp thứ tự các điểm là một dãy con tăng, và một phản xích là một dãy con giảm. Chiều cao là số số hạng của một dãy con tăng dài nhất, và độ rộng là số số hạng của một dãy con giảm dài nhất.

::: example ex:dlw-points (Một dãy gồm chín số)
Lấy dãy $5, 2, 8, 6, 3, 9, 1, 7, 4$. @fig:dlw-points biểu diễn nó dưới dạng các điểm. Một chương trình liệt kê mọi dãy con. Các dãy con tăng dài nhất có ba số hạng, chẳng hạn $2, 3, 4$ và $5, 6, 7$. Dãy con giảm dài nhất là $8, 6, 3, 1$, có bốn số hạng, và đó là dãy duy nhất như vậy. Vậy $h = 3$ và $w = 4$, và $9 \le 3 \cdot 4$, như @cor:dlw-chain-or-antichain khẳng định.

Các chiều cao của các số hạng, theo thứ tự của dãy, là $1, 1, 2, 2, 2, 3, 1, 3, 3$. Vậy ba tầng là các dãy con giảm $5, 2, 1$ và $8, 6, 3$ và $9, 7, 4$. Định lý Dilworth cho một phân hoạch thành bốn dãy con tăng, chẳng hạn
$$ 5, 6, 7 \qquad 2, 8, 9 \qquad 3, 4 \qquad 1 . $$
Dãy con tăng $2, 3, 4$ và dãy con giảm $8, 6, 3, 1$ có chung số hạng $3$, và không có chung số hạng nào khác, như @prop:dlw-easy khẳng định.
:::

::: figure fig:dlw-points {fig=d13-dlw-points width=0.7}
Dãy $5, 2, 8, 6, 3, 9, 1, 7, 4$ dưới dạng các điểm $(i, a_i)$. Đường đi lên nối dãy con tăng $2, 3, 4$, một xích. Đường đi xuống nối dãy con giảm $8, 6, 3, 1$, một phản xích. Hai đường gặp nhau tại điểm của số hạng $3$.
:::

Định lý của D1 (@thm:erdos-szekeres) nói rằng: cho $r, s \ge 1$; mỗi dãy gồm $rs + 1$ số thực khác nhau có một dãy con tăng với độ dài $r + 1$ hoặc một dãy con giảm với độ dài $s + 1$. Ở đó, độ dài của một dãy con đếm số số hạng của nó, không đếm số bước.

*Chứng minh thứ hai của @thm:erdos-szekeres.* Tập sắp thứ tự các điểm của dãy có $rs + 1$ phần tử. Theo @cor:dlw-chain-or-antichain, nó có một xích với $r + 1$ phần tử hoặc một phản xích với $s + 1$ phần tử. Đó là một dãy con tăng có $r + 1$ số hạng hoặc một dãy con giảm có $s + 1$ số hạng.

Dãy $3, 1, 4, 2$ có bốn số hạng, và mỗi dãy con đơn điệu dài nhất của nó có hai số hạng. Vậy không thể thay $rs + 1$ bằng $rs$ khi $r = s = 2$. Tổng quát, $rs$ số
$$ (s - 1) r + 1, \dots, sr, \quad (s - 2) r + 1, \dots, (s - 1) r, \quad \dots, \quad 1, \dots, r $$
lập thành $s$ khối tăng, mỗi khối có $r$ số hạng và nằm dưới khối đứng trước nó. Một dãy con tăng nằm trọn trong một khối, và một dãy con giảm lấy nhiều nhất một số hạng từ mỗi khối.

## Các đoạn của đường thẳng

Một họ các đoạn đóng $I_1, \dots, I_m$ của đường thẳng thực cũng cho một tập sắp thứ tự. Viết $I_k = [l_k, u_k]$ với $l_k \le u_k$. Các đoạn có thể lặp lại, nên các phần tử là các chỉ số $1, \dots, m$. Đặt $j < k$ khi $u_j < l_k$, tức là khi $I_j$ nằm hoàn toàn bên trái $I_k$. Không chỉ số nào đứng trước chính nó, vì $u_j \ge l_j$. Quan hệ này có tính bắc cầu, vì $u_j < l_k \le u_k < l_q$ cho $u_j < l_q$.

::: proposition prop:dlw-intervals (Các đoạn rời nhau hoặc một điểm chung) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Cho $r, s \ge 1$ là các số nguyên. Trong $rs + 1$ đoạn đóng và bị chặn của đường thẳng, có $r + 1$ đoạn đôi một rời nhau, hoặc có $s + 1$ đoạn có một điểm chung.
:::

::: proof
Dùng tập sắp thứ tự của các đoạn. Hai đoạn đóng rời nhau đúng khi một đoạn nằm hoàn toàn bên trái đoạn kia. Vậy một xích là một tập các đoạn đôi một rời nhau, và một phản xích là một tập các đoạn đôi một giao nhau.

Các đoạn đôi một giao nhau có một điểm chung. Cho các đoạn $I_k$ với $k \in A$ đôi một giao nhau, trong đó $A$ khác rỗng, và đặt $m = \max_{k \in A} l_k$. Với $j, k \in A$, hai đoạn $I_j$ và $I_k$ gặp nhau, nên $l_k \le u_j$. Lấy giá trị lớn nhất theo $k$: khi đó $m \le u_j$ với mỗi $j \in A$. Vậy $l_j \le m \le u_j$, và điểm $m$ nằm trong mỗi $I_j$.

Tập sắp thứ tự này có $rs + 1$ phần tử, nên @cor:dlw-chain-or-antichain cho một xích với $r + 1$ phần tử hoặc một phản xích với $s + 1$ phần tử. Xích ấy là một tập gồm $r + 1$ đoạn đôi một rời nhau. Phản xích ấy là một tập gồm $s + 1$ đoạn có một điểm chung.
:::

Cận này là chặt: lấy $r$ đoạn rời nhau và $s$ bản sao của mỗi đoạn. Định lý Dilworth nói nhiều hơn. Nếu không có $s + 1$ đoạn nào có một điểm chung, thì độ rộng nhiều nhất là $s$, và các đoạn chia thành nhiều nhất $s$ họ gồm các đoạn đôi một rời nhau. Theo định lý Mirsky, nếu không có $r + 1$ đoạn nào đôi một rời nhau, thì có $r$ điểm sao cho mỗi đoạn chứa ít nhất một điểm trong đó. Ở đây mỗi tầng là một tập các đoạn đôi một giao nhau và có một điểm chung.

::: check chk:dlw-sequences

1. Tìm chiều cao và độ rộng của tập sắp thứ tự các điểm của dãy $4, 3, 2, 1, 8, 7, 6, 5$.
2. Với các đoạn $[0, 2]$, $[1, 3]$ và $[4, 5]$, những cặp nào so sánh được trong tập sắp thứ tự của các đoạn, và theo thứ tự nào?
3. Nếu các số $a_i$ có thể lặp lại, và $i < j$ trong tập sắp thứ tự khi $i < j$ và $a_i \le a_j$, thì các xích và các phản xích là gì?
:::
