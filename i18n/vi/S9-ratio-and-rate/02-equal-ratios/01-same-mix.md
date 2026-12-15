---
title: Cùng một cách pha
source: content/S9-ratio-and-rate/02-equal-ratios/01-same-mix.md
source_hash: "7dd0d69b"
translator: agent
reviewed_by: ""
---

Mai thích pha siro cam với 2 cốc siro cho mỗi 3 cốc nước. Hôm nay có bạn bè đến nhà, nên Mai cần một bình lớn hơn. Bạn ấy cho vào 4 cốc siro và 6 cốc nước. Bình mới có cùng vị với cốc nước thường ngày của Mai không? Leo cũng pha một bình. Bạn ấy cộng thêm 2 cốc vào mỗi số hạng và cho vào 4 cốc siro và 5 cốc nước. Bình của Leo có cùng vị không?

## Cắt ô và lặp lại nhóm

Hãy vẽ cách pha thường ngày của Mai bằng các thanh: 2 ô siro và 3 ô nước, mỗi ô 1 cốc. Bây giờ cắt mỗi ô thành 2 phần bằng nhau, như trong @fig:eqr-same-mix. Mỗi phần chứa nửa cốc. Thanh siro có 4 phần và thanh nước có 6 phần. Không có gì trong cốc nước thay đổi: ta chỉ vẽ thêm các vạch trên các thanh. Vậy 4 nửa cốc siro với 6 nửa cốc nước là cùng một cách pha với $2 : 3$.

::: figure fig:eqr-same-mix {fig=s9-eqr-same-mix width=0.85}
(a) Cách pha $2 : 3$ bằng các thanh. (b) Cũng các thanh đó với mỗi ô được cắt làm hai. Bây giờ có 4 phần siro và 6 phần nước, nên $4 : 6$ là cùng một cách pha với $2 : 3$.
:::

Bình lớn của Mai có 4 cốc đầy siro và 6 cốc đầy nước. Đó là 2 nhóm $2 : 3$, như trong @prop:rat-groups. Mỗi nhóm có vị như cốc nước thường ngày của Mai, và hai nhóm đổ chung vào nhau cũng có cùng vị. Vậy hai tỉ số $2 : 3$ và $4 : 6$ mô tả cùng một cách pha. Ta nói rằng chúng bằng nhau.

::: definition def:eqr-equivalent (Các tỉ số bằng nhau) {lean="none: school language for a ratio as a scaled pair; the proposition below gives the rule"}
Hai tỉ số $a : b$ và $c : d$ là **hai tỉ số bằng nhau** khi bạn có thể nhân cả hai số hạng của $a : b$ với cùng một số để được $c : d$. Ta cũng nói rằng $a : b$ bằng $c : d$, và ta viết $a : b = c : d$.
:::

Số mà bạn nhân với là hệ số phóng. Nó có thể là một số tự nhiên, một phân số hay một số thập phân, nhưng nó phải lớn hơn 0. Với $2 : 3$ và $4 : 6$ thì hệ số phóng là 2. Với $4 : 6$ và $2 : 3$ thì hệ số phóng là $\tfrac{1}{2}$, vì $4 \times \tfrac{1}{2} = 2$ và $6 \times \tfrac{1}{2} = 3$. Nhân với $\tfrac{1}{2}$ cũng như chia cho 2.

::: example ex:eqr-equivalent (Các tỉ số bằng 2 : 3)
Nhân cả hai số hạng của $2 : 3$ với 2, 3, 5 và 10:
$$2 : 3 = 4 : 6 = 6 : 9 = 10 : 15 = 20 : 30.$$
Nhân cả hai số hạng với $1.5$: $2 \times 1.5 = 3$ và $3 \times 1.5 = 4.5$, nên $2 : 3 = 3 : 4.5$. Tất cả các tỉ số này mô tả cùng một cách pha. Sáu cốc siro với 9 cốc nước có cùng vị với cốc nước của Mai.
:::

::: proposition prop:eqr-same-mix (Nhân hoặc chia cả hai số hạng)
Nếu bạn nhân cả hai số hạng của một tỉ số với cùng một số lớn hơn 0, bạn được một tỉ số bằng nó. Nếu bạn chia cả hai số hạng cho cùng một số lớn hơn 0, bạn cũng được một tỉ số bằng nó.
:::

::: proof
Hãy vẽ tỉ số $a : b$ thành $a$ ô của đại lượng thứ nhất và $b$ ô của đại lượng thứ hai, mỗi ô chứa cùng một lượng. Nhân với một số tự nhiên $n$: lấy $n$ nhóm các thanh. Mỗi nhóm là cùng một cách pha, nên tất cả các nhóm gộp lại cũng là cùng một cách pha, và chúng có $n \times a$ và $n \times b$ ô. Bây giờ cho $m$ là một số tự nhiên, và cắt mỗi ô của $a : b$ thành $m$ phần bằng nhau. Các thanh không thay đổi, và chúng có $m \times a$ phần của đại lượng thứ nhất và $m \times b$ phần của đại lượng thứ hai. Vậy $a : b$ và $m \times a : m \times b$ là cùng một cách pha. Bây giờ hãy đọc điều này từ phải sang trái. Chia cả hai số hạng của một tỉ số cho $m$ cho ta một tỉ số mà các thanh của nó, khi cắt mỗi ô thành $m$ phần, chính là các thanh của tỉ số ban đầu. Vậy phép chia cũng giữ nguyên cách pha. Nhân với một phân số $\tfrac{n}{m}$ là nhân với $n$ rồi chia cho $m$, và mỗi bước đều giữ nguyên cách pha.
:::

Chứng minh cho bạn biết vì sao quy tắc đúng. Một tỉ số mô tả cách hai đại lượng lấp đầy cùng những ô như nhau. Cắt các ô hay thêm những nhóm trọn vẹn không làm thay đổi lượng của đại lượng này ứng với mỗi phần của đại lượng kia.

## Cộng cùng một lượng làm thay đổi cách pha

Bây giờ hãy xem bình của Leo. Bạn ấy bắt đầu từ $2 : 3$ và cộng thêm 2 cốc vào mỗi số hạng để được $4 : 5$. Trong cốc nước của Mai, siro là 2 trong 5 cốc, nên siro bằng $\tfrac{2}{5}$ của cốc nước. Trong bình của Leo, siro là 4 trong 9 cốc, nên siro bằng $\tfrac{4}{9}$ của bình. @fig:eqr-add-same cho thấy hai loại nước pha bằng hai dải có cùng độ dài.

::: figure fig:eqr-add-same {fig=s9-eqr-add-same width=0.85}
Phần siro trong mỗi loại nước pha. (a) Cách pha $2 : 3$: siro bằng $\tfrac{2}{5}$ của nước pha. (b) Cách pha $4 : 5$: siro bằng $\tfrac{4}{9}$ của nước pha, tức là nhiều hơn. Vạch nét đứt đánh dấu $\tfrac{2}{5}$.
:::

Với mẫu số chung 45, $\tfrac{2}{5} = \tfrac{18}{45}$ và $\tfrac{4}{9} = \tfrac{20}{45}$. Vậy bình của Leo đậm hơn cốc nước của Mai. Cộng cùng một lượng vào cả hai số hạng không cho một tỉ số bằng tỉ số ban đầu.

::: example ex:eqr-not-equivalent (Một phản ví dụ)
$3 : 4$ có bằng $5 : 6$ không? Từ 3 đến 5 ta cộng 2, và từ 4 đến 6 ta cộng 2. Nhưng để được 5 từ 3 thì phải nhân với $\tfrac{5}{3}$, và $4 \times \tfrac{5}{3} = \tfrac{20}{3}$, không phải 6. Không có một số nào đưa được cả hai số hạng của $3 : 4$ đến $5 : 6$. Vậy hai tỉ số này không bằng nhau.
:::

Để kiểm tra hai tỉ số, hãy tìm số đưa số hạng thứ nhất đến số hạng thứ nhất. Rồi kiểm tra xem cùng số đó có đưa số hạng thứ hai đến số hạng thứ hai không.

::: example ex:eqr-test (Kiểm tra hai tỉ số)
Một hỗn hợp sơn có 6 lít sơn trắng cho mỗi 4 lít sơn xanh lam. Hỗn hợp $15 : 10$ có cùng màu không?

Bước 1. Tìm hệ số phóng của các số hạng thứ nhất. $15 \div 6 = 2.5$.

Bước 2. Áp dụng nó cho số hạng thứ hai. $4 \times 2.5 = 10$.

Bước 3. So sánh. Kết quả là số hạng thứ hai của $15 : 10$, nên hai tỉ số bằng nhau, và hai hỗn hợp có cùng màu.
:::

::: pitfall pit:eqr-add-same (Đừng cộng cùng một số vào cả hai số hạng)
Hai cách pha $1 : 2$ và $11 : 12$ chênh nhau 10 ở mỗi số hạng. Nhưng 1 cốc siro với 2 cốc nước là một cốc nước đậm, còn 11 cốc siro với 12 cốc nước là gần một nửa siro một nửa nước. Các tỉ số bằng nhau có được từ việc nhân hoặc chia cả hai số hạng với cùng một số. Chúng không bao giờ có được từ việc cộng cùng một số. Đây là lỗi của @pit:rat-add-same dưới một dạng mới.
:::

::: check chk:eqr-same-mix
1. Viết ba tỉ số bằng $3 : 5$.
2. $4 : 10$ có bằng $6 : 15$ không? Hãy cho biết hệ số phóng, hoặc chỉ ra rằng không có hệ số phóng nào.
3. Leo nói: "$5 : 8$ bằng $7 : 10$, vì mình đã cộng 2 vào mỗi số hạng." Leo nói đúng không? Hãy giải thích.
4. Một công thức dùng 3 quả trứng cho mỗi 2 cốc bột mì. 4.5 quả trứng cho mỗi 3 cốc bột mì có phải là cùng công thức đó không?
:::
