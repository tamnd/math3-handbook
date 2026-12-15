---
title: Cộng và trừ các phương trình
source: content/S14-linear-functions/08-elimination-method/01-elm-adding.md
source_hash: "5f69c280"
translator: agent
reviewed_by: ""
---

Lan mua một quyển vở và một cây bút hết 10. Bao mua một quyển vở và hai cây bút hết 13. Bao mua nhiều hơn Lan một cây bút, và trả nhiều hơn 3. Vậy một cây bút giá 3, và khi đó một quyển vở giá 7. Viết bằng phương trình, $n + p = 10$ và $n + 2p = 13$. Ta đã trừ phương trình thứ nhất khỏi phương trình thứ hai: $(n + 2p) - (n + p) = 13 - 10$, tức là $p = 3$. Trong mục này, ta chứng minh rằng những bước như vậy luôn được phép.

## Một phương trình mới từ hai phương trình cũ

Nếu hai phương trình đều đúng, tổng các vế trái của chúng bằng tổng các vế phải. Điều đó cũng đúng với hiệu, và với một phương trình cộng với một bội của phương trình kia. Định lý sau nói nhiều hơn thế: phương trình mới có thể thay thế một trong hai phương trình cũ, và các nghiệm không thay đổi.

::: theorem thm:elm-add (Cộng một bội của một phương trình)
Cho $a$, $b$, $c$, $d$, $e$, $f$ và $k$ là các số. Hệ
$$ax + by = c, \qquad dx + ey = f$$
có cùng các nghiệm với hệ
$$ax + by = c, \qquad (d + ka)x + (e + kb)y = f + kc.$$
:::

::: proof
Cho $(x, y)$ là một nghiệm của hệ thứ nhất. Khi đó $ax + by = c$, nên $k(ax + by) = kc$. Cộng đẳng thức này vào $dx + ey = f$: ta được $dx + ey + k(ax + by) = f + kc$. Khai triển và gom lại: $(d + ka)x + (e + kb)y = f + kc$. Vậy $(x, y)$ là một nghiệm của hệ thứ hai.

Ngược lại, cho $(x, y)$ là một nghiệm của hệ thứ hai. Một lần nữa $k(ax + by) = kc$. Trừ đẳng thức này khỏi $(d + ka)x + (e + kb)y = f + kc$: ta được $dx + ey = f$. Vậy $(x, y)$ là một nghiệm của hệ thứ nhất.
:::

Với $k = 1$, ta cộng phương trình thứ nhất vào phương trình thứ hai. Với $k = -1$, ta trừ nó. @fig:elm-family minh họa định lý với các đường thẳng ở phần mở đầu.

::: figure fig:elm-family {fig=s14-elm-family width=0.55}
Hai đường thẳng $x + y = 10$ và $x - y = 4$ cắt nhau tại $(7, 3)$. Tổng của chúng, $2x = 14$, là đường thẳng đứng $x = 7$, và hiệu của chúng, $2y = 6$, là đường thẳng nằm ngang $y = 3$. Cả bốn đường thẳng đều đi qua $(7, 3)$.
:::

Mọi phương trình mới của định lý đều nhận giao điểm $(7, 3)$ làm nghiệm, nên đường thẳng của nó đi qua điểm đó. Một cách chọn $k$ khéo cho một đường thẳng có một hệ số bằng 0, và đường thẳng này dễ đọc.

## Phương pháp

::: definition def:elm-method (Phương pháp cộng đại số) {lean="none: the school name for solving a system by adding or subtracting multiples of its equations until one unknown is gone"}
**Phương pháp cộng đại số** giải một hệ hai phương trình bậc nhất theo $x$ và $y$ qua bốn bước.

1. Nếu cần, nhân một hoặc cả hai phương trình với những số khác 0, để một ẩn có hệ số bằng nhau, hoặc đối nhau, trong hai phương trình.
2. Trừ phương trình này cho phương trình kia nếu các hệ số bằng nhau, hoặc cộng hai phương trình nếu các hệ số đối nhau. Ẩn đó bị loại đi, và còn lại một phương trình một ẩn.
3. Giải phương trình một ẩn đó.
4. Đưa nghiệm của nó vào một trong hai phương trình đã cho để tìm ẩn còn lại.

Sau đó thử lại cặp số trong cả hai phương trình đã cho.
:::

“Loại” có nghĩa là “bỏ đi”. Bước 1 không làm thay đổi các nghiệm, theo Chương 6. Bước 2 không làm thay đổi các nghiệm, theo @thm:elm-add.

::: example ex:elm-sum-diff (Cộng)
Giải hệ $x + y = 10$, $x - y = 4$.

Bước 1. Các hệ số của $y$ là 1 và $-1$, đối nhau.

Bước 2. Cộng hai phương trình: $2x = 14$.

Bước 3. Vậy $x = 7$.

Bước 4. Đưa $x = 7$ vào phương trình thứ nhất: $7 + y = 10$, nên $y = 3$.

Thử lại: $7 + 3 = 10$ và $7 - 3 = 4$. Nghiệm là $(7, 3)$.
:::

::: example ex:elm-subtract (Trừ)
Giải hệ $3x + 2y = 16$, $x + 2y = 8$.

Bước 1. Các hệ số của $y$ đều bằng 2.

Bước 2. Trừ phương trình thứ hai khỏi phương trình thứ nhất: $(3x + 2y) - (x + 2y) = 16 - 8$, nên $2x = 8$.

Bước 3. Vậy $x = 4$.

Bước 4. Đưa $x = 4$ vào phương trình thứ hai: $4 + 2y = 8$, nên $y = 2$.

Thử lại: $12 + 4 = 16$ và $4 + 4 = 8$. Nghiệm là $(4, 2)$.
:::

::: example ex:elm-no-cancel (Một phản ví dụ: không có gì triệt tiêu)
Bao cộng hai phương trình của hệ $x + y = 10$, $2x + y = 13$. Bạn ấy được $3x + 2y = 23$. Phương trình này đúng với nghiệm, nhưng nó vẫn chứa cả hai ẩn, nên không giúp được gì. Các hệ số của $y$ bằng nhau, nên bạn ấy phải trừ: $(2x + y) - (x + y) = 13 - 10$ cho $x = 3$, và khi đó $y = 7$.
:::

::: pitfall pit:elm-sign (Dấu khi trừ)
Mai trừ phương trình thứ hai của hệ $2x + 3y = 13$, $2x - y = 1$ khỏi phương trình thứ nhất. Bạn ấy viết $3y - y = 2y$, nên $2y = 12$ và $y = 6$. Nhưng bạn ấy đang trừ $-y$, và $3y - (-y) = 4y$. Kết quả đúng là $4y = 12$, nên $y = 3$ và $x = 2$. Hãy đặt phương trình bị trừ trong dấu ngoặc: $(2x + 3y) - (2x - y) = 13 - 1$. Sau đó khai triển cẩn thận.
:::

::: check chk:elm-adding
1. Giải hệ $x + y = 9$, $x - y = 3$.
2. Giải hệ $2x + y = 11$, $2x - 3y = -1$.
3. Giải hệ $3x - 2y = 4$, $5x + 2y = 28$.
4. Nên cộng hay trừ hai phương trình của hệ $x + 4y = 14$, $3x + 4y = 18$? Giải hệ.
:::
