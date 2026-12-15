---
title: "Các bước làm mất hoặc thêm nghiệm"
source: content/S15-polynomials-and-quadratic-equations/06-zero-product/03-zp-pitfalls.md
source_hash: "b046a76d"
translator: agent
reviewed_by: ""
---

Khi giải một phương trình, ta biến đổi nó từng bước thành các phương trình đơn giản hơn. Ở S11, ta đã gọi hai phương trình là tương đương khi chúng có cùng các nghiệm, và ta đã thấy rằng một số bước giữ nguyên các nghiệm còn một số bước thì không (@sec:steps-that-change-solutions). Cộng cùng một số vào hai vế là an toàn. Nhân hai vế với cùng một số là an toàn khi số đó khác 0. Với phương trình bậc hai, có ba bước khác rất hấp dẫn, và mỗi bước đều có thể làm thay đổi các nghiệm. Mục này xem xét từng bước và đưa ra một bước an toàn để dùng thay thế.

## Chia cho một biểu thức

Hãy xem phương trình $x^2 = 3x$. Một học sinh vội vàng chia hai vế cho $x$ và được $x = 3$. Số 3 là một nghiệm, vì $9 = 9$. Nhưng số 0 cũng là một nghiệm, vì $0 = 0$, và học sinh vội vàng đó đã làm mất nó.

Lỗi nằm ở phép chia. Ta chỉ có thể chia hai vế cho $x$ khi $x \ne 0$, và học sinh đó không biết $x$ có bằng 0 hay không. Phương pháp an toàn chuyển mọi hạng tử sang một vế rồi phân tích thành nhân tử:
$$ x^2 - 3x = 0, \qquad x(x - 3) = 0, \qquad x = 0 \ \text{hoặc} \ x = 3. $$
@fig:zp-lost-root biểu diễn hai nghiệm là hai điểm mà đồ thị của $y = x^2$ và $y = 3x$ gặp nhau.

::: figure fig:zp-lost-root {fig=s15-zp-lost-root width=0.5}
Parabol $y = x^2$ và đường thẳng $y = 3x$ gặp nhau tại hai điểm, tại $x = 0$ và tại $x = 3$. Phép chia cho $x$ chỉ tìm được điểm $(3, 9)$.
:::

::: pitfall pit:zp-divide (Đừng chia cho ẩn)
Đừng chia hai vế của một phương trình cho một biểu thức chứa ẩn. Nếu biểu thức đó có thể bằng 0, thì phép chia làm mất các nghiệm làm cho nó bằng 0. Hãy chuyển mọi hạng tử sang một vế và đặt biểu thức đó ra ngoài làm nhân tử.
:::

Mệnh đề sau cho biết chính xác điều gì xảy ra khi hai vế có một nhân tử chung.

::: proposition prop:zp-cancel (Giản ước một nhân tử chung)
Cho $A$, $B$ và $C$ là các số thực. Khi đó $AC = BC$ khi và chỉ khi $A = B$ hoặc $C = 0$.
:::

::: proof
Ta viết phương trình dưới một dạng khác và dùng tính chất tích bằng không.

| Bước | Lí do |
|---|---|
| $AC = BC$ đúng khi và chỉ khi $AC - BC = 0$ | trừ $BC$ ở hai vế, hoặc cộng nó trở lại |
| $AC - BC = (A - B)C$ | tính chất phân phối |
| $(A - B)C = 0$ khi và chỉ khi $A - B = 0$ hoặc $C = 0$ | @thm:zp-zero-product |
| $A - B = 0$ khi và chỉ khi $A = B$ | cộng $B$ vào hai vế, hoặc trừ nó đi |

Gộp bốn dòng lại ta được: $AC = BC$ khi và chỉ khi $A = B$ hoặc $C = 0$.
:::

Vậy khi giản ước $C$, ta giữ được các nghiệm của $A = B$, nhưng ta phải tự thêm vào các nghiệm của $C = 0$.

::: example ex:zp-cancel-1
Giải $x(x - 5) = 2(x - 5)$.

Nhân tử chung là $C = x - 5$. Theo @prop:zp-cancel, $x = 2$ hoặc $x - 5 = 0$. Vậy các nghiệm là 2 và 5. Thử lại: $2 \cdot (-3) = 2 \cdot (-3)$, và $5 \cdot 0 = 2 \cdot 0$.

Học sinh vội vàng chia cho $x - 5$ chỉ tìm được 2.
:::

::: example ex:zp-cancel-2
Giải $(x + 1)^2 = 4(x + 1)$.

Viết vế trái thành $(x + 1)(x + 1)$. Theo @prop:zp-cancel, $x + 1 = 4$ hoặc $x + 1 = 0$. Vậy $x = 3$ hoặc $x = -1$. Thử lại: $16 = 4 \cdot 4$, và $0 = 4 \cdot 0$.
:::

## Xem một tích khác không như một tích bằng không

Tính chất tích bằng không chỉ nói về số 0. Hãy xem phương trình
$$ (x - 2)(x + 3) = 6. $$
Một học sinh bắt chước phương pháp của Mục 1 viết “$x - 2 = 6$ hoặc $x + 3 = 6$”, và được 8 và 3. Hãy thử chúng. Với $x = 8$, tích là $6 \cdot 11 = 66$, không phải 6. Với $x = 3$, tích là $1 \cdot 6 = 6$, nên 3 là một nghiệm. Nhưng đây là may mắn, không phải lập luận: một tích bằng 6 không cho ta biết một thừa số bằng 6. Tích đó có thể là $2 \cdot 3$, hoặc $12 \cdot \frac{1}{2}$, hoặc $(-1) \cdot (-6)$, v.v.

Phương pháp an toàn trước hết làm cho vế phải bằng 0:
$$ x^2 + x - 6 = 6, \qquad x^2 + x - 12 = 0, \qquad (x + 4)(x - 3) = 0. $$
Vậy $x = -4$ hoặc $x = 3$. Thử lại $x = -4$: $(-6) \cdot (-1) = 6$. Học sinh viết 8 và 3 đã làm mất nghiệm $-4$ và thêm vào nghiệm sai 8.

@fig:zp-product-six biểu diễn các nghiệm là các điểm mà đồ thị của $y = (x - 2)(x + 3)$ gặp đường thẳng $y = 6$.

::: figure fig:zp-product-six {fig=s15-zp-product-six width=0.5}
Đồ thị của $y = (x - 2)(x + 3)$ gặp đường thẳng $y = 6$ tại $x = -4$ và tại $x = 3$. Số 8, từ phương pháp sai, không có ở đó.
:::

::: pitfall pit:zp-not-zero (Chỉ một tích bằng không mới tách được)
Từ $PQ = 6$, bạn không thể nói “$P = 6$ hoặc $Q = 6$”. Tính chất tích bằng không chỉ tách một tích khi tích đó bằng 0. Trước hết hãy chuyển mọi hạng tử sang một vế để vế kia bằng 0, rồi khai triển và phân tích thành nhân tử lại.
:::

## Bình phương hai vế

Bước thứ ba đi theo chiều ngược lại: nó không làm mất nghiệm, nhưng có thể thêm nghiệm. Nếu $A = B$, thì $A^2 = B^2$. Nhưng $A^2 = B^2$ không cho $A = B$: ví dụ $3^2 = (-3)^2$. Mệnh đề sau cho biết chính xác $A^2 = B^2$ cho ta điều gì.

::: proposition prop:zp-squaring (Các bình phương bằng nhau)
Cho $A$ và $B$ là các số thực. Khi đó $A^2 = B^2$ khi và chỉ khi $A = B$ hoặc $A = -B$.
:::

::: proof
| Bước | Lí do |
|---|---|
| $A^2 = B^2$ đúng khi và chỉ khi $A^2 - B^2 = 0$ | trừ $B^2$ ở hai vế, hoặc cộng nó trở lại |
| $A^2 - B^2 = (A - B)(A + B)$ | hiệu hai bình phương (Chương 4) |
| $(A - B)(A + B) = 0$ khi và chỉ khi $A - B = 0$ hoặc $A + B = 0$ | @thm:zp-zero-product |
| $A - B = 0$ khi và chỉ khi $A = B$, và $A + B = 0$ khi và chỉ khi $A = -B$ | cộng $B$, hoặc trừ $B$, ở hai vế |

Vậy $A^2 = B^2$ khi và chỉ khi $A = B$ hoặc $A = -B$.
:::

Vậy khi bình phương hai vế của $A = B$, ta được các nghiệm của $A = B$ và cả các nghiệm của $A = -B$. Các nghiệm thêm này không phải là nghiệm của phương trình ban đầu.

::: example ex:zp-squaring
Giải $x = \sqrt{2x + 3}$.

Bình phương hai vế: $x^2 = 2x + 3$, nên $x^2 - 2x - 3 = 0$ và $(x - 3)(x + 1) = 0$. Điều này cho $x = 3$ hoặc $x = -1$.

Bây giờ ta phải thử lại, vì phép bình phương có thể thêm nghiệm. Với $x = 3$: $\sqrt{9} = 3$, nên 3 là một nghiệm. Với $x = -1$: $\sqrt{1} = 1$, không phải $-1$. Vậy $-1$ không phải là một nghiệm. Nó là một nghiệm của $x = -\sqrt{2x + 3}$, phương trình $A = -B$ của @prop:zp-squaring. Nghiệm duy nhất là 3.
:::

@fig:zp-extra-root cho thấy vì sao. Đường thẳng $y = x$ chỉ gặp đường cong nét liền $y = \sqrt{2x + 3}$ một lần. Phép bình phương còn đưa vào đường cong nét đứt $y = -\sqrt{2x + 3}$, và đường thẳng gặp đường cong đó tại nghiệm sai.

::: figure fig:zp-extra-root {fig=s15-zp-extra-root width=0.5}
Đường thẳng $y = x$ gặp $y = \sqrt{2x + 3}$ (nét liền) tại $(3, 3)$. Điểm $(-1, -1)$ (rỗng) nằm trên đường cong nét đứt $y = -\sqrt{2x + 3}$, nên $-1$ là một nghiệm thừa mà phép bình phương đã thêm vào.
:::

::: pitfall pit:zp-check-squares (Thử lại sau khi bình phương)
Sau khi bình phương hai vế, việc thử lại ở Bước 5 là bắt buộc. Mỗi số mà bạn tìm được phải được thay lại vào phương trình ban đầu, và bạn phải loại bỏ các số không thỏa mãn.
:::

## Bảng các bước

Bảng sau tập hợp các bước của mục này và của S11.

| Bước trên hai vế | Ảnh hưởng tới các nghiệm |
|---|---|
| cộng hoặc trừ cùng một biểu thức | không thay đổi |
| nhân hoặc chia cho một số khác 0 | không thay đổi |
| chia cho một biểu thức chứa ẩn | có thể làm mất các nghiệm làm cho nó bằng 0 |
| tách $PQ = k$ với $k \ne 0$ thành $P = k$ hoặc $Q = k$ | sai: có thể làm mất nghiệm và thêm nghiệm sai |
| bình phương hai vế | có thể thêm các nghiệm của $A = -B$ |

Hai dòng đầu là các bước an toàn. Sau một bước ở ba dòng cuối, hãy suy nghĩ lại: tìm các nghiệm bị mất bằng @prop:zp-cancel, hoặc thử lại mọi nghiệm trong phương trình ban đầu.

::: check chk:zp-pitfalls
1. Một học sinh giải $x^2 = 5x$ và chỉ được $x = 5$. Nghiệm nào bị thiếu, và vì sao?
2. Giải $x(x + 4) = 3(x + 4)$.
3. Giải $(x - 1)(x + 2) = 4$.
4. Giải $x = \sqrt{x + 6}$. Số nào không thỏa mãn khi thử lại?
:::
