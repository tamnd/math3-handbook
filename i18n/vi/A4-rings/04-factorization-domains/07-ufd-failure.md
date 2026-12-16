---
title: Nơi phân tích không duy nhất
source: content/A4-rings/04-factorization-domains/07-ufd-failure.md
source_hash: "4fcdc035"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Z}[\sqrt{-5}]$ mọi phần tử khác không và không khả nghịch là một tích các phần tử bất khả quy (@exr:ufd-factor-length), nhưng tích này không duy nhất (@prop:ufd-sqrt-minus-five). Mục này xem xét ba vành loại này, và cách sửa chữa mà Kummer và Dedekind đã tìm ra.

## Iđêan thay cho phần tử

Trong $\mathbb{Z}[\sqrt{-5}]$ đặt
$$ P = (2, 1 + \sqrt{-5}), \qquad Q = (3, 1 + \sqrt{-5}), \qquad Q' = (3, 1 - \sqrt{-5}) . $$
Không iđêan nào trong số này là iđêan chính. Một phần tử sinh của $P$ sẽ chia hết $2$ và $1 + \sqrt{-5}$, nên chuẩn của nó sẽ chia hết $4$ và $6$. Chuẩn của nó không thể bằng $2$, và chuẩn $1$ sẽ làm $P$ thành toàn bộ vành, trong khi $P$ có chỉ số 2 (@exr:ufd-3-sqrt-minus-five). Cùng lập luận với $9$ và $6$ áp dụng được cho $Q$ và $Q'$.

::: example ex:ufd-ideal-factorization (Các nhân tử iđêan của 6)
Các tích của các iđêan này là iđêan chính:
$$ P^2 = (2), \qquad QQ' = (3), \qquad PQ = (1 + \sqrt{-5}), \qquad PQ' = (1 - \sqrt{-5}) . $$
Với tích đầu tiên, $P^2$ được sinh bởi các tích của các cặp phần tử sinh:
$$ P^2 = \bigl( 4, \; 2 + 2\sqrt{-5}, \; (1 + \sqrt{-5})^2 \bigr) = \bigl( 4, \; 2 + 2\sqrt{-5}, \; -4 + 2\sqrt{-5} \bigr) . $$
Mỗi phần tử sinh là một bội của $2$, nên $P^2 \subseteq (2)$. Ngoài ra $(2 + 2\sqrt{-5}) - (-4 + 2\sqrt{-5}) - 4 = 2$, nên $2 \in P^2$. Ba tích còn lại tương tự (@exr:ufd-3-sqrt-minus-five).
:::

Vậy hai phân tích của $6$ là hai cách nhóm cùng bốn nhân tử iđêan:
$$ (6) = (2)(3) = P^2 \cdot QQ' = (PQ)(PQ') = (1 + \sqrt{-5})(1 - \sqrt{-5}) . $$
Các iđêan $P$, $Q$ và $Q'$ là tối đại, với các thương $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_3$. Các phần tử $2$, $3$ và $1 \pm \sqrt{-5}$ là bất khả quy, nhưng chúng không nguyên tố, vì chúng là tích của hai iđêan không có phần tử sinh. Dedekind đã chứng minh rằng trong mọi vành các số nguyên đại số, mỗi iđêan khác không là một tích các iđêan nguyên tố theo đúng một cách. T2 Lý thuyết số đại số chứng minh định lý này.

## Một vành quá nhỏ

Vành $\mathbb{Z}[\sqrt{-3}]$ thất bại theo một cách khác. Ở đây
$$ 4 = 2 \cdot 2 = (1 + \sqrt{-3})(1 - \sqrt{-3}) . $$
Chuẩn là $N(a + b\sqrt{-3}) = a^2 + 3b^2$, và không phần tử nào có chuẩn 2. Vậy $2$ và $1 \pm \sqrt{-3}$, có chuẩn 4, là bất khả quy. Các phần tử khả nghịch là $\pm 1$, nên $1 + \sqrt{-3}$ không liên kết với $2$, và $4$ có hai phân tích.

Bây giờ đặt $\omega = (-1 + \sqrt{-3})/2$, một nghiệm của $x^2 + x + 1$. Vành $\mathbb{Z}[\omega]$ các *số nguyên Eisenstein* chứa $\mathbb{Z}[\sqrt{-3}]$ như một vành con có chỉ số 2. Nó có sáu phần tử khả nghịch $\pm 1, \pm \omega, \pm \omega^2$, và
$$ 1 + \sqrt{-3} = -2\omega^2, \qquad 1 - \sqrt{-3} = -2\omega . $$
Trong $\mathbb{Z}[\omega]$ hai phân tích của $4$ là như nhau, sai khác các phần tử khả nghịch. Thật ra $\mathbb{Z}[\omega]$ là miền Euclid với chuẩn (@exr:ufd-eisenstein-integers), nên nó là một UFD. Vành $\mathbb{Z}[\sqrt{-3}]$ thiếu một nửa các điểm lưới, và cùng với chúng là các phần tử khả nghịch nối hai phân tích lại với nhau. @fig:ufd-sqrt-minus-three cho thấy cả hai lưới.

::: figure fig:ufd-sqrt-minus-three {fig=a4-ufd-sqrt-minus-three width=0.9}
Trái: lưới $\mathbb{Z}[\sqrt{-3}]$ dưới dạng các chấm đặc, nằm trong lưới tam giác $\mathbb{Z}[\omega]$, mà các điểm còn lại là các chấm rỗng. Đường tròn bán kính 2 đi qua $\pm 2$ và $\pm 1 \pm \sqrt{-3}$. Phải: sáu phần tử khả nghịch của $\mathbb{Z}[\omega]$ trên đường tròn đơn vị, cùng với $2$ và các phần tử liên kết của nó $-2\omega = 1 - \sqrt{-3}$ và $-2\omega^2 = 1 + \sqrt{-3}$.
:::

Euler đã dùng các số $a + b\sqrt{-3}$ trong chứng minh của ông rằng $x^3 + y^3 = z^3$ không có nghiệm nguyên dương, và ông dùng chúng như thể chúng phân tích duy nhất [@euler1770]. Bước này là lỗ hổng trong chứng minh của ông. Có thể sửa nó bằng các số nguyên Eisenstein.

## Một vành đa thức

Cho $R = \mathbb{Z}[x^2, x^3]$, các đa thức trên $\mathbb{Z}$ có hệ số của $x$ bằng không. Nó là một vành con của $\mathbb{Z}[x]$, nên nó là một miền nguyên. Ở đây
$$ x^6 = x^2 \cdot x^2 \cdot x^2 = x^3 \cdot x^3 , $$
và $x^2$ và $x^3$ bất khả quy trong $R$ (@exr:ufd-semigroup-ring). Hai phân tích thậm chí không có cùng số nhân tử. Phần tử $x^2$ không nguyên tố: nó chia hết $x^3 \cdot x^3$, nhưng nó không chia hết $x^3$ trong $R$, vì $x \notin R$. Các vành như thế này đến từ các đường cong có điểm lùi. Vành $R$ được sinh bởi $u = x^2$ và $v = x^3$, và chúng thỏa mãn $v^2 = u^3$, phương trình của một đường cong có điểm lùi tại gốc tọa độ.

## Kummer và Dedekind

Năm 1847 Lamé thông báo với Viện Hàn lâm Paris rằng ông có một chứng minh định lý lớn Fermat. Ông phân tích $x^p + y^p$ thành $p$ nhân tử tuyến tính với các căn phức của đơn vị, và ông giả định phân tích duy nhất cho các số này. Liouville lập tức hỏi điều đó có đúng không [@kleiner1998]. Kummer đã phát hiện ra rằng nó sai với $p = 23$. Cùng năm đó ông công bố lý thuyết các số lý tưởng của mình [@kummer1847]. Đó là các nhân tử không nhất thiết tồn tại như các phần tử, nhưng chia hết các phần tử theo một nghĩa chính xác. Với chúng, Kummer đã chứng minh định lý lớn Fermat cho mọi số nguyên tố chính quy, một lớp chứa mọi số nguyên tố lẻ nhỏ hơn 37.

Dedekind thay mỗi số lý tưởng bằng tập tất cả các phần tử mà nó chia hết. Ông gọi tập này là một iđêan, và các iđêan của một vành số nguyên phân tích duy nhất thành các iđêan nguyên tố [@dedekind1996]. Từ “iđêan” trong lý thuyết vành bắt nguồn từ các số lý tưởng của Kummer.

::: check chk:ufd-failure
1. Tìm một đồng cấu vành từ $\mathbb{Z}[\sqrt{-5}]$ lên $\mathbb{F}_3$ gửi $3$ và $1 + \sqrt{-5}$ tới $0$. Vì sao điều này chứng tỏ $Q \neq \mathbb{Z}[\sqrt{-5}]$?
2. Kiểm tra rằng $-2\omega = 1 - \sqrt{-3}$.
3. Tìm các phần tử khả nghịch của $\mathbb{Z}[\sqrt{-3}]$.
4. Trong $R = \mathbb{Z}[x^2, x^3]$, viết $x^8$ thành tích các phần tử bất khả quy theo hai cách. Hai tích đó có cùng số nhân tử không?
:::
