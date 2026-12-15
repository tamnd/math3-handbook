---
title: "Bậc cao hơn, và phương trình từ các nghiệm của nó"
source: content/S15-polynomials-and-quadratic-equations/06-zero-product/05-zp-higher.md
source_hash: "15f026ef"
translator: agent
reviewed_by: ""
---

Tính chất tích bằng không không quan tâm đến bậc của các nhân tử. Nếu ta có thể viết một đa thức bậc 3 hoặc bậc 4 thành tích của các nhân tử bậc 1 hoặc bậc 2, thì phương pháp của Mục 2 giải được phương trình “đa thức $= 0$”. Ở phần thứ hai của mục này, ta đảo ngược phương pháp: ta bắt đầu từ các nghiệm và xây dựng phương trình.

## Phương trình bậc ba và bậc bốn

::: example ex:zp-cubic
Giải $x^3 - 4x = 0$.

Nhân tử chung là $x$, và phần còn lại là một hiệu hai bình phương:
$$ x^3 - 4x = x(x^2 - 4) = x(x - 2)(x + 2). $$
Theo @cor:zp-three-factors, $x = 0$ hoặc $x - 2 = 0$ hoặc $x + 2 = 0$. Vậy các nghiệm là $-2$, 0 và 2. @fig:zp-cubic biểu diễn chúng là ba điểm mà đồ thị gặp trục $x$.

Một học sinh chia cho $x$ ngay từ đầu sẽ được $x^2 = 4$ và làm mất nghiệm 0, như trong @pit:zp-divide.
:::

::: figure fig:zp-cubic {fig=s15-zp-cubic width=0.5}
Đồ thị của $y = x^3 - 4x$ gặp trục $x$ tại ba nghiệm $-2$, 0 và 2.
:::

::: example ex:zp-grouping
Giải $x^3 - 2x^2 - 9x + 18 = 0$.

Không có nhân tử chung cho cả bốn hạng tử, nên ta nhóm các hạng tử thành từng cặp, như ở Chương 5:
$$ x^3 - 2x^2 - 9x + 18 = x^2(x - 2) - 9(x - 2) = (x^2 - 9)(x - 2) = (x - 3)(x + 3)(x - 2). $$
Vậy các nghiệm là 3, $-3$ và 2. Thử lại $x = 2$: $8 - 8 - 18 + 18 = 0$.
:::

::: example ex:zp-quartic
Giải $x^4 - 5x^2 + 4 = 0$.

Đa thức chỉ có các lũy thừa bậc chẵn của $x$. Hãy xem $x^2$ như một ẩn $u$: khi đó $u^2 - 5u + 4 = (u - 1)(u - 4)$. Vậy
$$ x^4 - 5x^2 + 4 = (x^2 - 1)(x^2 - 4) = (x - 1)(x + 1)(x - 2)(x + 2). $$
Một tích của bốn nhân tử bằng 0 khi và chỉ khi một nhân tử bằng 0. (Dùng @cor:zp-three-factors với nhân tử thứ ba là $(x - 2)(x + 2)$, rồi dùng lại @thm:zp-zero-product.) Vậy các nghiệm là $-2$, $-1$, 1 và 2. Chương 8 quay lại với các phương trình loại này.
:::

Không phải lúc nào cũng phân tích được một đa thức bậc 3 thành nhân tử bằng các công cụ của Chương 5. Khi phân tích được, tính chất tích bằng không hoàn tất công việc. Khi không phân tích được, ta cần các phương pháp khác, và S17 đưa ra các phương pháp đó.

## Từ các nghiệm đến phương trình

Bây giờ ta đảo ngược câu hỏi. Phương trình bậc hai nào có các nghiệm 2 và $-5$? Tính chất tích bằng không cho ngay một phương trình:
$$ (x - 2)(x + 5) = 0. $$
Các nghiệm của nó đúng là 2 và $-5$. Khai triển nó để được dạng chuẩn $x^2 + 3x - 10 = 0$. Mỗi phương trình $a(x - 2)(x + 5) = 0$ với $a \ne 0$ có cùng các nghiệm đó, ví dụ $2x^2 + 6x - 20 = 0$. @fig:zp-given-roots vẽ ba đồ thị loại này cho các nghiệm 1 và 4.

::: proposition prop:zp-given-roots (Phương trình có các nghiệm cho trước)
Cho $r$, $s$ và $a$ là các số thực, với $a \ne 0$. Các nghiệm của phương trình
$$ a(x - r)(x - s) = 0 $$
đúng là các số $r$ và $s$. Phương trình này là phương trình bậc hai, và dạng chuẩn của nó là
$$ ax^2 - a(r + s)x + ars = 0. $$
:::

::: proof
Trước hết ta tìm các nghiệm. Vì $a \ne 0$, nên @cor:zp-three-factors với ba nhân tử $a$, $x - r$ và $x - s$ cho: tích bằng 0 khi và chỉ khi $x - r = 0$ hoặc $x - s = 0$, tức là khi và chỉ khi $x = r$ hoặc $x = s$.

Sau đó ta khai triển tích:

| Bước | Lý do |
|---|---|
| $(x - r)(x - s) = x^2 - sx - rx + rs$ | tính chất phân phối, bốn tích |
| $= x^2 - (r + s)x + rs$ | thu gọn các hạng tử chứa $x$ |
| $a(x - r)(x - s) = ax^2 - a(r + s)x + ars$ | nhân mỗi hạng tử với $a$ |

Hệ số của $x^2$ là $a \ne 0$, nên phương trình là phương trình bậc hai.
:::

::: figure fig:zp-given-roots {fig=s15-zp-given-roots width=0.5}
Đồ thị của $y = a(x - 1)(x - 4)$ với $a = 1$ (nét liền), $a = \frac{1}{2}$ (nét đứt) và $a = -1$ (nét nhạt). Tất cả đều gặp trục $x$ tại cùng hai nghiệm, 1 và 4.
:::

::: example ex:zp-from-roots
(a) Tìm một phương trình bậc hai có các nghiệm $\frac{1}{2}$ và $-3$, và có hệ số nguyên.

Theo @prop:zp-given-roots, $(x - \frac{1}{2})(x + 3) = 0$ có các nghiệm này. Lấy $a = 2$ để khử phân số: $2(x - \frac{1}{2})(x + 3) = (2x - 1)(x + 3) = 2x^2 + 5x - 3$. Vậy $2x^2 + 5x - 3 = 0$ thỏa mãn. Đây là phương trình của @ex:zp-factor-2.

(b) Tìm một phương trình bậc hai có nghiệm duy nhất là 7.

Lấy $r = s = 7$: phương trình $(x - 7)^2 = 0$, hay $x^2 - 14x + 49 = 0$, có nghiệm duy nhất 7.
:::

Dạng chuẩn trong @prop:zp-given-roots cho thấy một quy luật. Khi $a = 1$, hệ số của $x$ là số đối của tổng các nghiệm, và hạng tử tự do là tích của chúng. Trong ví dụ ở trên, $-(2 + (-5)) = 3$ và $2 \cdot (-5) = -10$. Chương 11 nghiên cứu quy luật này cho mọi phương trình bậc hai (@thm:vieta-factor).

Mệnh đề cũng cho thấy rằng phương trình có các nghiệm cho trước không phải là duy nhất: mỗi số $a$ khác 0 cho một phương trình. Trong @fig:zp-given-roots, các đường cong khác nhau, nhưng chúng gặp trục $x$ tại cùng hai điểm. Ở S17, cùng ý tưởng đó xây dựng các đa thức có bậc $n$ bất kỳ từ $n$ nghiệm cho trước, và chỉ ra rằng một đa thức như vậy có nhiều nhất $n$ nghiệm.

::: pitfall pit:zp-sign-of-root (Dấu trong nhân tử)
Nghiệm $r$ cho nhân tử $x - r$, với dấu trừ. Vậy nghiệm $-5$ cho $x - (-5) = x + 5$, không phải $x - 5$. Hãy kiểm tra bằng cách thay nghiệm vào nhân tử: kết quả phải bằng 0.
:::

::: check chk:zp-higher
1. Giải $2x^3 - 18x = 0$.
2. Giải $x^3 + x^2 - 4x - 4 = 0$.
3. Tìm một phương trình bậc hai ở dạng chuẩn có các nghiệm 3 và $-4$.
4. Tìm một phương trình bậc hai có hệ số nguyên và có các nghiệm $\frac{2}{3}$ và 1.
:::
