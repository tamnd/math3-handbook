---
title: Đếm bằng quỹ đạo
source: content/A3-groups/04-group-actions/06-act-counting.md
source_hash: "930ca3bd"
translator: agent
reviewed_by: ""
---

Hãy tô màu một số ô của một lưới 2 nhân 2. Có $2^4 = 16$ cách. Nếu bạn được phép xoay lưới thì có bao nhiêu mẫu khác nhau? @fig:act-square-colourings xếp 16 mẫu vào các quỹ đạo của nhóm phép quay $\mathbb{Z}/4$, và có 6 quỹ đạo. Các quỹ đạo có cỡ khác nhau, 1, 4, 4, 2, 4 và 1, nên bạn không thể chia 16 cho 4. Mục này đếm các quỹ đạo mà không cần liệt kê chúng.

::: figure fig:act-square-colourings {fig=a3-act-square-colourings width=0.95}
16 cách tô màu các ô của một lưới 2 nhân 2, trong 6 quỹ đạo của nhóm các phép quay. Hai mẫu nằm trong cùng một quỹ đạo khi một phép quay đưa mẫu này thành mẫu kia. Các quỹ đạo có cỡ 1, 4, 4, 2, 4 và 1.
:::

## Bổ đề Burnside

Hãy đếm các cặp $(g, x)$ với $g \cdot x = x$ theo hai cách. Theo các phần tử của nhóm, mỗi $g$ cho $|X^g|$ cặp. Theo các điểm, mỗi $x$ cho $|G_x|$ cặp, và $|G_x| = |G| / |G \cdot x|$ theo @thm:act-orbit-stabilizer. Vậy mỗi quỹ đạo $O$ cho $\sum_{x \in O} |G|/|O| = |G|$ cặp, như nhau với mọi quỹ đạo. Đây là **bổ đề Burnside**.

::: theorem thm:act-burnside (Bổ đề Burnside)
Cho một nhóm hữu hạn $G$ tác động lên một tập hữu hạn $X$. Số quỹ đạo bằng số điểm bất động trung bình,
$$ |X / G| = \frac{1}{|G|} \sum_{g \in G} |X^g| . $$ {#eq:act-burnside}
:::

::: proof
Đặt $F = \{ (g, x) \in G \times X : g \cdot x = x \}$. Với $g$ cố định có $|X^g|$ cặp, nên $|F| = \sum_g |X^g|$. Với $x$ cố định có $|G_x|$ cặp, nên
$$ |F| = \sum_{x \in X} |G_x| = \sum_{x \in X} \frac{|G|}{|G \cdot x|} . $$
Tách tổng cuối theo các quỹ đạo. Một quỹ đạo $O$ có $|O|$ điểm, mỗi điểm có $|G \cdot x| = |O|$, nên nó đóng góp $|G|$. Do đó $|F| = |G| \cdot |X / G|$. Chia cho $|G|$.
:::

::: lean thm:act-burnside
:::

Ở đây $X/G$ ký hiệu tập các quỹ đạo. Bổ đề đổi một phép đếm khó, đếm các quỹ đạo, lấy các phép đếm dễ, đếm các điểm bất động của từng phần tử. Và các phần tử trong cùng một lớp liên hợp có cùng số điểm bất động, vì $X^{hgh^{-1}} = h \cdot X^g$, nên bạn chỉ đếm một lần cho mỗi lớp.

::: example ex:act-burnside-grid (Lưới)
Với lưới của @fig:act-square-colourings, phần tử đơn vị giữ cố định cả 16 mẫu. Một phép quay một phần tư vòng di chuyển mỗi ô tới ô kế tiếp trong một chu trình độ dài 4, nên một mẫu bất động có cả bốn ô cùng màu: 2 mẫu. Phép quay nửa vòng đổi chỗ các ô theo hai cặp, nên một mẫu bất động có một màu cho mỗi cặp: 4 mẫu. Do đó
$$ \frac{16 + 2 + 4 + 2}{4} = 6 . $$
:::

Quy luật trong ví dụ đúng trong trường hợp tổng quát. Khi $g$ hoán vị các ô, một cách tô màu được $g$ giữ cố định khi và chỉ khi nó không đổi trên mỗi chu trình của $g$. Vậy với $k$ màu, $|X^g| = k^{c(g)}$, trong đó $c(g)$ là số chu trình của $g$ trên các ô, kể cả các ô bất động.

## Vòng cổ

Một vòng cổ gồm $n$ hạt với $k$ màu là một quỹ đạo của $\mathbb{Z}/n$, tác động bằng cách xoay vòng, trên $k^n$ xâu hạt. Phép quay $i$ bước chia $n$ vị trí thành $\gcd(i, n)$ chu trình, mỗi chu trình có độ dài $n / \gcd(i, n)$. Vậy bổ đề Burnside cho
$$ N(n, k) = \frac{1}{n} \sum_{i = 0}^{n - 1} k^{\gcd(i, n)} $$ {#eq:act-necklaces}
vòng cổ.

::: example ex:act-necklaces (Sáu hạt)
Với $n = 6$ và $k = 2$, các phép quay $0, 1, 2, 3, 4, 5$ bước giữ cố định $2^6, 2^1, 2^2, 2^3, 2^2, 2^1$ xâu, nên
$$ N(6, 2) = \frac{64 + 2 + 4 + 8 + 4 + 2}{6} = \frac{84}{6} = 14 . $$
@fig:act-necklaces cho thấy 14 vòng cổ. Các cỡ quỹ đạo của chúng $1, 1, 2, 3, 3$ và chín lần 6 có tổng là 64.
:::

::: figure fig:act-necklaces {fig=a3-act-necklaces width=0.95}
14 vòng cổ gồm sáu hạt với hai màu. Dưới mỗi vòng là cỡ quỹ đạo của nó: số xâu cho ra vòng đó khi bạn xoay nó.
:::

Khi $n = p$ là số nguyên tố, $\gcd(i, p) = 1$ với $0 < i < p$, và @eq:act-necklaces trở thành $N(p, k) = (k^p + (p - 1)k) / p$. Đây là một số tự nhiên, nên $p$ chia hết $k^p - k$. Đó là định lý Fermat nhỏ (@thm:fermat-little), và chứng minh bằng hạt ngay sau nó trong F1, được minh họa ở @fig:necklaces và trình bày trong @exr:pc-necklace-proof, chính là phép đếm quỹ đạo này.

## Hình lập phương

::: example ex:act-cube-colourings (Tô màu các mặt của một hình lập phương)
24 phép quay của một hình lập phương (@ex:act-solids) hoán vị 6 mặt của nó. Hãy xếp chúng theo trục, như trong @fig:act-cube-axes, và đếm các chu trình trên các mặt.

1. Phần tử đơn vị: 6 chu trình.
2. 6 phép quay một phần tư vòng quanh trục mặt: hai mặt nằm trên trục đứng yên, bốn mặt còn lại tạo thành một chu trình độ dài 4; 3 chu trình.
3. 3 phép quay nửa vòng quanh trục mặt: 2 mặt bất động và hai chu trình độ dài 2; 4 chu trình.
4. 8 phép quay một phần ba vòng quanh trục đỉnh: hai chu trình độ dài 3; 2 chu trình.
5. 6 phép quay nửa vòng quanh trục cạnh: ba chu trình độ dài 2; 3 chu trình.

Với $k$ màu, bổ đề Burnside cho
$$ \frac{k^6 + 6k^3 + 3k^4 + 8k^2 + 6k^3}{24} = \frac{k^6 + 3k^4 + 12k^3 + 8k^2}{24} . $$
Với $k = 2$, số này là $(64 + 48 + 96 + 32)/24 = 240/24 = 10$, và với $k = 3$ nó là $(729 + 243 + 324 + 72)/24 = 1368/24 = 57$.
:::

::: pitfall pit:act-burnside-group (Dùng đúng nhóm)
Phép đếm phụ thuộc vào nhóm. Nếu bạn cũng được phép phản xạ hình lập phương thì nhóm có 48 phần tử, và một số cặp cách tô màu là ảnh gương của nhau sẽ gộp vào một quỹ đạo. Với 2 màu bạn vẫn được 10, vì mỗi cách tô các mặt bằng 2 màu có ảnh gương mà một phép quay đạt tới được; với nhiều màu hơn thì các số đếm khác nhau. Với vòng cổ, một vòng mà bạn cũng được phép lật lại là một vòng tay, và nhóm là $D_n$, không phải $\mathbb{Z}/n$.
:::

## Tính số đếm

::: algorithm alg:act-burnside (Đếm quỹ đạo bằng điểm bất động)
Đầu vào: danh sách các phần tử của một nhóm hoán vị hữu hạn $G$ trên $\{0, \dots, n - 1\}$. Đầu ra: số quỹ đạo.

1. Với mỗi $g$, đếm các điểm $i$ với $g(i) = i$.
2. Cộng các số đếm, và chia tổng cho $|G|$.
:::

```go file=examples/A3/orbit/orbit.go region=burnside
sum := 0
for _, g := range elems {
    sum += Fixed(g)
}
return sum / len(elems) // the sum is a multiple of |G|
```

Hàm này nhận tất cả các phần tử của nhóm, nên nó chỉ dùng được cho các nhóm nhỏ. Để đếm các cách tô màu, chương trình trước hết biến mỗi hoán vị $g$ của các ô thành hoán vị mà nó cảm sinh trên $k^n$ cách tô màu (hàm `Induced`), rồi gọi `CountOrbits`. Các phép thử kiểm tra lưới, các vòng cổ với $n \leq 7$ bằng cách so với một phép đếm quỹ đạo vét cạn, và hai số đếm cho hình lập phương.

[George Pólya]{.idx} biến phép đếm này thành một phương pháp vào năm 1937 [@polya1937]. Ông ghi số chu trình của mỗi độ dài cho mọi $g$ vào một đa thức, chỉ số chu trình của nhóm. Thay vào đa thức này sẽ đếm các cách tô màu theo số lần mỗi màu được dùng. @exr:act-polya cho bước đầu.

::: check chk:act-counting
1. Có bao nhiêu vòng cổ gồm 4 hạt với 2 màu? So sánh với lưới.
2. Có bao nhiêu cách tô màu các ô của một lưới 2 nhân 2 bằng 3 màu, sai khác một phép quay?
3. Các phép quay của một tứ diện đều hoán vị 4 mặt của nó. Có bao nhiêu cách tô các mặt bằng 2 màu, sai khác một phép quay?
:::
