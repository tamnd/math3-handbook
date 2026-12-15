---
title: "Phép nhân"
source: content/S15-polynomials-and-quadratic-equations/03-polynomial-arithmetic/04-poly-multiplying.md
source_hash: "f2667267"
translator: agent
reviewed_by: ""
---

Thể tích của chiếc hộp ở đầu chương là $x(30 - 2x)(20 - 2x)$. Ta đã khẳng định rằng nó bằng $4x^3 - 100x^2 + 600x$. Để chứng minh điều này, ta phải nhân các đa thức. Trong mục này ta học một phương pháp dùng được cho hai đa thức bất kỳ, và ta chứng minh sự kiện chính về bậc của một tích.

## Đơn thức nhân với đa thức

Theo tính chất phân phối, một đơn thức nhân với một tổng bằng tổng các tích của đơn thức đó với từng hạng tử:
$$ 3x^2\left(2x^2 - 5x + 1\right) = 6x^4 - 15x^3 + 3x^2. $$
Mỗi tích của hai đơn thức tuân theo @prop:poly-mono-product: nhân các hệ số và cộng các số mũ. Dấu đi cùng với hạng tử: $3x^2 \cdot (-5x) = -15x^3$.

::: example ex:poly-monomial-times
(a) $-2x\left(x^2 - 4x + 3\right) = -2x^3 + 8x^2 - 6x$.

(b) $\frac{1}{2}x^3\left(4x - 6\right) = 2x^4 - 3x^3$.

(c) $x(30 - 2x) = 30x - 2x^2 = -2x^2 + 30x$.
:::

## Hai nhị thức và mô hình diện tích

Một đa thức có hai hạng tử là một *nhị thức*. Để nhân hai nhị thức, ta nhân mỗi hạng tử của nhị thức thứ nhất với mỗi hạng tử của nhị thức thứ hai, rồi cộng bốn tích lại. @fig:poly-area cho thấy lý do. Một hình chữ nhật có các cạnh $2x + 3$ và $x + 4$ được chia thành bốn phần. Diện tích của cả hình bằng tổng bốn diện tích.

::: figure fig:poly-area {fig=s15-poly-area width=0.8}
Mô hình diện tích cho $(2x + 3)(x + 4)$. Cạnh $2x + 3$ được chia thành $2x$ và 3, và cạnh $x + 4$ được chia thành $x$ và 4. Bốn phần có diện tích $2x^2$, $8x$, $3x$ và 12. Hai phần có hạng tử chứa $x$ được tô màu, vì chúng là các hạng tử đồng dạng: $8x + 3x = 11x$.
:::

$$ (2x + 3)(x + 4) = 2x \cdot x + 2x \cdot 4 + 3 \cdot x + 3 \cdot 4 = 2x^2 + 8x + 3x + 12 = 2x^2 + 11x + 12. $$
Hình vẽ cần các độ dài dương. Đại số thì không cần: tính chất phân phối đúng với mọi số. Đây là chứng minh của quy tắc dưới dạng chứng minh hai cột, với các số bất kỳ $a$, $b$, $c$ và $d$.

| Bước | Lý do |
| --- | --- |
| $(a + b)(c + d) = a(c + d) + b(c + d)$ | tính chất phân phối, với $c + d$ là một số |
| $a(c + d) = ac + ad$ | tính chất phân phối |
| $b(c + d) = bc + bd$ | tính chất phân phối |
| $(a + b)(c + d) = ac + ad + bc + bd$ | thay hai dòng cuối vào dòng đầu |

Vậy tích của hai nhị thức có bốn tích trước khi ta thu gọn các hạng tử đồng dạng. Khi một nhị thức có dấu trừ, ta coi dấu trừ là một phần của hạng tử.

::: example ex:poly-binomials
(a) $(3x - 2)(2x + 5) = 6x^2 + 15x - 4x - 10 = 6x^2 + 11x - 10$.

(b) $(30 - 2x)(20 - 2x) = 600 - 60x - 40x + 4x^2 = 4x^2 - 100x + 600$.

(c) $(x^2 + 1)(x - 2) = x^3 - 2x^2 + x - 2$. Ở đây không có hạng tử nào đồng dạng, nên cả bốn tích được giữ nguyên.
:::

## Phương pháp bảng

Với các đa thức dài hơn, ta viết các tích vào một bảng. Đặt các hạng tử của một đa thức dọc theo cạnh trên và các hạng tử của đa thức kia dọc theo cạnh bên. Mỗi ô chứa tích của hạng tử ở đầu cột và hạng tử ở đầu hàng của ô đó. @fig:poly-grid cho thấy tích $\left(x^2 + 2x - 1\right)(x - 3)$.

::: figure fig:poly-grid {fig=s15-poly-grid width=0.75}
Bảng cho $\left(x^2 + 2x - 1\right)(x - 3)$. Ba hạng tử dọc cạnh trên và hai hạng tử dọc cạnh bên cho $3 \cdot 2 = 6$ ô. Các hạng tử đồng dạng nằm trên cùng một đường xiên, từ trên bên phải xuống dưới bên trái; hai ô tô màu chứa các hạng tử $x^2$ là $-3x^2$ và $2x^2$.
:::

Ta thu gọn sáu ô. Các hạng tử đồng dạng nằm trên những đường đi xuống về bên trái, vì một bước sang phải làm lũy thừa tăng 1 và một bước xuống dưới làm lũy thừa giảm 1.
$$ \left(x^2 + 2x - 1\right)(x - 3) = x^3 + (-3x^2 + 2x^2) + (-6x - x) + 3 = x^3 - x^2 - 7x + 3. $$

Bây giờ ta có thể chứng minh khẳng định ở đầu chương. Trước hết $(30 - 2x)(20 - 2x) = 4x^2 - 100x + 600$, theo @ex:poly-binomials. Khi đó
$$ V = x\left(4x^2 - 100x + 600\right) = 4x^3 - 100x^2 + 600x. $$

::: example ex:poly-grid
Tính $\left(x^2 + 3x - 1\right)\left(2x^2 - x + 4\right)$. Bảng có $3 \cdot 3 = 9$ ô.

| $\times$ | $2x^2$ | $-x$ | $4$ |
| --- | --- | --- | --- |
| $x^2$ | $2x^4$ | $-x^3$ | $4x^2$ |
| $3x$ | $6x^3$ | $-3x^2$ | $12x$ |
| $-1$ | $-2x^2$ | $x$ | $-4$ |

Ta thu gọn theo các lũy thừa: $x^4$: $2$; $x^3$: $-1 + 6 = 5$; $x^2$: $4 - 3 - 2 = -1$; $x$: $12 + 1 = 13$; hạng tử tự do: $-4$. Vậy tích là $2x^4 + 5x^3 - x^2 + 13x - 4$.
:::

::: pitfall pit:poly-missing-term
Tích của một đa thức có $k$ hạng tử và một đa thức có $l$ hạng tử có $kl$ tích trước khi ta thu gọn các hạng tử đồng dạng. Nếu bạn viết ít hơn, thì một tích bị thiếu. Lỗi thường gặp nhất là $(x + 3)(x - 2) = x^2 - 6$: hai tích ở giữa $-2x$ và $3x$ bị mất. Tích đúng là $x^2 + x - 6$. Hãy đếm các ô của bảng, hoặc các tích trên dòng của bạn, trước khi thu gọn.
:::

## Bậc của một tích

Trong mỗi tích ở trên, bậc của tích bằng tổng các bậc: $2 + 1 = 3$ với $\left(x^2 + 2x - 1\right)(x - 3)$ và $2 + 2 = 4$ với @ex:poly-grid. Hạng tử cao nhất của tích là tích của các hạng tử cao nhất: $x^2 \cdot x = x^3$ và $x^2 \cdot 2x^2 = 2x^4$. Điều này luôn đúng.

::: proposition prop:poly-degree-product (Bậc của một tích)
Cho $p$ và $q$ là các đa thức khác 0, có bậc $m$ và $n$ và hệ số cao nhất $a$ và $b$. Khi đó $pq$ khác 0, bậc của nó là $m + n$, và hệ số cao nhất của nó là $ab$.
:::

::: proof
Viết $p = ax^m + (\text{các hạng tử có bậc nhỏ hơn } m)$ và $q = bx^n + (\text{các hạng tử có bậc nhỏ hơn } n)$, với $a \ne 0$ và $b \ne 0$. Trong bảng cho $pq$, mỗi ô chứa tích của một hạng tử của $p$ và một hạng tử của $q$. Theo @prop:poly-mono-product, số mũ của nó là tổng của hai số mũ.

Ô của hai hạng tử cao nhất chứa $ax^m \cdot bx^n = abx^{m+n}$. Mọi ô khác có một hạng tử của $p$ với số mũ nhỏ hơn $m$, hoặc một hạng tử của $q$ với số mũ nhỏ hơn $n$, hoặc cả hai. Số mũ của nó nhiều nhất là $m + n - 1$. Vậy ô duy nhất có lũy thừa $x^{m+n}$ là ô của các hạng tử cao nhất, và không ô nào có lũy thừa cao hơn.

Vậy sau khi ta thu gọn các hạng tử đồng dạng, hệ số của $x^{m+n}$ trong $pq$ là $ab$, và $pq$ không có lũy thừa nào cao hơn. Vì $a \ne 0$ và $b \ne 0$ nên $ab \ne 0$. Vậy $pq$ khác 0, bậc của nó là $m + n$, và hệ số cao nhất của nó là $ab$.
:::

Chứng minh dùng sự kiện: tích của hai số khác 0 thì khác 0. Đây là lý do bậc của một tích không thể giảm, trong khi bậc của một tổng có thể giảm (@prop:poly-degree-sum).

::: corollary cor:poly-product-nonzero (Không có ước của không)
Nếu $p$ và $q$ là các đa thức và $pq = 0$, thì $p = 0$ hoặc $q = 0$.
:::

::: proof
Nếu $p \ne 0$ và $q \ne 0$ thì $pq \ne 0$ theo @prop:poly-degree-product. Vậy nếu $pq = 0$ thì một trong hai đa thức $p$ và $q$ phải bằng 0.
:::

::: example ex:poly-degree-product
(a) $\left(x^2 + 1\right)^3$ có bậc $2 + 2 + 2 = 6$ và hệ số cao nhất $1$. Tích đầy đủ là $x^6 + 3x^4 + 3x^2 + 1$.

(b) Thể tích $x(30 - 2x)(20 - 2x)$ có bậc $1 + 1 + 1 = 3$ và hệ số cao nhất $1 \cdot (-2) \cdot (-2) = 4$, như trong $4x^3 - 100x^2 + 600x$.

(c) Hạng tử tự do của một tích là tích của các hạng tử tự do, vì ô của hai hạng tử tự do là ô duy nhất không chứa $x$. Với $(x + 2)(x + 3)(x + 4)$, nó là $2 \cdot 3 \cdot 4 = 24$. Tích đầy đủ là $x^3 + 9x^2 + 26x + 24$.
:::

Tích các đa thức có các quy tắc của tích các số: $pq = qp$, $(pq)r = p(qr)$ và $p(q + r) = pq + pr$. Chẳng hạn, bảng cho $qp$ là bảng cho $pq$ với các hàng và các cột đổi chỗ cho nhau, nên nó có cùng các ô. Vậy trong $(x + 2)(x + 3)(x + 4)$ ta có thể nhân hai thừa số bất kỳ trước.

::: example ex:poly-three-factors
Để tính $(x + 2)(x + 3)(x + 4)$, trước hết $(x + 2)(x + 3) = x^2 + 5x + 6$. Khi đó
$$ \left(x^2 + 5x + 6\right)(x + 4) = x^3 + 4x^2 + 5x^2 + 20x + 6x + 24 = x^3 + 9x^2 + 26x + 24. $$
Kiểm tra tại $x = 1$: vế trái là $3 \cdot 4 \cdot 5 = 60$, và vế phải là $1 + 9 + 26 + 24 = 60$.
:::

::: pitfall pit:poly-power
Lũy thừa của một tổng không bằng tổng các lũy thừa. $(x + 3)^2$ là $(x + 3)(x + 3) = x^2 + 6x + 9$, không phải $x^2 + 9$. Kiểm tra tại $x = 1$ cho thấy điều đó: $(1 + 3)^2 = 16$, nhưng $1 + 9 = 10$. Chương 4 cho các công thức cho những bình phương như vậy.
:::

::: check chk:poly-multiplying
1. Tính $-4x\left(x^2 - 3x + 2\right)$ và $(2x - 5)(x + 3)$.
2. Tính $\left(x^2 - x + 2\right)(x + 1)$ bằng một bảng.
3. Không tính tích đầy đủ, hãy cho biết bậc, hệ số cao nhất và hạng tử tự do của $(2x^3 - 1)(3x^2 + x + 5)$.
4. Có phải $(x - 1)(x + 1) = x^2 - 1$ không? Hãy kiểm tra bằng cách khai triển.
:::
