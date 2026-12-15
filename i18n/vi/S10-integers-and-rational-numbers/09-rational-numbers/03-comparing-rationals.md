---
title: "So sánh các số hữu tỉ"
source: content/S10-integers-and-rational-numbers/09-rational-numbers/03-comparing-rationals.md
source_hash: "8791328d"
translator: agent
reviewed_by: ""
---

Vào thứ Ba, mực nước của hồ là $-\tfrac{2}{3}$ mét. Vào thứ Hai nó là $-\tfrac{3}{4}$ mét. Ngày nào nước thấp hơn? Cả hai số đều nằm giữa $-1$ và 0, nên ta nhìn kỹ hơn. Viết cả hai với mẫu số 12: $-\tfrac{3}{4} = -\tfrac{9}{12}$ và $-\tfrac{2}{3} = -\tfrac{8}{12}$. Trên một trục chia theo phần mười hai, $-\tfrac{9}{12}$ ở xa hơn về bên trái một bước so với $-\tfrac{8}{12}$, như @fig:rq-compare cho thấy. Vậy $-\tfrac{3}{4} < -\tfrac{2}{3}$, và nước thấp hơn vào thứ Hai.

::: figure fig:rq-compare {fig=s10-rq-compare width=0.9}
Đoạn trục từ $-1$ đến 0 chia theo phần mười hai. Số $-\tfrac{3}{4} = -\tfrac{9}{12}$ ở bên trái $-\tfrac{2}{3} = -\tfrac{8}{12}$, nên nó là số nhỏ hơn.
:::

Thứ tự của các số hữu tỉ là thứ tự trên trục số, như với các số nguyên ở Chương 1: số ở bên trái là số nhỏ hơn. Hai quy tắc giúp dùng thứ tự này dễ dàng.

::: proposition prop:rq-same-denominator (Cùng một mẫu số dương)
Với các số nguyên $a$ và $c$ và một số tự nhiên $d$ lớn hơn 0, $\tfrac{a}{d} < \tfrac{c}{d}$ khi và chỉ khi $a < c$.
:::

::: proof
Số $\tfrac{a}{d}$ cách 0 một số $a$ bước $\tfrac{1}{d}$: về bên phải khi $a$ dương, và về bên trái khi $a$ âm. Tương tự, $\tfrac{c}{d}$ là $c$ bước $\tfrac{1}{d}$. Vậy trên trục chia theo các bước $\tfrac{1}{d}$, hai số này nằm ở chỗ của các số nguyên $a$ và $c$ trên trục chia theo các bước 1. Thứ tự của các điểm không thay đổi khi ta thay đổi độ dài của các bước. Vậy $\tfrac{a}{d}$ ở bên trái $\tfrac{c}{d}$ khi và chỉ khi $a$ ở bên trái $c$.
:::

::: proposition prop:rq-mirror-order (Lấy số đối đảo ngược thứ tự)
Với mọi số hữu tỉ $p$ và $q$: nếu $p < q$, thì $-q < -p$.
:::

::: proof
Số đối là ảnh đối xứng qua 0, và phép đối xứng biến bên trái thành bên phải. Nếu $p$ ở bên trái $q$, thì ảnh của $p$ ở bên phải ảnh của $q$. Vậy $-p$ ở bên phải $-q$, nghĩa là $-q < -p$.
:::

Vậy để so sánh hai số âm, hãy so sánh giá trị tuyệt đối của chúng rồi đảo ngược kết quả. Đây là quy tắc của Chương 2: trong hai số âm, số có [[absolute-value-as-distance|giá trị tuyệt đối]] lớn hơn là số nhỏ hơn.

::: example ex:rq-compare (So sánh các số hữu tỉ)
1. $-\tfrac{3}{4} < -\tfrac{2}{3}$, vì $\tfrac{3}{4} > \tfrac{2}{3}$.
2. $-\tfrac{5}{8} > -\tfrac{7}{8}$, vì $-5 > -7$.
3. $-0.3 > -0.35$, vì $0.3 < 0.35$.
4. $-\tfrac{1}{100} < \tfrac{1}{1000}$: mọi số âm đều nhỏ hơn mọi số dương.
5. Theo thứ tự: $-5 < -1.5 < -\tfrac{1}{2} < 0 < 2$. Đây là các số của Chương 1, giờ được xem là các số hữu tỉ.
:::

::: example ex:rq-compare-non (Một ví dụ sai)
Leo nói rằng $-\tfrac{3}{4} > -\tfrac{2}{3}$, vì $\tfrac{3}{4} > \tfrac{2}{3}$. Bạn ấy so sánh các giá trị tuyệt đối nhưng quên đảo ngược kết quả. Số $-\tfrac{3}{4}$ ở xa 0 hơn về phía bên trái, nên nó là số nhỏ hơn.
:::

## Cách làm: sắp thứ tự một dãy số

::: example ex:rq-method-order (Sắp thứ tự các số hữu tỉ)
Bốn mực nước của hồ là $-0.7$, $-\tfrac{2}{3}$, $-\tfrac{3}{4}$ và $-\tfrac{5}{8}$ mét. Sắp xếp chúng theo thứ tự từ thấp nhất.

Bước 1. Viết mỗi số thành số thập phân: $-\tfrac{2}{3} = -0.666\ldots$, $-\tfrac{3}{4} = -0.75$ và $-\tfrac{5}{8} = -0.625$.

Bước 2. Cả bốn số đều âm. Sắp thứ tự các giá trị tuyệt đối: $0.625 < 0.666\ldots < 0.7 < 0.75$.

Bước 3. Đảo ngược thứ tự cho các số âm: $-0.75 < -0.7 < -0.666\ldots < -0.625$.

Bước 4. Vậy thứ tự từ thấp nhất là $-\tfrac{3}{4}$, $-0.7$, $-\tfrac{2}{3}$, $-\tfrac{5}{8}$.
:::

Một mẫu số chung cũng dùng được. Với mẫu số 120, bốn số là $-\tfrac{84}{120}$, $-\tfrac{80}{120}$, $-\tfrac{90}{120}$ và $-\tfrac{75}{120}$. Theo @prop:rq-same-denominator, thứ tự suy ra từ $-90 < -84 < -80 < -75$. Số 120 là [[lcm-of-numbers|bội chung nhỏ nhất]] của 10, 3, 4 và 8.

::: pitfall pit:rq-digits (Chữ số lớn hơn, số nhỏ hơn)
Với các số thập phân dương, $0.75 > 0.7$. Với các số thập phân âm, thứ tự bị đảo ngược: $-0.75 < -0.7$. Đừng sắp thứ tự các số âm theo các chữ số của chúng. Hãy hỏi số nào ở xa hơn về bên trái trên trục số.
:::

::: check chk:rq-comparing-rationals
1. Số nào nhỏ hơn: $-\tfrac{4}{5}$ hay $-\tfrac{5}{6}$?
2. Sắp xếp theo thứ tự từ nhỏ nhất: $-1.2$, $-\tfrac{5}{4}$, $-1\tfrac{1}{10}$, $-0.9$.
3. Tìm một số hữu tỉ nằm giữa $-\tfrac{1}{2}$ và $-\tfrac{1}{3}$.
4. Nhiệt độ lúc rạng sáng là $-2.5$ độ và lúc đêm là $-3.2$ độ. Lúc nào lạnh hơn?
:::
