---
title: "Tóm tắt"
source: content/G24-olympiad-geometry/08-complex-coordinates/summary.md
source_hash: "3247177e"
translator: agent
reviewed_by: ""
---

1. Một điểm là một số phức. Một thương $q$ của hai hiệu là số thực khi hai đường thẳng song song và là số thuần ảo khi hai đường thẳng vuông góc. Acgumen của nó là một góc định hướng, và $q/\overline{q}$ khử môđun của thương này.
2. Bốn điểm khác nhau cùng nằm trên một đường tròn hoặc một đường thẳng khi và chỉ khi $\frac{(c - a)(d - b)}{(c - b)(d - a)}$ là số thực.
3. Trên đường tròn đơn vị, $\overline{a} = 1/a$. Dây cung $AB$ có phương trình $z + ab\,\overline{z} = a + b$, hai tiếp tuyến tại $A$ và $B$ cắt nhau tại $2ab/(a + b)$, chân đường vuông góc kẻ từ $Z$ là $\tfrac12(a + b + z - ab\,\overline{z})$, và $h = a + b + c$.
4. Khi chọn đúng các căn bậc hai, tâm đường tròn nội tiếp là $-(uv + vw + wu)$. Nếu chọn sai dấu, ta được một tâm đường tròn bàng tiếp.
5. Phép biến hình $z \mapsto \alpha z + \beta$ với $\alpha \ne 1$ là phép đồng dạng xoắn có tâm $\beta/(1 - \alpha)$. Một tam giác đều theo thứ tự ngược chiều kim đồng hồ ứng với đẳng thức $a + \omega b + \omega^2 c = 0$, và định lý Napoleon trở thành một đồng nhất thức.
6. Số phức phù hợp khi có một đường tròn và các phép quay theo những góc cố định. Số phức không phù hợp khi có nhiều đường tròn hoặc có tỉ số của các góc.

## Các định lý của chương

| Kết quả | Nội dung | Nhãn |
| --- | --- | --- |
| đường thẳng | song song, vuông góc, thẳng hàng | @prop:cxg-lines |
| góc | $\arg\frac{c - b}{a - b} \equiv \measuredangle ABC$, cùng với chiều của bộ ba | @prop:cxg-angle |
| bốn điểm trên một đường tròn | thương $k$ là số thực khi và chỉ khi bốn điểm nằm trên một đường tròn hoặc một đường thẳng | @thm:cxg-concyclic |
| dây cung và tiếp tuyến | $z + ab\,\overline{z} = a + b$ và $z + a^2\overline{z} = 2a$ | @prop:cxg-chord |
| chân đường vuông góc | $\tfrac12(a + b + z - ab\,\overline{z})$ với mỗi $z$ | @prop:cxg-foot |
| hai dây cung | song song hoặc trùng nhau khi và chỉ khi $ab = cd$; trong trường hợp còn lại, chúng cắt nhau tại một điểm | @prop:cxg-chords-meet |
| hai tiếp tuyến | cắt nhau khi và chỉ khi $a + b \ne 0$, tại $2ab/(a + b)$ | @prop:cxg-tangents-meet |
| trực tâm | $h = a + b + c$ và $n = h/2$ | @prop:cxg-orthocentre |
| căn bậc hai | các điểm chính giữa của cung là $-vw$, $-wu$, $-uv$ | @lem:cxg-square-roots |
| tâm đường tròn nội tiếp | $I = -(uv + vw + wu)$ | @thm:cxg-incentre |
| tâm của một phép đồng dạng | $\beta/(1 - \alpha)$, và một phép biến hình duy nhất cho hai cặp điểm | @thm:cxg-similarity-centre |
| hai tam giác đồng dạng | $a(b' - c') + b(c' - a') + c(a' - b') = 0$ | @prop:cxg-similar-triangles |
| tam giác đều | $a + \omega b + \omega^2 c = 0$ với thứ tự ngược chiều kim đồng hồ | @prop:cxg-equilateral |
| định lý Napoleon | ba tâm tạo thành một tam giác đều hoặc trùng nhau tại một điểm | @thm:cxg-napoleon |

## Các ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\omega$ | một căn bậc ba của đơn vị, $\cos 120^\circ + i\sin 120^\circ$ | @sec:cxg-similar |
| $e^{i\theta}$ | $\cos\theta + i\sin\theta$, với $\theta$ tính bằng độ | @sec:cxg-dictionary |
