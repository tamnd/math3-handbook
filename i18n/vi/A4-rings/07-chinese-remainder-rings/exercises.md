---
title: Bài tập
source: content/A4-rings/07-chinese-remainder-rings/exercises.md
source_hash: "9f5eb349"
translator: agent
reviewed_by: ""
---

::: exercise exr:rcrt-system {level=1}
1. Dùng @alg:rcrt-integers để giải $x \equiv 1 \pmod 4$, $x \equiv 2 \pmod 9$ và $x \equiv 3 \pmod 5$. Cho các phần tử $e_1$, $e_2$, $e_3$ và nghiệm nằm giữa $0$ và $179$.
2. Các môđun của hệ $x \equiv 3 \pmod 4$, $x \equiv 5 \pmod 6$ không nguyên tố cùng nhau. Chứng minh rằng hệ có nghiệm, và tìm mọi nghiệm.
3. Chứng minh rằng $x \equiv 1 \pmod 4$, $x \equiv 2 \pmod 6$ vô nghiệm.
:::

::: exercise exr:rcrt-idempotents-z12 {level=1}
1. Tìm mọi phần tử lũy đẳng của $\mathbb{Z}/12$ bằng cách bình phương mười hai lớp.
2. Đối chiếu danh sách của bạn với @prop:rcrt-idempotents-zn.
3. Lấy $e = 4$. Tìm các vành $4 \cdot \mathbb{Z}/12$ và $9 \cdot \mathbb{Z}/12$, các phần tử đơn vị của chúng, và các vành $\mathbb{Z}/n$ mà chúng đẳng cấu với.
:::

::: exercise exr:rcrt-three-values {level=1}
1. Tìm $f$ trong $\mathbb{Q}[x]$ có bậc không quá $2$ với $f(-1) = 2$, $f(1) = 0$ và $f(2) = 5$, bằng cơ sở Lagrange.
2. Tìm $f$ trong $\mathbb{F}_7[x]$ có bậc không quá $2$ với $f(0) = 1$, $f(1) = 2$ và $f(2) = 4$.
:::

::: exercise exr:rcrt-x-and-x-minus-1 {level=2}
1. Chứng minh rằng các iđêan $(x)$ và $(x - 1)$ của $\mathbb{Z}[x]$ nguyên tố cùng nhau, và tích của chúng là $(x^2 - x)$.
2. Chứng minh rằng $\mathbb{Z}[x]/(x^2 - x) \cong \mathbb{Z} \times \mathbb{Z}$ qua $f \mapsto (f(0), f(1))$.
3. Tìm các phần tử $e_1$ và $e_2$ trong chứng minh của @thm:rcrt-crt, và kiểm tra rằng các lớp của chúng lũy đẳng.
4. Chứng minh rằng $\mathbb{Z}[x]/(x^2 - 2x)$ không đẳng cấu với $\mathbb{Z} \times \mathbb{Z}$ qua cùng ánh xạ đó. Tìm một cặp số nguyên không phải là một cặp giá trị $(f(0), f(2))$.
:::

::: exercise exr:rcrt-product-intersection {level=2}
1. Chứng minh rằng $(I \cap J)(I + J) \subseteq IJ$ với mọi iđêan $I$ và $J$ của một vành giao hoán.
2. Suy ra @prop:rcrt-product-inter cho hai iđêan.
3. Tìm $IJ$ và $I \cap J$ với các iđêan $I = (x)$ và $J = (x, y)$ của $\mathbb{Q}[x, y]$, và chứng minh rằng chúng khác nhau.
:::

::: exercise exr:rcrt-gaussian-5 {level=2}
1. Dùng @prop:ufd-gaussian-mod-p và phân tích $x^2 + 1 = (x - 2)(x + 2)$ trên $\mathbb{F}_5$ để chứng minh rằng $\mathbb{Z}[i]/(5) \cong \mathbb{F}_5 \times \mathbb{F}_5$.
2. Tìm hai phần tử lũy đẳng của $\mathbb{Z}[i]/(5)$ khác $0$ và $1$, dưới dạng $a + bi$ với $0 \leq a, b \leq 4$, và kiểm tra rằng chúng lũy đẳng.
3. Chứng minh rằng $\mathbb{Z}[i]/(3)$ là một trường, nên nó không phải tích của hai vành khác không.
:::

::: exercise exr:rcrt-hermite-one {level=2}
1. Tìm $f$ trong $\mathbb{Q}[x]$ có bậc không quá $2$ với $f(1) = 2$, $f'(1) = -1$ và $f''(1) = 4$. Viết nó theo các lũy thừa của $x - 1$.
2. Tìm $f$ có bậc không quá $2$ với $f(0) = 1$, $f'(0) = 0$ và $f(1) = 0$, bằng các iđêan $(x^2)$ và $(x - 1)$.
3. Giải thích vì sao phần 1 là trường hợp $k = 1$ của @cor:rcrt-hermite, và vì sao nó là công thức Taylor.
:::

::: exercise exr:rcrt-roots-105 {level=2}
1. Tìm các phần tử $e_1$, $e_2$, $e_3$ của @alg:rcrt-integers cho các môđun $3$, $5$ và $7$.
2. Tìm tám căn bậc hai của $1$ trong $\mathbb{Z}/105$ dưới dạng các tổng $\pm e_1 \pm e_2 \pm e_3$.
3. Với mỗi căn bậc hai $u \neq \pm 1$, tính $\gcd(u - 1, 105)$.
:::

::: exercise exr:rcrt-crt-induction {level=3}
Chứng minh @thm:rcrt-crt cho $k$ iđêan bằng quy nạp theo $k$, từ trường hợp $k = 2$.

1. Chứng minh trường hợp $k = 2$ với các phần tử $a$ và $b$ của @eq:rcrt-one.
2. Với $k \geq 3$, đặt $J = I_1 \cdots I_{k-1}$. Chứng minh rằng $J$ và $I_k$ nguyên tố cùng nhau, và $R/JI_k \cong R/J \times R/I_k$.
3. Hoàn tất phép quy nạp, và kiểm tra rằng đẳng cấu nhận được là ánh xạ của @eq:rcrt-map.
:::

::: exercise exr:rcrt-split-direct {level=3}
Cho $e$ là một phần tử lũy đẳng của một vành giao hoán $R$. Chứng minh @prop:rcrt-idempotent-split mà không dùng @thm:rcrt-crt.

1. Chứng minh rằng $Re = \{re : r \in R\}$ đóng với phép cộng và phép nhân của $R$, và nó là một vành với phần tử đơn vị $e$.
2. Chứng minh rằng $R \to Re \times R(1 - e)$, $r \mapsto (re, r(1 - e))$, là một đẳng cấu vành.
3. Chứng minh rằng một miền nguyên không có phần tử lũy đẳng nào ngoài $0$ và $1$, nên một miền nguyên không phải tích của hai vành khác không.
4. Cho $e$ và $f$ là các phần tử lũy đẳng với $ef = 0$. Chứng minh rằng $e + f$ lũy đẳng.
:::

::: exercise exr:rcrt-x4-minus-1 {level=3}
Viết mỗi vành thành một tích các trường, bằng phân tích của $x^4 - 1$ và @thm:rcrt-crt.

1. $\mathbb{C}[x]/(x^4 - 1)$.
2. $\mathbb{R}[x]/(x^4 - 1)$, với $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$.
3. $\mathbb{F}_5[x]/(x^4 - 1)$ và $\mathbb{F}_3[x]/(x^4 - 1)$.

Trong mỗi trường hợp, đếm các phần tử lũy đẳng.
:::

::: exercise exr:rcrt-needs-coprime {level=3}
Cho $I$ và $J$ là các iđêan của một vành giao hoán $R$.

1. Chứng minh rằng ánh xạ $R/(I \cap J) \to R/I \times R/J$ là toàn ánh khi và chỉ khi $I + J = R$. Gợi ý: nếu $r$ được biến thành $(1, 0)$, hãy xét $1 - r$ và $r$.
2. Chứng minh rằng $\mathbb{Z}/mn \to \mathbb{Z}/m \times \mathbb{Z}/n$ là một đẳng cấu khi và chỉ khi $\gcd(m, n) = 1$.
3. Trong $\mathbb{Z}[x]$, cho $I = (2)$ và $J = (x)$. Chứng minh rằng $(1, 0)$ không nằm trong ảnh của $\mathbb{Z}[x] \to \mathbb{Z}[x]/I \times \mathbb{Z}[x]/J$.
:::

::: exercise exr:rcrt-sunzi {level=4 source=oconnor2003sz}
Tôn Tử toán kinh hỏi một số còn dư $2$ khi đếm theo từng nhóm ba, dư $3$ khi đếm theo từng nhóm năm và dư $2$ khi đếm theo từng nhóm bảy. Quy tắc của sách nhân ba số dư với $70$, $21$ và $15$, cộng lại, rồi trừ đi các bội của $105$ [@oconnor2003sz].

1. Chứng minh rằng $70$, $21$ và $15$ là các phần tử $e_1$, $e_2$, $e_3$ của @alg:rcrt-integers cho các môđun $3$, $5$ và $7$, và kiểm tra rằng chúng lũy đẳng modulo $105$.
2. Dùng quy tắc để tìm số đó, và kiểm tra lại.
3. Tìm các số đóng vai trò của $70$, $21$ và $15$ cho các môđun $4$, $5$ và $9$.
:::

::: exercise exr:rcrt-qin {level=4 source=oconnor2003qj}
Qin Jiushao, trong cuốn sách năm 1247 của ông, giải các hệ có các môđun không đôi một nguyên tố cùng nhau. Trước hết ông thay các môđun bằng các môđun đôi một nguyên tố cùng nhau có cùng các nghiệm [@oconnor2003qj].

1. Chứng minh rằng $x \equiv a \pmod{12}$, $x \equiv b \pmod{18}$ có nghiệm khi và chỉ khi $a \equiv b \pmod 6$.
2. Chứng minh rằng khi có nghiệm, hệ này tương đương với $x \equiv a \pmod 4$, $x \equiv b \pmod 9$. Giải nó với $a = 5$ và $b = 11$.
3. Cho các môđun $m_1, \dots, m_k$, giải thích cách chọn các ước $n_i$ của $m_i$ đôi một nguyên tố cùng nhau có cùng bội chung nhỏ nhất. Gợi ý: giao mỗi lũy thừa nguyên tố cho một môđun chứa trọn nó.
:::

::: exercise exr:rcrt-garner {level=4 source=knuth1997}
Phương pháp Garner viết nghiệm của $x \equiv a_i \pmod{m_i}$, $i = 1, \dots, k$, dưới dạng
$$ x = v_1 + v_2 m_1 + v_3 m_1 m_2 + \dots + v_k m_1 \cdots m_{k-1}, \qquad 0 \leq v_i < m_i . $$
Đọc phương pháp này trong [@knuth1997, Section 4.3.2].

1. Chứng minh rằng $v_1 = a_1 \bmod m_1$, và $v_2 = (a_2 - v_1) c \bmod m_2$, trong đó $c$ là nghịch đảo của $m_1$ modulo $m_2$.
2. Cho bước tính $v_i$ trong trường hợp tổng quát, và chứng minh rằng nó chỉ dùng các số nhỏ hơn các môđun, nếu mỗi $m_i$ dài một từ.
3. Giải bài toán của Sunzi bằng phương pháp này.
4. So sánh số phép toán trên từ với số phép toán của @alg:rcrt-integers.
:::

::: exercise exr:rcrt-multiply-go {level=2 compute=true}
Dùng gói `crt` và hàm `MulModular` của nó.

1. Cần bao nhiêu số nguyên tố nhỏ hơn $2^{31}$ để nhân hai số có $1000$ chữ số thập phân? Tìm chúng bằng `Primes`.
2. Nhân $50$ cặp ngẫu nhiên các số có $1000$ chữ số qua các số nguyên tố này, và so sánh mỗi kết quả với tích của `math/big`.
3. Lặp lại với quá ít số nguyên tố, và kiểm tra rằng kết quả là tích modulo $M$.
4. Đo thời gian của hai phương pháp, và giải thích kết quả bằng @sec:rcrt-computing.
:::

## Cùng trao đổi

- Các số $70$, $21$ và $15$ giải mọi hệ modulo $3$, $5$ và $7$ cùng một lúc. Giải thích cho một người bạn vì sao một danh sách ba số là đủ, và nó liên quan gì đến các đỉnh của một hình lập phương.
- Nội suy Lagrange và bài toán của Sunzi là cùng một định lý. Thảo luận xem những phần nào của chứng minh thay đổi khi $\mathbb{Z}$ trở thành $F[x]$, và những phần nào giữ nguyên.
- Một vành là tích chỉ là một miền nguyên khi một nhân tử bằng không. Trao đổi về lý do các trường, vốn không có ước của không, là các nhân tử trong rất nhiều ví dụ, còn các tích thì không bao giờ là trường.
- Một dự án nhỏ: với mỗi $n \leq 100$, đếm các phần tử lũy đẳng và các căn bậc hai của $1$ trong $\mathbb{Z}/n$. Tìm các $n$ mà hai số đếm khác nhau, và giải thích chúng.
