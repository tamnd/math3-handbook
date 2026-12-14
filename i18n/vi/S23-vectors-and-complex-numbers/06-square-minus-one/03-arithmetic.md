---
title: Phép cộng và phép nhân
source: content/S23-vectors-and-complex-numbers/06-square-minus-one/03-arithmetic.md
source_hash: "fc0d8ad9"
translator: agent
reviewed_by: ""
---

Ta tính toán với $a + bi$ như với một biểu thức chứa chữ $i$, chỉ thêm một quy tắc: mỗi $i^2$ được thay bằng $-1$. Với phép cộng thì không có gì mới. Với phép nhân, quy tắc $i^2 = -1$ làm thay đổi kết quả.

::: definition def:cx-operations (Tổng và tích)
Cho $z = a + bi$ và $w = c + di$ là các số phức. Tổng, hiệu và tích của chúng là
$$ z + w = (a + c) + (b + d)i, \qquad z - w = (a - c) + (b - d)i, $$ {#eq:cx-sum}
$$ zw = (ac - bd) + (ad + bc)i. $$ {#eq:cx-product}
:::

::: lean def:cx-operations
:::

Như vậy ta cộng các phần thực với nhau và cộng các phần ảo với nhau. Công thức của tích có được từ bốn tích của các số hạng trong $(a + bi)(c + di)$, như trong @fig:cx-product-grid:
$$ (a + bi)(c + di) = ac + adi + bci + bdi^2 = (ac - bd) + (ad + bc)i. $$
Bạn không cần học thuộc @eq:cx-product. Hãy khai triển các dấu ngoặc và thay $i^2$ bằng $-1$.

::: figure fig:cx-product-grid {fig=s23-cx-product-grid width=0.85}
Tích của hai dấu ngoặc dưới dạng một bảng. Mỗi ô là tích của hàng và cột của nó. (a) Ô $bdi^2$ là số thực $-bd$, nên nó thuộc về phần thực. (b) Với $(2 + 3i)(4 - i)$, tổng các ô là $8 + 3 + (-2 + 12)i = 11 + 10i$.
:::

::: example ex:cx-products
$$ (2 + 3i) + (4 - i) = 6 + 2i, \qquad (2 + 3i) - (4 - i) = -2 + 4i, $$
$$ (2 + 3i)(4 - i) = 8 - 2i + 12i - 3i^2 = 11 + 10i, $$
$$ (1 + i)^2 = 1 + 2i + i^2 = 2i, \qquad i\,(4 + 3i) = 4i + 3i^2 = -3 + 4i, \qquad 5\,(2 - i) = 10 - 5i. $$
Nhân một số thực với $a + bi$ là nhân số đó với cả hai phần. Tích của hai số phức không phải số thực vẫn có thể là số thực: $(3 + 2i)(3 - 2i) = 9 - 4i^2 = 13$.
:::

## Các quy tắc tính toán

Phép cộng và phép nhân số phức tuân theo cùng các quy tắc như với số thực.

::: proposition prop:cx-rules (Các quy tắc tính toán)
Với mọi số phức $z$, $w$ và $u$:

(a) $z + w = w + z$ và $zw = wz$;

(b) $(z + w) + u = z + (w + u)$ và $(zw)u = z(wu)$;

(c) $z(w + u) = zw + zu$;

(d) $z + 0 = z$ và $1 \cdot z = z$, và với $z = a + bi$, số $-z = -a - bi$ thỏa mãn $z + (-z) = 0$.
:::

::: proof
Mỗi quy tắc suy ra từ @eq:cx-sum, @eq:cx-product và các quy tắc của số thực. Ta chứng minh quy tắc cho tích trong (a). Cho $z = a + bi$ và $w = c + di$. Khi đó
$$ wz = (ca - db) + (cb + da)i = (ac - bd) + (ad + bc)i = zw. $$
Các quy tắc cho tổng đúng theo từng phần. Các quy tắc còn lại cho tích là những phép tính dài hơn cùng loại (@exr:cx-associative).
:::

::: lean prop:cx-rules
:::

Các quy tắc này có một hệ quả lớn. Mọi đẳng thức đại số chỉ được chứng minh từ các quy tắc này cũng đúng với số phức. Chẳng hạn $(z + w)^2 = z^2 + 2zw + w^2$, $(z + w)(z - w) = z^2 - w^2$ và khai triển của $(z + w)^3$. Vì vậy phép tính của Bombelli ở Mục 1 là một phép tính đúng với số phức. Theo ký hiệu của ta, $\sqrt{-1}$ là $i$ và $\sqrt{-121}$ là $11i$, và
$$ (2 + i)^3 = (2 + i)^2 (2 + i) = (3 + 4i)(2 + i) = 6 + 3i + 8i + 4i^2 = 2 + 11i. $$

## Lũy thừa của i

Các lũy thừa của $i$ lặp lại sau bốn bước:
$$ i^1 = i, \qquad i^2 = -1, \qquad i^3 = i^2 \cdot i = -i, \qquad i^4 = i^2 \cdot i^2 = 1, \qquad i^5 = i^4 \cdot i = i. $$
Mỗi lần nhân với $i$ là đi thêm một bước trên vòng của @fig:cx-powers. Sau bốn bước ta trở về chỗ xuất phát. Vì vậy $i^n$ chỉ phụ thuộc vào số dư của $n$ khi chia cho 4.

::: figure fig:cx-powers {fig=s23-cx-powers width=0.4}
Các lũy thừa của $i$. Mỗi mũi tên là một phép nhân với $i$, và bốn mũi tên đưa ta trở về chỗ xuất phát. Ở Chương 7, bốn số này trở thành bốn điểm của mặt phẳng, ở đúng các vị trí này.
:::

::: example ex:cx-powers-of-i
Vì $2026 = 4 \cdot 506 + 2$, ta có $i^{2026} = (i^4)^{506}\, i^2 = -1$. Vì $i \cdot (-i) = -i^2 = 1$, số $-i$ là nghịch đảo của $i$: $\frac{1}{i} = -i$. Ngoài ra $1 + i + i^2 + i^3 = 1 + i - 1 - i = 0$. Từ $(1 + i)^2 = 2i$ ta được $(1 + i)^4 = (2i)^2 = -4$ và $(1 + i)^8 = 16$.
:::

## Không có thứ tự trên tập số phức

Với hai số thực, ta có thể nói số nào lớn hơn. Với số phức thì không có thứ tự như vậy.

::: pitfall pit:cx-no-order (Không có quan hệ “nhỏ hơn” cho số phức)
Đừng viết $z < w$ cho các số phức không phải số thực. Giả sử có một thứ tự $<$ với các quy tắc thông thường: trong hai số khác nhau luôn có một số lớn hơn, và tích của hai số dương là số dương. Nếu $i > 0$ thì $i \cdot i > 0$, tức là $-1 > 0$. Nếu $i < 0$ thì $-i > 0$, và $(-i)(-i) = i^2 = -1 > 0$. Cả hai trường hợp đều cho $-1 > 0$, điều này sai. Ở Chương 7, ta so sánh độ lớn của các số phức bằng môđun, là một số thực.
:::

::: check chk:cx-arithmetic
1. Tính $(3 - 2i) + (-1 + 5i)$, $(3 - 2i) - (-1 + 5i)$ và $(3 - 2i)(-1 + 5i)$.
2. Tính $i^7$, $i^{100}$ và $i^{2027}$.
3. Tính $(1 - i)^2$ và $(1 - i)^4$.
:::
