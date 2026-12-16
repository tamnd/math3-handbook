---
title: Bài tập
source: content/A4-rings/06-irreducibility/exercises.md
source_hash: "e7a066aa"
translator: agent
reviewed_by: ""
---

::: exercise exr:irrt-cubic {level=1}
Cho $f = x^3 - 2x + 7$.

1. Liệt kê các ứng viên cho một nghiệm hữu tỉ, và chỉ ra rằng không ứng viên nào là nghiệm. Kết luận rằng $f$ bất khả quy trên $\mathbb{Q}$.
2. Chỉ ra lại rằng $f$ bất khả quy, bằng cách rút gọn modulo 5.
3. Chỉ ra rằng $f$ có nghiệm modulo 2 và modulo 3, nên các số nguyên tố này không giúp được gì.
:::

::: exercise exr:irrt-eisenstein-check {level=1}
Chỉ ra rằng $3x^5 + 15x + 10$ là một đa thức Eisenstein tại 5. Giải thích vì sao nó không phải đa thức Eisenstein tại 2 hay tại 3. Nó có bất khả quy trong $\mathbb{Z}[x]$ không?
:::

::: exercise exr:irrt-f2-quartic {level=1}
Trên $\mathbb{F}_2$:

1. chỉ ra rằng $x^4 + x + 1$ bất khả quy;
2. phân tích $x^4 + x^2 + 1$;
3. phân tích $x^4 + x^3 + x + 1$.
:::

::: exercise exr:irrt-x4-plus-1-q {level=2}
Chứng minh rằng $x^4 + 1$ bất khả quy trên $\mathbb{Q}$ mà không dùng tiêu chuẩn Eisenstein. Chỉ ra rằng nó không có nghiệm hữu tỉ. Sau đó giả sử $x^4 + 1 = (x^2 + ax + b)(x^2 + cx + d)$ với các số nguyên $a, b, c, d$, so sánh các hệ số, và đi đến một mâu thuẫn. Vì sao bạn có thể giả sử các hệ số là số nguyên?
:::

::: exercise exr:irrt-artin-schreier-root {level=2}
Cho $p$ là một số nguyên tố và $a \in \mathbb{F}_p$ với $a \neq 0$. Chỉ ra rằng $x^p - x - a$ không có nghiệm trong $\mathbb{F}_p$. Kết luận rằng $x^2 + x + 1$ bất khả quy trên $\mathbb{F}_2$ và $x^3 - x - 1$ bất khả quy trên $\mathbb{F}_3$.
:::

::: exercise exr:irrt-cubics-f3 {level=2}
Liệt kê các đa thức bậc ba monic bất khả quy trên $\mathbb{F}_3$, bằng cách tìm nghiệm. Kiểm tra rằng có $N_3(3) = 8$ đa thức như vậy. Theo @prop:irrt-frobenius-product, tích của chúng là $(x^{27} - x)/(x^3 - x)$. Kiểm tra rằng các bậc khớp nhau.
:::

::: exercise exr:irrt-quintic {level=2 compute=true}
Cho $f = x^5 - 5x + 12$.

1. Chỉ ra rằng $f$ không có nghiệm hữu tỉ.
2. Chỉ ra rằng $f$ không phải đa thức Eisenstein tại bất kỳ số nguyên tố nào.
3. Rút gọn $f$ modulo 3, và phân tích kết quả. Giải thích vì sao số nguyên tố 3 không chứng minh được tính bất khả quy.
4. Dùng hàm `FactorDegrees` của gói để chỉ ra rằng $f$ bất khả quy modulo 7, và kết luận rằng $f$ bất khả quy trên $\mathbb{Q}$.
:::

::: exercise exr:irrt-phi9 {level=2}
Cho $\Phi_9(x) = x^6 + x^3 + 1 = \Phi_3(x^3)$.

1. Tính $\Phi_9(x + 1)$, và chỉ ra rằng nó là một đa thức Eisenstein tại 3.
2. Chỉ ra rằng $\Phi_{p^k}(x) = \Phi_p(x^{p^{k-1}})$ với mọi số nguyên tố $p$ và $k \geq 1$, và rằng $\Phi_{p^k}(x + 1) \equiv x^{\varphi(p^k)}$ modulo $p$.
3. Chỉ ra rằng $\Phi_{p^k}(1) = p$, và kết luận rằng $\Phi_{p^k}$ bất khả quy trên $\mathbb{Q}$.
:::

::: exercise exr:irrt-non-monic-mod-p {level=2}
1. Chỉ ra rằng $5x^3 + 8x^2 + 3x + 15$ bất khả quy trên $\mathbb{Q}$, bằng cách rút gọn modulo 2.
2. Đa thức $3x^2 + 7x + 2$ khả quy. Phân tích nó, rút gọn nó modulo 3, và giải thích vì sao @thm:irrt-mod-p không áp dụng được.
3. Cho $f$ nguyên bản, và giả sử $p$ chia hết hệ số cao nhất của $f$ và $\overline{f}$ bất khả quy với bậc $\deg f - 1$. Chỉ ra rằng $f$ bất khả quy hoặc có một nhân tử bậc 1.
:::

::: exercise exr:irrt-degree-patterns {level=2}
Một đa thức monic $f$ bậc 7 trong $\mathbb{Z}[x]$ có bậc các nhân tử là $3, 4$ modulo 2, các bậc $1, 6$ modulo 3, và các bậc $1, 2, 4$ modulo 5.

1. Chỉ ra rằng $f$ bất khả quy.
2. Một nhân tử của $f$ có thể có những bậc nào nếu bạn chỉ biết dữ liệu modulo 2 và modulo 5?
3. Cho bậc các nhân tử của một đa thức monic bậc 4 modulo hai số nguyên tố mà cùng nhau chứng minh được tính bất khả quy, dù riêng từng số nguyên tố thì không.
:::

::: exercise exr:irrt-eisenstein-domain {level=3}
Cho $R$ là một UFD với trường các thương $K$, và cho $\pi$ là một phần tử nguyên tố của $R$.

1. Phát biểu tiêu chuẩn Eisenstein cho $f = a_n x^n + \dots + a_0$ trong $R[x]$ tại $\pi$, và chứng minh nó. Dùng miền nguyên $R/(\pi)$ thay cho $\mathbb{F}_p$.
2. Cho $F$ là một trường. Chỉ ra rằng $x^n - y$ bất khả quy trong $F[x, y] = (F[y])[x]$ với mọi $n \geq 1$.
3. Chỉ ra rằng $x^2 + y^2 - 1$ bất khả quy trong $\mathbb{Q}[x, y]$. Dùng phần tử nguyên tố $y - 1$ của $\mathbb{Q}[y]$.
:::

::: exercise exr:irrt-count-formula {level=3}
Hàm Möbius được cho bởi $\mu(1) = 1$, $\mu(d) = (-1)^k$ khi $d$ là tích của $k$ số nguyên tố phân biệt, và $\mu(d) = 0$ trong các trường hợp còn lại. Công thức nghịch đảo Möbius nói rằng: nếu $g(n) = \sum_{d \mid n} h(d)$ với mọi $n \geq 1$, thì $h(n) = \sum_{d \mid n} \mu(d) g(n/d)$.

1. Chứng minh rằng $N_p(n) = \frac{1}{n} \sum_{d \mid n} \mu(d) p^{n/d}$.
2. Tính $N_2(12)$ và $N_3(6)$ bằng công thức.
3. Suy ra rằng $\sum_{d \mid n} \mu(d) p^{n/d}$ chia hết cho $n$ với mọi số nguyên tố $p$. Điều này nói gì khi $n$ là một số nguyên tố?
:::

::: exercise exr:irrt-biquadratic {level=3}
Cho $f = x^4 - 10x^2 + 1$, đa thức có nghiệm $\sqrt 2 + \sqrt 3$.

1. Chỉ ra rằng $f$ bất khả quy trên $\mathbb{Q}$. Trước hết loại trừ các nghiệm hữu tỉ, sau đó loại trừ các phân tích $(x^2 + ax + b)(x^2 + cx + d)$ trên $\mathbb{Z}$.
2. Chỉ ra rằng $f = (x^2 - 1)^2 - 8x^2 = (x^2 + 1)^2 - 12x^2 = (x^2 - 5)^2 - 24$.
3. Chứng minh rằng $f$ khả quy modulo mọi số nguyên tố. Dùng @lem:irrt-squares cho các số $2$, $3$ và $6$.
:::

::: exercise exr:irrt-artin-schreier {level=3}
Cho $p$ là một số nguyên tố, $a \neq 0$ trong $\mathbb{F}_p$, và $f = x^p - x - a$.

1. Cho $\alpha$ là một nghiệm của $f$ trong một trường $K$ chứa $\mathbb{F}_p$ (@cor:rquo-root-exists). Chỉ ra rằng $\alpha + c$ là một nghiệm với mọi $c \in \mathbb{F}_p$, và rằng $f = \prod_{c \in \mathbb{F}_p} (x - \alpha - c)$ trong $K[x]$.
2. Giả sử $f = gh$ trong $\mathbb{F}_p[x]$ với $g$ monic bậc $k$, $1 \leq k < p$. Xét hệ số của $x^{k-1}$ trong $g$, và chỉ ra rằng $\alpha \in \mathbb{F}_p$.
3. Kết luận bằng @exr:irrt-artin-schreier-root rằng $f$ bất khả quy trên $\mathbb{F}_p$. Vậy $x^5 - x - 1$ bất khả quy modulo 5.
:::

::: exercise exr:irrt-schonemann {level=4 source=schonemann1846}
Schönemann tìm ra tiêu chuẩn này bốn năm trước Eisenstein, trong một nghiên cứu về đồng dư modulo các lũy thừa của số nguyên tố.

1. Cho $f \in \mathbb{Z}[x]$ monic bậc $n$ với $f = (x - a)^n + pF$, trong đó $\deg F < n$ và $p \nmid F(a)$. Chỉ ra rằng $f(x + a)$ là một đa thức Eisenstein tại $p$. Ngược lại, chỉ ra rằng mọi đa thức Eisenstein monic đều có dạng này với $a = 0$.
2. Chứng minh dạng tổng quát của Schönemann. Cho $f \in \mathbb{Z}[x]$ monic, và cho $\varphi \in \mathbb{Z}[x]$ monic với $\overline{\varphi}$ bất khả quy modulo $p$. Giả sử $f = \varphi^n + pF$, trong đó $\overline{\varphi}$ không chia hết $\overline{F}$. Khi đó $f$ bất khả quy trên $\mathbb{Q}$. Viết một nhân tử dưới dạng $g = \varphi^s + pG$.
3. Áp dụng phần 2 cho $f = (x^2 + 1)^2 + 3x$ với $p = 3$.
:::

::: exercise exr:irrt-lemniscate {level=4 source=eisenstein1850}
Eisenstein phát biểu tiêu chuẩn của ông cho các số nguyên Gauss $\mathbb{Z}[i]$ cũng như cho $\mathbb{Z}$, vì ông cần nó cho các phương trình chia lemniscate thành các cung bằng nhau. Dùng kết quả của @exr:irrt-eisenstein-domain, và sự kiện rằng $\mathbb{Z}[i]$ là một UFD (Chương 4).

1. Chỉ ra rằng $x^n - (2 + i)$ bất khả quy trên $\mathbb{Q}(i)$ với mọi $n \geq 1$.
2. Chỉ ra rằng $x^4 + 1$ khả quy trên $\mathbb{Z}[i]$. Sau đó kiểm tra rằng đa thức đã dịch $x^4 + 4x^3 + 6x^2 + 4x + 2$ không phải đa thức Eisenstein tại số nguyên tố Gauss $1 + i$, dù nó là đa thức Eisenstein tại $2$ trên $\mathbb{Z}$.
3. Chỉ ra rằng $x^2 - 3$ bất khả quy trên $\mathbb{Q}(i)$, bằng một lập luận kiểu Eisenstein tại một số nguyên tố Gauss.
:::

::: exercise exr:irrt-count-compute {level=2 compute=true}
1. Dùng `CountIrreducible` và `GaussCount` để tính $N_2(n)$ với $n \leq 16$ và $N_3(n)$ với $n \leq 9$. Hai hàm có cho cùng kết quả không?
2. Với mỗi trường hợp, tính $n N_p(n) / p^n$, và so sánh với các cận của @cor:irrt-exists.
3. Thời gian chạy của `CountIrreducible` tăng thế nào theo $n$? Ước lượng thời gian để tính $N_2(24)$.
:::

## Cùng trao đổi

- Rút gọn modulo $p$ biến một câu hỏi về vành vô hạn $\mathbb{Z}[x]$ thành một câu hỏi hữu hạn. Trao đổi với một người bạn về những chỗ khác mà một bài toán trên $\mathbb{Z}$ được giải bằng cách làm việc modulo các số nguyên tố.
- Tiêu chuẩn Eisenstein trông giống một mẹo. Sau chứng minh bằng phép rút gọn, hãy giải thích cho một người bạn vì sao nó tự nhiên, và @fig:irrt-eisenstein-newton nói gì về nó.
- Đa thức $x^4 + 1$ phân tích được modulo mọi số nguyên tố, nhưng không phân tích được trên $\mathbb{Q}$. Hãy bàn về điều này nói gì về giới hạn của tính toán modulo các số nguyên tố, và thuật toán phân tích của Zassenhaus xử lý nó thế nào.
- Một dự án nhỏ: tính bậc các nhân tử của $x^5 - x - 1$, $x^5 - 5x + 12$ và $x^4 + 1$ modulo các số nguyên tố đến 1000, và đếm xem mỗi mẫu xuất hiện bao nhiêu lần. Tìm một quy luật trong các tần suất.
