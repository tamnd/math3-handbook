---
title: "Liên kết: hoán tử và toán tử giả vi phân"
source: content/N24-integral-equations/07-singular-equations/08-siec-link-n13.md
source_hash: "fe7ca378"
translator: agent
reviewed_by: ""
---

Mục này nối chương này với giải tích điều hòa của N13. Các phần sau không dựa vào mục này.

## Ký hiệu {#sec:siec-link-symbol link=N13}

Trên đường thẳng, $S = iH$ (@prop:plem-line), và qua biến đổi Fourier, $S$ là phép nhân với $\operatorname{sgn} \xi$. Vậy toán tử $A = aI + bS$ biến hàm $e^{i\xi x}$, ít nhất một cách hình thức, thành $(a(x) + b(x) \operatorname{sgn} \xi) \, e^{i\xi x}$. Hàm
$$ m_A(x, \xi) = a(x) + b(x) \operatorname{sgn} \xi $$ {#eq:siec-symbol}
là *ký hiệu* của $A$. Khi $\xi \to +\infty$, ký hiệu này là $a + b$, và khi $\xi \to -\infty$, nó là $a - b$. Điều kiện $a^2 \ne b^2$ của @thm:siec-fredholm nói rằng ký hiệu không có không điểm. Toán tử chính quy hóa có ký hiệu
$$ m_B(x, \xi) = \frac{a(x) - b(x) \operatorname{sgn} \xi}{a(x)^2 - b(x)^2} = \frac{1}{m_A(x, \xi)} . $$ {#eq:siec-symbol-inverse}
Vậy quy tắc của @sec:siec-regularizer rất ngắn gọn: chia cho ký hiệu, và được nghịch đảo sai khác một toán tử compact.

Trên đường tròn, ta có thể thấy vì sao quy tắc này đúng. Theo @eq:plem-circle, $A e^{ins} = m_A(s, n) \, e^{ins}$ với $m_A(s, n) = a + b$ khi $n \ge 0$ và bằng $a - b$ khi $n < 0$. Cho $a$ và $b$ là các đa thức lượng giác có bậc không vượt quá $d$, và đặt $B_0 = aI - bS$. Nếu $n \ge d$, thì hàm $A e^{ins}$ chỉ chứa các tần số $n + j \ge 0$ với $|j| \le d$. Trên tất cả các tần số ấy, $S$ tác động như 1. Nếu $n < -d$, thì $S$ tác động như $-1$. Trong cả hai trường hợp,
$$ B_0 A \, e^{ins} = (a^2 - b^2) \, e^{ins} . $$ {#eq:siec-symbol-product}
Vậy $B_0A$ chỉ khác $(a^2 - b^2)I$ trên hữu hạn hàm $e^{ins}$ với $-d \le n < d$. Hiệu này có hạng hữu hạn.

Một toán tử có dạng $\varphi \mapsto \sum_n m(s, n) \hat\varphi(n) e^{ins}$ với một hàm trơn $m$ có một tính đều đặn nào đó theo $n$ được gọi là một *toán tử giả vi phân*. Đạo hàm có ký hiệu $in$, tăng như $|n|$, và ta nói rằng cấp của nó là 1. Toán tử $S$ có cấp 0. Toán tử lôgarit có ký hiệu $\frac{1}{2|n|}$ và cấp $-1$ (@eq:siec-log-circle). Các hệ số $\frac1n$, 1 và $-(n + 1)$ của $L$, $T$ và $N$ cho thấy cũng các cấp ấy trên khoảng.

## Những hoán tử nào là compact? {#sec:siec-link-commutators link=N13}

Chứng minh của @thm:siec-fredholm chỉ dùng tính liên tục của $a$ và $b$ ở một chỗ: các hoán tử phải là compact. N13 có điều kiện chính xác trên đường thẳng. Ở đó $[a, S] = i[a, H]$ là [[commutator-with-function|hoán tử với hàm]] $a$. Hoán tử này được định nghĩa trước hết với các hàm bị chặn có giá bị chặn.

::: theorem thm:siec-link-commutator (Các hoán tử trên đường thẳng, phát biểu) {lean="none: phát biểu, không chứng minh ở đây"}
Cho $a \in L^1_{\mathrm{loc}}(\mathbb{R})$.

1. Hoán tử $[a, S]$ bị chặn trên $L^2(\mathbb{R})$ khi và chỉ khi $a \in \mathrm{BMO}(\mathbb{R})$.
2. Hoán tử $[a, S]$ là compact trên $L^2(\mathbb{R})$ khi và chỉ khi $a \in \mathrm{VMO}(\mathbb{R})$, bao đóng của $C_c^\infty(\mathbb{R})$ trong $\mathrm{BMO}(\mathbb{R})$.
:::

Ta không chứng minh định lý này ở đây. Phần 1 là @thm:hbm-commutator và @prop:hbm-commutator-converse, và điều kiện đủ trong phần 2 là @cor:hbm-compact. Cận đối với BMO là của Coifman, Rochberg và Weiss [@coifmanrochbergweiss1976], và chiều ngược lại trong phần 2 là của Uchiyama [@uchiyama1978].

Không gian BMO các hàm có [[bmo-space|dao độ trung bình bị chặn]] chứa $\log|x|$, một hàm không bị chặn. Không gian VMO các hàm có [[vmo-space|dao độ trung bình triệt tiêu]] không chứa hàm nào có bước nhảy, nhưng chứa một số hàm bị chặn không liên tục.

::: example ex:siec-link-vmo (Một hệ số không có giới hạn)
Đặt $f(x) = \log\log\frac{1}{|x|}$ với $|x| < \frac1e$ và $f(x) = 0$ ở những chỗ khác, và đặt $b = \sin f$. Khi $x \to 0$, hàm $b$ nhận lặp đi lặp lại mọi giá trị giữa $-1$ và 1. Vậy $b$ bị chặn, và không cách thay đổi $b(0)$ nào làm cho nó liên tục.

Nhưng $b \in \mathrm{VMO}(\mathbb{R})$. Đặt $f_N = \min(f, N)$. Khi đó $\sin f_N$ liên tục và có giá compact, nên thuộc $\mathrm{VMO}(\mathbb{R})$. Hiệu $\sin f - \sin f_N$ là một hàm của $\log\frac{1}{|x|}$. Hàm này bằng 0 cho đến $e^N$, và sau đó hệ số góc của nó có môđun không vượt quá $e^{-N}$. Theo @eq:hbm-lipschitz, nửa chuẩn của hiệu trong BMO không vượt quá $2e^{-N} \lVert \log|x| \rVert_{\mathrm{BMO}}$, và số này tiến tới 0.

Vậy $[b, S]$ là compact trên $L^2(\mathbb{R})$. Đặt $A = 2I + bS$ và $B_0 = 2I - bS$. Hàm $4 - b^2$ luôn lớn hơn hoặc bằng 3, và các phép tính trong chứng minh của @thm:siec-fredholm cho thấy $B_0A - (4 - b^2)I$ và $AB_0 - (4 - b^2)I$ là compact. Với $e = \frac{1}{4 - b^2}$, các toán tử $eB_0A - I$ và $AB_0e - I$ là compact. Do đó $A$ là một toán tử Fredholm.
:::

::: pitfall pit:siec-link-vmo (Hai định nghĩa của VMO)
Một số cuốn sách và bài báo [@sarason1975] dùng tên VMO cho một không gian lớn hơn. Các tài liệu này chỉ đòi hỏi dao độ trung bình nhỏ trên các khoảng ngắn. Trên đường thẳng, như thế là chưa đủ: $\sin x$ thuộc không gian lớn hơn, và N13 chỉ ra sau @cor:hbm-compact rằng $[\sin x, H]$ không compact.
:::

Nếu một hàm bị chặn $a$ có bước nhảy, thì dao độ trung bình của nó trên các khoảng ngắn quanh bước nhảy không tiến tới 0. Vậy $[a, S]$ bị chặn và không compact, và chứng minh của @thm:siec-fredholm không dùng được với các hệ số như thế.
