---
title: Các căn khác
source: content/S12-geometry-and-transformations/08-root-two/04-irr-other-roots.md
source_hash: "9373b171"
translator: agent
reviewed_by: ""
---

$\sqrt{3}$ có phải là một phân số không? Chứng minh cho $\sqrt{2}$ đã dùng số chẵn, tức là bội của 2. Với $\sqrt{3}$ ta cần bội của 3, và các thừa số nguyên tố cho một chứng minh đúng cho mọi căn cùng một lúc.

Nhắc lại rằng một số tự nhiên $n > 1$ có một cách phân tích ra thừa số nguyên tố, và mọi cây thừa số của $n$ cho cùng các số nguyên tố với cùng các số mũ. Một số chính phương $m^2$ có phân tích của $m$ viết hai lần. Vậy trong phân tích của một số chính phương, mọi số mũ đều chẵn, và một số chỉ có các số mũ chẵn là một số chính phương. @fig:irr-pairs minh họa điều này bằng các tấm thẻ cho các thừa số nguyên tố.

::: figure fig:irr-pairs {fig=s12-irr-pairs width=0.8}
(a) Các thừa số nguyên tố của $36 = 2 \cdot 2 \cdot 3 \cdot 3$ ghép thành cặp, nên 36 là bình phương của $2 \cdot 3 = 6$. (b) Các thừa số nguyên tố của $40 = 2 \cdot 2 \cdot 2 \cdot 5$ còn thừa một số 2 và một số 5 không có cặp, nên 40 không phải là số chính phương.
:::

::: theorem thm:irr-whole-root (Căn của một số tự nhiên)
Cho $n$ là một số tự nhiên. Nếu $n$ là số chính phương thì $\sqrt{n}$ là một số tự nhiên. Nếu $n$ không phải là số chính phương thì $\sqrt{n}$ là số vô tỉ.
:::

::: proof
Nếu $n = m^2$ với một số tự nhiên $m$ thì $\sqrt{n} = m$. Bây giờ cho $n$ là một số tự nhiên không phải là số chính phương, nên $n > 1$. Giả sử $\sqrt{n}$ là số hữu tỉ. Nó dương, nên $\sqrt{n} = \frac{p}{q}$ với các số tự nhiên $p$ và $q \ge 1$. Khi đó $p^2 = n q^2$. Lấy một số nguyên tố $r$, và đếm số lần nó là thừa số ở mỗi vế. Trong $p^2$ và trong $q^2$, số thừa số $r$ là số chẵn. Ở vế phải, số thừa số $r$ bằng số lượng ấy trong $n$ cộng với số chẵn trong $q^2$. Hai vế là cùng một số, với cùng một phân tích, nên số thừa số $r$ trong $n$ cũng là số chẵn. Điều này đúng với mọi số nguyên tố $r$, nên $n$ là số chính phương. Điều này mâu thuẫn với cách chọn $n$. Vậy $\sqrt{n}$ không phải là một phân số, và nó là số vô tỉ.
:::

::: example ex:irr-roots (Hữu tỉ hay vô tỉ?)
1. $\sqrt{40}$ là số vô tỉ, vì $40 = 2^3 \cdot 5$ có các số mũ lẻ. Đây là lý do các chữ số thập phân của nó không bao giờ dừng trong @sec:sqr-between.
2. $\sqrt{9} = 3$ và $\sqrt{144} = 12$ là số hữu tỉ.
3. $\sqrt{72}$ là số vô tỉ, vì $72 = 2^3 \cdot 3^2$ có số mũ lẻ 3.
4. $\sqrt{0.25} = 0.5 = \frac{1}{2}$ là số hữu tỉ, vì $0.25 = \frac{1}{4}$ và $\left(\frac{1}{2}\right)^2 = \frac{1}{4}$.
:::

Vậy trong các căn $\sqrt{1}, \sqrt{2}, \ldots, \sqrt{20}$, chỉ có $\sqrt{1}$, $\sqrt{4}$, $\sqrt{9}$ và $\sqrt{16}$ là số hữu tỉ. Mười sáu căn còn lại là số vô tỉ.

## Tổng và tích

Từ một số vô tỉ, ta có thể tạo ra nhiều số vô tỉ khác.

::: proposition prop:irr-sum (Hữu tỉ cộng vô tỉ)
Cho $r$ là một số hữu tỉ và $x$ là một số vô tỉ. Khi đó $r + x$ là số vô tỉ, và với $r \ne 0$, $r \cdot x$ là số vô tỉ.
:::

::: proof
Giả sử $r + x = s$ là số hữu tỉ. Khi đó $x = s - r$, và hiệu của hai số hữu tỉ là số hữu tỉ. Điều này mâu thuẫn với việc $x$ là số vô tỉ. Với tích, giả sử $r \cdot x = s$ là số hữu tỉ. Khi đó $x = s \div r$, và số này cũng là số hữu tỉ, điều không thể xảy ra.
:::

Vậy $1 + \sqrt{2}$, $3\sqrt{2}$ và $\frac{\sqrt{2}}{2}$ là số vô tỉ. Nhưng hai số vô tỉ có thể cho một kết quả hữu tỉ.

::: pitfall pit:irr-product (Vô tỉ nhân vô tỉ)
Không đúng khi nói tích của hai số vô tỉ luôn là số vô tỉ. Số $\sqrt{2}$ là số vô tỉ, nhưng $\sqrt{2} \cdot \sqrt{2} = 2$. Ngoài ra $\sqrt{2} \cdot \sqrt{8} = \sqrt{16} = 4$. Tương tự, $\sqrt{2} + \left(-\sqrt{2}\right) = 0$ là tổng của hai số vô tỉ.
:::

## Số pi

[[pi-ratio|Số pi]], $\pi$, là chu vi của một hình tròn chia cho đường kính của nó. Bạn đã gặp nó với giá trị $\pi \approx 3.14$. Nó cũng là số vô tỉ: không có phân số nào bằng $\pi$. Phân số $\frac{22}{7} \approx 3.1429$ gần nó, nhưng không bằng nó. Chứng minh sự kiện này cần nhiều hơn rất nhiều so với những gì cuốn sách này có, nên ta phát biểu nó mà không chứng minh.

::: pitfall pit:irr-calculator (Một số thập phân dài trên màn hình)
Máy tính hiện $\frac{1}{7} = 0.142857143$ và $\sqrt{2} = 1.414213562$. Cả hai trông như những số thập phân dài không có quy luật. Nhưng $\frac{1}{7}$ là số hữu tỉ: các chữ số của nó lặp lại với chu kỳ 142857, và màn hình quá ngắn để cho thấy điều đó. Bạn không thể biết từ màn hình một số có phải là số hữu tỉ hay không. Bạn cần một chứng minh.
:::

::: check chk:irr-other-roots
1. Những số nào sau đây là số hữu tỉ: $\sqrt{49}$, $\sqrt{50}$, $\sqrt{121}$, $\sqrt{200}$?
2. $5 + \sqrt{3}$ có phải là số hữu tỉ không? Nêu lý do.
3. Tìm hai số vô tỉ có tích bằng 3.
:::
