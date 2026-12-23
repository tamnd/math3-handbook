---
title: "Khi sự hội tụ hỏng"
source: content/A10-homological-algebra/09-double-filtered/07-dbcx-fails.md
source_hash: "4eb9d70c"
translator: agent
reviewed_by: ""
---

## Một nửa mặt phẳng với các hàng khớp

Các trang của một phức có lọc tồn tại mà không cần giả thiết nào, nhưng sự hội tụ cần một giả thiết. Phức kép tiếp theo có mọi hàng khớp và nằm trong nửa mặt phẳng $q \geq 0$.

::: proposition prop:dbcx-half-plane (Một nửa mặt phẳng các $\mathbb{Z}/4$) {lean="none: phát biểu dùng hai dãy phổ của một phức kép, mà Mathlib không có"}
Cho $C^{p,q} = \mathbb{Z}/4$ với mọi $p \in \mathbb{Z}$ và $q \geq 0$, và $C^{p,q} = 0$ với $q < 0$. Cho $d_I$ và $d_{II}$ là phép nhân với $2$. Khi đó mọi hàng là khớp, và

1. $H^n(\operatorname{Tot}^{\oplus}(C)) \cong \mathbb{Z}/2$ với mọi $n$;
2. $\operatorname{Tot}^{\Pi}(C)$ là acyclic.
:::

::: proof
Các hình vuông giao hoán, và $2 \cdot 2 = 0$. Các hàng là phức của @eq:chcx-periodic, và chúng là khớp.

*Phần 1.* Dãy thứ nhất hội tụ đến $H(\operatorname{Tot}^{\oplus}(C))$ theo @thm:dbcx-double. Các cột là khớp trừ tại $q = 0$, nơi hạt nhân của $d_{II}$ là $2\mathbb{Z}/4$. Vậy ${}^{I}E_1^{p,0} = 2\mathbb{Z}/4$, và mọi vị trí khác là $0$. Vi phân $d_1$ là phép nhân với $2$, nên nó là $0$. Mọi vi phân khác bắt đầu hoặc kết thúc trong một hàng là $0$. Vậy $H^n = {}^{I}E_\infty^{n,0} \cong \mathbb{Z}/2$.

*Phần 2.* Cho $x = (x_q)_{q \geq 0}$ với $x_q \in C^{n-q,\,q}$ là một đối chu trình của $\operatorname{Tot}^{\Pi}(C)$. Ta tìm các $y_q \in C^{n-1-q,\,q}$ với
$$ d_Iy_q = x_q - (-1)^{n-q}\,d_{II}y_{q-1} \qquad (q \geq 0, \ y_{-1} = 0) . $$ {#eq:dbcx-infinite}
Khi đó $Dy = x$. Giả sử đã tìm được $y_0, \dots, y_{q-1}$, và cho $w_q$ là vế phải. Phương trình $Dx = 0$ nói rằng $d_Ix_q = -(-1)^{n-q+1}d_{II}x_{q-1} = (-1)^{n-q}d_{II}x_{q-1}$. Vậy $d_Iw_q = (-1)^{n-q}d_{II}(x_{q-1} - d_Iy_{q-1})$. Theo phương trình ngay trước, đây là một bội của $d_{II}d_{II}y_{q-2} = 0$. Hàng là khớp, nên $y_q$ tồn tại.
:::

Lớp trong phần 1 là lớp của phần tử $2$ tại $(n, 0)$. Trong hàng, nó là $d_I(1)$. Để bỏ nó đi, ta lấy $y_0 = 1$, và việc này để lại $\pm 2$ tại $(n - 1, 1)$. Vậy ta cần $y_1 = \pm 1$, và cứ như thế (@fig:dbcx-half-plane). Theo @eq:dbcx-infinite, mọi $y_q$ là lẻ, nên không phần tử nào trong số chúng là $0$. Bậc thang $y$ là một phần tử của tích, nhưng không là một phần tử của tổng.

::: figure fig:dbcx-half-plane {fig=a10-dbcx-half-plane width=0.95}
Nửa mặt phẳng các $\mathbb{Z}/4$. Phần tử $2$ tại $(n, 0)$ là ảnh của $1$ từ bên trái. Khi đó một sai số $2$ xuất hiện cao hơn một bước và lệch sang trái một bước, và nó cần một lần sửa mới. Bậc thang không bao giờ kết thúc, nên trong $\operatorname{Tot}^{\oplus}$ lớp của $2$ khác $0$.
:::

Dãy thứ hai có ${}^{II}E_1 = 0$, và nó không hội tụ đến $H(\operatorname{Tot}^{\oplus}(C))$. Bộ lọc theo hàng là vét cạn, nhưng ${}^{II}F^p\operatorname{Tot}(C)^n$ khác $0$ với mọi $p$. Vậy @thm:dbcx-bounded-below không áp dụng được. Với $\operatorname{Tot}^{\Pi}$, các vai trò đổi chỗ. Ở đó, bộ lọc theo cột không vét cạn.

## Một bộ lọc không đầy đủ

::: example ex:dbcx-not-complete (Mọi tầng là acyclic)
Cho $C$ là $\mathbb{Z} \xrightarrow{3} \mathbb{Z}$ ở các bậc $0$ và $1$. Cho $F^pC = 2^pC$ với $p \geq 0$ và $F^pC = C$ với $p < 0$. Mỗi tầng $p \geq 0$ là $\mathbb{Z}/2 \xrightarrow{3} \mathbb{Z}/2$, và đây là một đẳng cấu. Vậy $E_1 = 0$. Nhưng $H^1(C) = \mathbb{Z}/3$.

Bộ lọc là vét cạn, và $\bigcap_p F^pC = 0$. Nó không bị chặn dưới. Nhóm $F^pH^1(C)$ là toàn bộ $\mathbb{Z}/3$ với mỗi $p$, vì $2^p$ khả nghịch modulo $3$. Các tầng chỉ nhìn thấy một số qua các chữ số nhị phân cuối của nó, và với các chữ số này $3$ là khả nghịch: chuỗi $3^{-1} = 1 - 2 + 4 - 8 + \cdots$ hội tụ trong các số nguyên $2$-adic. Nếu ta thay $\mathbb{Z}$ bằng bổ sung của nó, thì phức là acyclic, và trang và giới hạn lại phù hợp với nhau.
:::

Vậy trước khi dùng một trang, hãy kiểm tra rằng bộ lọc của nó đạt đến mọi phần tử và là $0$ khi đi đủ xa ở mỗi bậc. Cũng có các định lý cho các bộ lọc đầy đủ [@weibel1994, Section 5.5], nhưng chúng ta không cần chúng.

::: check chk:dbcx-fails
1. Trong @prop:dbcx-half-plane, bỏ mọi vị trí với $p < 0$. Bây giờ đối đồng điều của phức toàn phần là gì?
2. Trong @ex:dbcx-not-complete, thay $3$ bằng $4$. Các trang là gì, và giới hạn có đúng không?
3. Vì sao $\operatorname{Tot}^{\oplus}(C)$ trong @prop:dbcx-half-plane không là một phản ví dụ cho @thm:chcx-acyclic-rows?
:::
