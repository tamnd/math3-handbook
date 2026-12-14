---
title: Nghiệm và hệ số
source: content/S23-vectors-and-complex-numbers/11-every-polynomial/04-roots-and-coefficients.md
source_hash: "082cfdc9"
translator: agent
reviewed_by: ""
---

Ở các tập trước, bạn đã gặp tổng và tích các nghiệm của phương trình bậc hai. Cách phân tích @eq:fta-linear-factors cho các quy tắc tương tự với mọi bậc, và trên $\mathbb{C}$ các quy tắc này đúng mà không có ngoại lệ.

## Bậc hai và bậc ba

Nhân hai nhân tử ra:
$$ (z - z_1)(z - z_2) = z^2 - (z_1 + z_2)\,z + z_1 z_2. $$
Vậy với $z^2 + bz + c = (z - z_1)(z - z_2)$, so sánh các hệ số ta được $z_1 + z_2 = -b$ và $z_1 z_2 = c$. Trong @ex:fta-quadratic, các nghiệm $2 + i$ và $-i$ có tổng bằng $2$ và tích bằng $(2 + i)(-i) = 1 - 2i$, và đa thức là $z^2 - 2z + (1 - 2i)$.

Với ba nhân tử, ta nhân thêm một lần nữa:
$$ (z - z_1)(z - z_2)(z - z_3) = z^3 - (z_1 + z_2 + z_3)\,z^2 + (z_1 z_2 + z_1 z_3 + z_2 z_3)\,z - z_1 z_2 z_3. $$ {#eq:fta-cubic}
Mỗi hệ số là một tổng các tích của các nghiệm, và các dấu đan xen nhau.

## Quy tắc tổng quát

::: theorem thm:fta-vieta (Hệ thức Vieta)
Cho $p(z) = a_n z^n + a_{n - 1} z^{n - 1} + \dots + a_0$ với $a_n \ne 0$ có các nghiệm $z_1, \dots, z_n$, mỗi nghiệm được đếm theo bội của nó. Với $k = 1, \dots, n$, gọi $e_k$ là tổng của mọi tích gồm $k$ nghiệm có chỉ số khác nhau. Khi đó
$$ e_k = (-1)^k\,\frac{a_{n - k}}{a_n}. $$
Nói riêng,
$$ z_1 + z_2 + \dots + z_n = -\frac{a_{n - 1}}{a_n}, \qquad z_1 z_2 \cdots z_n = (-1)^n\,\frac{a_0}{a_n}. $$ {#eq:fta-vieta}
:::

::: proof
Theo @cor:fta-linear-factors, $p(z) = a_n (z - z_1) \cdots (z - z_n)$. Để khai triển tích của $n$ ngoặc, từ mỗi ngoặc ta chọn hoặc $z$ hoặc $-z_j$, rồi cộng kết quả của mọi cách chọn. Một cách chọn lấy $-z_j$ từ đúng $k$ ngoặc cho $(-1)^k$ nhân với một tích của $k$ nghiệm nhân với $z^{n - k}$. Vậy hệ số của $z^{n - k}$ trong tích các ngoặc là $(-1)^k e_k$. Cũng hệ số đó trong $p$ là $a_{n - k}$. Do đó $a_n (-1)^k e_k = a_{n - k}$. Nhân hai vế với $\frac{(-1)^k}{a_n}$, và dùng $(-1)^{2k} = 1$.
:::

::: lean thm:fta-vieta
:::

Tổng các nghiệm chia cho $n$ là trọng tâm của các nghiệm, tức là điểm trung bình của chúng. Theo @eq:fta-vieta, điểm này bằng $-\frac{a_{n - 1}}{n\,a_n}$, và ta đọc được nó từ hai hệ số mà không cần giải phương trình (@fig:fta-vieta).

::: figure fig:fta-vieta {fig=s23-fta-vieta width=0.95}
Trọng tâm của các nghiệm (chấm rỗng) là $-\frac{a_{n - 1}}{n\,a_n}$. (a) Các nghiệm $3$, $i$, $-i$ của $z^3 - 3z^2 + z - 3$ có trọng tâm $\frac{3}{3} = 1$. (b) Các nghiệm của $z^3 - z + 1$ có trọng tâm $0$, vì hệ số của $z^2$ bằng $0$.
:::

::: example ex:fta-unity-vieta
Với $n \ge 2$, áp dụng @eq:fta-vieta cho $z^n - 1$, đa thức có các nghiệm là các căn bậc $n$ của đơn vị. Hệ số của $z^{n - 1}$ bằng $0$, nên tổng các nghiệm bằng $0$. Hệ số tự do bằng $-1$, nên tích các nghiệm bằng $(-1)^n \cdot (-1) = (-1)^{n + 1} = (-1)^{n - 1}$. Đây chính là tổng và tích ở Chương 10, nhưng ở đây ta tìm được mà không cần đến góc.
:::

::: example ex:fta-sum-squares
Gọi $z_1, z_2, z_3$ là các nghiệm của $z^3 - z + 1$. Tính $z_1^2 + z_2^2 + z_3^2$.

Các nghiệm không phải là những số đẹp, nhưng ta không cần đến chúng. Theo @eq:fta-cubic, $e_1 = z_1 + z_2 + z_3 = 0$ và $e_2 = z_1 z_2 + z_1 z_3 + z_2 z_3 = -1$. Ta có
$$ (z_1 + z_2 + z_3)^2 = z_1^2 + z_2^2 + z_3^2 + 2\,e_2, $$
nên $z_1^2 + z_2^2 + z_3^2 = e_1^2 - 2e_2 = 0 + 2 = 2$. Kiểm tra bằng các nghiệm gần đúng $-1.3247$ và $0.6624 \pm 0.5623\,i$ cho $1.7549 + 2(0.4387 - 0.3162) = 2.0000$.
:::

::: example ex:fta-build
Tìm đa thức có hệ số thực, hệ số cao nhất bằng $1$ và bậc nhỏ nhất nhận $2$ và $1 + i$ làm nghiệm.

Theo @thm:fta-conjugate-roots, $1 - i$ cũng là một nghiệm. Ba nghiệm có tổng $e_1 = 4$, tổng các tích từng đôi $e_2 = 2(1 + i) + 2(1 - i) + (1 + i)(1 - i) = 4 + 2 = 6$, và tích $e_3 = 2 \cdot 2 = 4$. Theo @eq:fta-cubic, đa thức cần tìm là $z^3 - 4z^2 + 6z - 4$.
:::

::: pitfall pit:fta-vieta-signs (Dấu và hệ số cao nhất)
Các dấu trong @thm:fta-vieta đan xen nhau, và mỗi công thức đều chia cho $a_n$. Với $2z^3 + 4z^2 - 6$, tổng các nghiệm là $-\frac{4}{2} = -2$, không phải $4$, và tích là $(-1)^3\,\frac{-6}{2} = 3$. Các công thức cũng đếm mỗi nghiệm theo bội của nó: các nghiệm của $(z - 1)^2(z + 2)$ có tổng $1 + 1 - 2 = 0$.
:::

::: check chk:fta-vieta
1. Cho biết tổng và tích các nghiệm của $z^4 - 2z^3 + iz + 5$.
2. Tìm đa thức có hệ số cao nhất bằng $1$ và có các nghiệm $1$, $-1$ và $2i$.
3. Các nghiệm của $z^2 + bz + c$ là $3 + i$ và $1 - 2i$. Tìm $b$ và $c$.
:::
