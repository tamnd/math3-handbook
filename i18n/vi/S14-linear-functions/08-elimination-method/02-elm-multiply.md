---
title: Nhân trước
source: content/S14-linear-functions/08-elimination-method/02-elm-multiply.md
source_hash: "0ab11347"
translator: agent
reviewed_by: ""
---

Xét hệ $x + 2y = 7$, $3x - y = 7$. Cộng hai phương trình cho $4x + y = 14$, và trừ cho $-2x + 3y = 0$. Không cách nào loại được một ẩn. Nhưng các hệ số của $y$ là 2 và $-1$. Nếu ta nhân phương trình thứ hai với 2, chúng trở thành 2 và $-2$, đối nhau. Trong mục này, ta nhân trước, rồi mới cộng hoặc trừ.

## Vì sao được phép nhân

::: proposition prop:elm-multiply (Nhân, rồi cộng)
Cho $a$, $b$, $c$, $d$, $e$, $f$, $h$ và $k$ là các số với $h \neq 0$. Hệ $ax + by = c$, $dx + ey = f$ có cùng các nghiệm với hệ
$$ax + by = c, \qquad (hd + ka)x + (he + kb)y = hf + kc.$$
:::

::: proof
Vì $h \neq 0$, nhân phương trình thứ hai với $h$ không làm thay đổi các nghiệm, theo Chương 6. Vậy hệ có cùng các nghiệm với hệ $ax + by = c$, $hdx + hey = hf$. Theo @thm:elm-add, cộng $k$ lần phương trình thứ nhất vào phương trình thứ hai cũng không làm thay đổi các nghiệm. Ta được hệ thứ hai của mệnh đề.
:::

Điều kiện $h \neq 0$ là quan trọng. Nếu ta nhân một phương trình với 0, ta được $0 = 0$, và thông tin trong phương trình đó bị mất.

## Các ví dụ

@fig:elm-multiply cho thấy hệ ở phần mở đầu và đường thẳng mà phương pháp cộng đại số cho.

::: figure fig:elm-multiply {fig=s14-elm-multiply width=0.55}
Hai đường thẳng $x + 2y = 7$ và $3x - y = 7$ cắt nhau tại $(3, 2)$. Hai lần phương trình thứ hai, cộng vào phương trình thứ nhất, cho $7x = 21$. Đường thẳng $x = 3$ của nó đi qua cùng điểm đó.
:::

::: example ex:elm-roadmap (Nhân một phương trình)
Giải hệ $x + 2y = 7$, $3x - y = 7$.

Bước 1. Nhân phương trình thứ hai với 2: $6x - 2y = 14$. Bây giờ $y$ có các hệ số 2 và $-2$.

Bước 2. Cộng phương trình này vào phương trình thứ nhất: $7x = 21$.

Bước 3. Vậy $x = 3$.

Bước 4. Đưa $x = 3$ vào phương trình thứ nhất: $3 + 2y = 7$, nên $y = 2$.

Thử lại: $3 + 4 = 7$ và $9 - 2 = 7$. Nghiệm là $(3, 2)$.
:::

::: example ex:elm-both (Nhân cả hai phương trình)
Giải hệ $2x + 3y = 12$, $5x - 4y = 7$.

Bước 1. Để loại $y$, ta làm cho các hệ số của nó thành 12 và $-12$. Nhân phương trình thứ nhất với 4 và phương trình thứ hai với 3: $8x + 12y = 48$ và $15x - 12y = 21$.

Bước 2. Cộng: $23x = 69$.

Bước 3. Vậy $x = 3$.

Bước 4. Đưa $x = 3$ vào phương trình thứ nhất: $6 + 3y = 12$, nên $y = 2$.

Thử lại: $6 + 6 = 12$ và $15 - 8 = 7$. Nghiệm là $(3, 2)$.
:::

Trong Chương 7, ta đã giải cùng hệ này bằng phương pháp thế, với một phân số ở Bước 1. Ở đây không có phân số nào xuất hiện. Nếu muốn loại $x$, hãy nhân với 5 và với 2 để được các hệ số 10 và 10, rồi trừ.

::: example ex:elm-zero-times (Một phản ví dụ: nhân với 0)
Tuan muốn loại $x$ khỏi hệ $x + 2y = 7$, $3x - y = 7$. Bạn ấy nhân phương trình thứ hai với 0 và được $0 = 0$. Điều này đúng, nhưng hệ $x + 2y = 7$, $0 = 0$ có vô số nghiệm, chẳng hạn $(7, 0)$ và $(1, 3)$. Tuan đã làm mất phương trình thứ hai. @prop:elm-multiply cần $h \neq 0$. Để loại $x$, hãy nhân phương trình thứ nhất với 3 rồi trừ nó khỏi phương trình thứ hai: $-7y = -14$, nên $y = 2$.
:::

::: pitfall pit:elm-both-sides (Nhân cả hai vế)
Lan nhân $3x - y = 7$ với 2 và viết $6x - 2y = 7$. Bạn ấy đã nhân vế trái nhưng không nhân vế phải. Phương trình mới phải là $6x - 2y = 14$. Hãy nhân mọi hạng tử của phương trình, ở cả hai vế.
:::

::: check chk:elm-multiply
1. Giải hệ $x + 3y = 10$, $2x - y = 6$.
2. Giải hệ $3x + 2y = 12$, $2x + 3y = 13$.
3. Giải hệ $4x - 3y = 1$, $3x + 2y = 22$.
4. Mai nhân $2x + y = 5$ với 3 và viết $6x + 3y = 5$. Bạn ấy sai ở đâu?
:::
