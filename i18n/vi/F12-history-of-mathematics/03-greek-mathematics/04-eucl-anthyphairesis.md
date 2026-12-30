---
title: Anthyphairesis
source: content/F12-history-of-mathematics/03-greek-mathematics/04-eucl-anthyphairesis.md
source_hash: "5d94e431"
translator: agent
reviewed_by: ""
---

Quyển VII của bộ Elements tìm độ đo chung lớn nhất của hai số bằng cách lần lượt lấy số nhỏ hơn ra khỏi số lớn hơn, cho tới khi một số đo được số đứng trước nó (VII.1-2) [@heath1908, vol. II, pp. 296-298]. Quyển X làm cùng việc đó với hai đại lượng (X.2-3) [@heath1908, vol. III, p. 17]. Các tác giả hiện đại gọi quá trình này là **anthyphairesis** (phép trừ qua lại), một từ Hy Lạp chỉ việc lần lượt lấy đi. Với các số, đó là thuật toán Euclid của F1 (@alg:euclid).

## Quá trình

Cho $a > b$ là hai đại lượng cùng một loại thỏa mãn tiên đề Archimedes (@def:hax-archimedes). Có một bội của $b$ vượt quá $a$, nên có một số nguyên lớn nhất $q_1 \ge 1$ với $q_1 b \le a$. Lấy $q_1$ bản sao của $b$ ra khỏi $a$. Phần dư $r_1 = a - q_1 b$ nhỏ hơn $b$. Nếu $r_1 = 0$ thì quá trình kết thúc. Nếu không, làm cùng việc đó với $b$ và $r_1$, rồi với $r_1$ và phần dư tiếp theo $r_2$, và cứ thế. *Anthyphairesis* của $a$ và $b$ là danh sách các số $q_1, q_2, q_3, \ldots$. Nó hữu hạn nếu có một phần dư bằng $0$, và vô hạn nếu không có.

Chương trình trong examples/F12/anthyphairesis thực hiện các bước cho hai số nguyên.

```go file=examples/F12/anthyphairesis/anthyphairesis.go region=numbers
for {
    quotients = append(quotients, a/b) // how often b fits into a
    r := a % b                         // what is left of a
    if r == 0 {
        return quotients, b, nil // b measures a: the last remainder is the common measure
    }
    a, b = b, r // go on with the less number and the remainder
}
```

Với 21 và 13, nó cho danh sách $1, 1, 1, 1, 1, 2$, với phần dư cuối cùng là 1 (@exr:eucl-21-13).

::: proposition prop:eucl-x2 (Elements X.2 và X.3) {lean="none: Euclid's magnitudes are no Mathlib structure, and for numbers the fact is Nat.gcd"}
Cho $a > b$ là các đại lượng cùng một loại thỏa mãn tiên đề Archimedes. Khi đó $a$ và $b$ thông ước khi và chỉ khi anthyphairesis của chúng hữu hạn. Nếu nó hữu hạn thì phần dư cuối cùng khác $0$ đo được cả $a$ và $b$. Nói riêng, anthyphairesis của hai số nguyên luôn hữu hạn.
:::

::: proof
Đặt $r_{-1} = a$ và $r_0 = b$, để mỗi bước có dạng $r_{j-2} = q_j r_{j-1} + r_j$. Trước hết giả sử một đại lượng $u$ đo được $a$ và $b$, với $a = Au$ và $b = Bu$ cho các số nguyên $A$ và $B$. Nếu $u$ đo được $r_{j-2}$ và $r_{j-1}$ thì nó đo được $r_j = r_{j-2} - q_j r_{j-1}$. Vậy bằng quy nạp, $u$ đo được mỗi phần dư. Khi các phần dư còn khác $0$, viết $r_k = R_k u$. Các số $B > R_1 > R_2 > \cdots$ là các số nguyên dương và chúng giảm ngặt, nên có nhiều nhất $B$ số như thế. Vậy có một phần dư bằng $0$, và anthyphairesis hữu hạn.

Bây giờ giả sử anthyphairesis hữu hạn, với $r_k = 0$ và $r_{k-1} \ne 0$. Bước cuối cùng nói $r_{k-2} = q_k r_{k-1}$, nên $r_{k-1}$ đo được $r_{k-2}$. Nếu $r_{k-1}$ đo được $r_{j-1}$ và $r_j$ thì nó đo được $r_{j-2} = q_j r_{j-1} + r_j$. Đi ngược lại từng bước một, $r_{k-1}$ đo được $b$ và $a$. Vậy $a$ và $b$ thông ước.

Với hai số nguyên, đơn vị 1 đo được cả hai, nên phần thứ nhất cho thấy quá trình kết thúc.
:::

Với hai số, phần dư cuối cùng là ước chung lớn nhất của chúng (@exr:eucl-last-rest), như @thm:euclid-algorithm chứng minh trong F1. Euclid phát biểu X.2 ở dạng quan trọng ở đây: nếu quá trình không bao giờ kết thúc thì các đại lượng là vô ước.

## Lại cạnh và đường chéo

Lấy một hình chữ nhật có các cạnh $\sqrt 2$ và $1$, như trong @fig:eucl-anthyphairesis. Một hình vuông cạnh 1 đặt vừa, và phần còn lại có chiều rộng $\sqrt 2 - 1$. Hai hình vuông có cạnh đó đặt vừa vào cạnh 1, vì $2(\sqrt 2 - 1) < 1 < 3(\sqrt 2 - 1)$. Phần dư là
$$ 1 - 2(\sqrt 2 - 1) = 3 - 2\sqrt 2 = (\sqrt 2 - 1)^2. $$ {#eq:eucl-rest}
Vậy cặp $(1, \sqrt 2 - 1)$ đã trở thành $(\sqrt 2 - 1, (\sqrt 2 - 1)^2)$, chính cặp đó thu nhỏ theo hệ số $\sqrt 2 - 1$. Bước tiếp theo là cùng bước đó ở tỉ lệ nhỏ hơn, và nó lại lấy hai hình vuông. Anthyphairesis của $\sqrt 2$ và $1$ là $1, 2, 2, 2, \ldots$, không bao giờ kết thúc. Theo @prop:eucl-x2, điều này cho một chứng minh thứ ba của @thm:eucl-side-diagonal. Đó là phép lùi vô hạn của @sec:eucl-incommensurable được viết thành một dải. Ở đó cạnh mới $d - s$ là phần dư đầu tiên. Đường chéo mới $2s - d = s - (d - s)$ là phần còn lại của $s$ sau một hình vuông cạnh $d - s$.

::: figure fig:eucl-anthyphairesis {fig=f12-eucl-anthyphairesis width=0.7}
Anthyphairesis của $\sqrt 2$ và $1$ được vẽ thành một dải. Mỗi hình vuông của ba bước đầu mang số thứ tự bước của nó. Bước 1 cắt một hình vuông cạnh 1, và mỗi bước 2, 3 và 4 cắt hai hình vuông, mỗi lần nhỏ hơn theo hệ số $\sqrt 2 - 1$.
:::

Chương trình cũng tính anthyphairesis của các số có dạng $(p + q\sqrt n)/r$ bằng số học chính xác. Phép thử của nó chạy $\sqrt 2$ và $1$ trong 20 bước và tìm được $1$ theo sau là mười chín số 2.

## Số cạnh và số đường chéo

Đảo ngược các bước, bắt đầu từ cặp $(1, 1)$. Một hình vuông có cạnh $a$ và đường chéo $d$ đến từ hình vuông có cạnh $a + d$ và đường chéo $2a + d$, như trong @sec:eucl-incommensurable. Theon ở Smyrna đưa ra quy tắc này cho các số, như Heath thuật lại [@heath1921v1, p. 92]. **Số cạnh và số đường chéo** là các cặp mà quy tắc này tạo ra:
$$ a_1 = d_1 = 1, \qquad a_{n+1} = a_n + d_n, \qquad d_{n+1} = 2a_n + d_n. $$ {#eq:eucl-side-diagonal}
Các cặp đầu tiên là $(1, 1)$, $(2, 3)$, $(5, 7)$, $(12, 17)$, $(29, 41)$ và $(70, 99)$. Theon ghi nhận rằng $d^2 = 2a^2 \pm 1$ với mỗi cặp (p. 92).

::: proposition prop:eucl-side-diagonal-numbers (Số cạnh và số đường chéo) {lean="none: a short induction on integers, which the chapter proves in full"}
Với mọi $n \ge 1$, các số của @eq:eucl-side-diagonal thỏa mãn $d_n^2 - 2a_n^2 = (-1)^n$, và $d_n/a_n$ dần tới $\sqrt 2$.
:::

::: proof
Với $n = 1$ ta có $1 - 2 = -1$. Với mọi $a$ và $d$,
$$ (2a + d)^2 - 2(a + d)^2 = 4a^2 + 4ad + d^2 - 2a^2 - 4ad - 2d^2 = -(d^2 - 2a^2). $$
Vậy $d_{n+1}^2 - 2a_{n+1}^2 = -(d_n^2 - 2a_n^2)$, và dấu đổi ở mỗi bước. Bằng quy nạp, $d_n^2 - 2a_n^2 = (-1)^n$.

Mọi $a_n$ và $d_n$ đều dương, nên $a_{n+1} = a_n + d_n \ge a_n + 1$, và $a_n \ge n$. Bây giờ
$$ \left| \frac{d_n}{a_n} - \sqrt 2 \right| = \frac{|d_n^2 - 2a_n^2|}{a_n (d_n + \sqrt 2\, a_n)} = \frac{1}{a_n (d_n + \sqrt 2\, a_n)} \le \frac{1}{a_n} \le \frac{1}{n}, $$
vì $d_n + \sqrt 2\, a_n \ge 1$. Vậy $d_n/a_n \to \sqrt 2$.
:::

Các phân số $d_n/a_n$ lần lượt nằm ở hai phía của $\sqrt 2$: $1 < \sqrt 2 < 3/2$, $7/5 < \sqrt 2 < 17/12$, và cứ thế. Giá trị $1;24,51,10$ của @sec:meso-ybc7289 nằm giữa $239/169$ và $\sqrt 2$. @exr:eucl-sharper yêu cầu một cận chặt hơn cận trong chứng minh.

## Tỉ số như anthyphairesis, một cách phục dựng

Tác phẩm Topics của Aristotle nhắc tới một chứng minh trong đó “cùng tỉ số” được định nghĩa bằng anthyphairesis. Heath dẫn đoạn văn ở 158b29: các diện tích và các đường thẳng có cùng *antanairesis*, và đây là định nghĩa của cùng tỉ số [@heath1908, vol. II, p. 120]. Alexander ở Aphrodisias gọi nó là định nghĩa của tỉ lệ thức mà người xưa đã dùng. Theo cách đọc này, $a : b = c : d$ có nghĩa là anthyphairesis của $a$ và $b$ là cùng một danh sách với anthyphairesis của $c$ và $d$. Định nghĩa này dùng được cho các cặp vô ước, khi các danh sách là vô hạn. Heiberg coi Định nghĩa 5 của Euclid là lời diễn đạt lại của chính Euclid cho định nghĩa này. Heath không đồng ý: với ông, Định nghĩa 5, cũng như lý thuyết, là của Eudoxus (pp. 120-121). Vậy đoạn văn cho ta biết rằng một định nghĩa như thế đã tồn tại. Việc hình học Hy Lạp trước Eudoxus đã dùng nó tới mức nào chỉ là phục dựng, và cuốn sách này không cố phân xử điều đó.

::: check chk:eucl-anthyphairesis

1. Tìm anthyphairesis của 12 và 5, và phần dư cuối cùng.
2. Kiểm tra @eq:eucl-rest.
3. Tìm $a_7$ và $d_7$, và kiểm tra rằng $d_7^2 - 2a_7^2 = -1$.
:::
