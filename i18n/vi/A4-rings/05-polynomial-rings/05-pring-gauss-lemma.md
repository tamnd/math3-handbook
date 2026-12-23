---
title: Bổ đề Gauss
source: content/A4-rings/05-polynomial-rings/05-pring-gauss-lemma.md
source_hash: "0e18c8d8"
translator: agent
reviewed_by: ""
---

Phần mở đầu của chương này đã nhân hai đa thức nguyên bản và được một tích nguyên bản. Mục này chứng minh rằng điều đó luôn xảy ra, và rút ra hệ quả chính: một đa thức trên $R$ phân tích được trên $K$ thì đã phân tích được trên $R$. Như trong @sec:pring-content, $R$ là một UFD và $K = \operatorname{Frac} R$.

## Bổ đề

::: theorem thm:pring-gauss-lemma (Bổ đề Gauss)
Cho $R$ là một UFD. Tích của hai đa thức nguyên bản trong $R[x]$ là nguyên bản.
:::

::: proof
Cho $f$ và $g$ nguyên bản, và giả sử $fg$ không nguyên bản. Khi đó một phần tử nguyên tố $p$ của $R$ chia hết mọi hệ số của $fg$. Iđêan $(p)$ là nguyên tố (@prop:ufd-prime-ideal), nên $R/(p)$ là một miền nguyên (@thm:rquo-prime-maximal). Cho $f \mapsto \bar f$ là đồng cấu $R[x] \to (R/(p))[x]$ rút gọn mỗi hệ số modulo $p$ (@prop:pring-universal). Khi đó
$$ \bar f \, \bar g = \overline{fg} = 0 . $$
Vành $(R/(p))[x]$ là một miền nguyên theo @prop:pring-degree, nên $\bar f = 0$ hoặc $\bar g = 0$. Tức là, $p$ chia hết mọi hệ số của $f$ hoặc mọi hệ số của $g$. Điều này mâu thuẫn với giả thiết $f$ và $g$ nguyên bản.
:::

::: lean thm:pring-gauss-lemma
:::

Khẳng định này được gọi là **bổ đề Gauss về đa thức**, để phân biệt với bổ đề Gauss về thặng dư bậc hai trong lý thuyết số. Chứng minh biến một câu hỏi về quan hệ chia hết trong $R$ thành sự kiện rằng một vành đa thức trên một miền nguyên không có ước của không. @fig:pring-mod-p biểu diễn bước này cho hai đa thức không nguyên bản.

::: figure fig:pring-mod-p {fig=a4-pring-mod-p width=0.9}
Tích $(4x + 6)(3x + 3) = 12x^2 + 30x + 18$, có nội dung $6$, được đọc modulo hai số nguyên tố chia hết nó. Trái: modulo $2$, nhân tử thứ nhất trở thành $0$ và nhân tử thứ hai trở thành $x + 1$. Phải: modulo $3$, nhân tử thứ nhất trở thành $x$ và nhân tử thứ hai trở thành $0$. Mỗi số nguyên tố chia hết mọi hệ số của tích thì chia hết mọi hệ số của một nhân tử.
:::

Bổ đề cho nội dung của một tích.

::: proposition prop:pring-content-product (Nội dung của một tích)
Với $f$ và $g$ khác không trong $R[x]$, $\operatorname{cont}(fg) \sim \operatorname{cont}(f) \operatorname{cont}(g)$.
:::

::: proof
Viết $f = c f_1$ và $g = d g_1$ với $c = \operatorname{cont}(f)$, $d = \operatorname{cont}(g)$ và $f_1$, $g_1$ nguyên bản. Khi đó $fg = cd \, (f_1 g_1)$, và $f_1 g_1$ là nguyên bản theo @thm:pring-gauss-lemma. Theo tính duy nhất trong @prop:pring-content-primitive, $cd$ là một nội dung của $fg$.
:::

::: lean prop:pring-content-product
:::

::: example ex:pring-content-product (Nội dung của một tích trên các số nguyên)
Cho $f = 4x + 6$ và $g = 3x + 3$. Khi đó $\operatorname{cont}(f) = 2$ và $\operatorname{cont}(g) = 3$, và tích $12x^2 + 30x + 18$ có nội dung $6$. Với $f = 6x^2 + 10x + 15$ và $g = 10x + 3$, cả hai nội dung đều bằng $1$, và phần mở đầu đã tìm được tích $60x^3 + 118x^2 + 180x + 45$ có nội dung $1$.
:::

## Bất khả quy trên R và trên K

Một đa thức với hệ số nguyên có thể phân tích trên $\mathbb{Q}$ với các phân số trong các nhân tử. Chẳng hạn,
$$ 6x^2 + 5x + 1 = (x + \tfrac12)(6x + 2) . $$
Chuyển nhân tử $2$ từ nhân tử thứ hai sang nhân tử thứ nhất, và cả hai nhân tử đều có hệ số nguyên: $6x^2 + 5x + 1 = (2x + 1)(3x + 1)$. Bổ đề Gauss nói rằng cách sửa này luôn dùng được.

::: lemma lem:pring-divides-primitive (Chia cho một đa thức nguyên bản)
Cho $f$ nguyên bản trong $R[x]$ và cho $g \in R[x]$. Nếu $f$ chia hết $g$ trong $K[x]$, thì $f$ chia hết $g$ trong $R[x]$.
:::

::: proof
Nếu $g = 0$, thì $g = f \cdot 0$. Cho $g \neq 0$, và cho $g = fh$ với $h \in K[x]$. Viết $h = c h_1$ với $c \in K$ và $h_1$ nguyên bản trong $R[x]$ (@prop:pring-content-fraction). Khi đó $g = c \, (f h_1)$, và $f h_1$ là nguyên bản theo @thm:pring-gauss-lemma. Ngoài ra $g = \operatorname{cont}(g) g_1$ với $g_1$ nguyên bản. Tính duy nhất trong @prop:pring-content-fraction cho $c = u \operatorname{cont}(g)$ với một phần tử khả nghịch $u$ của $R$, nên $c \in R$. Khi đó $h = c h_1$ thuộc $R[x]$.
:::

::: lean lem:pring-divides-primitive
:::

::: proposition prop:pring-irreducible-over-fraction-field (Bất khả quy trên R và trên K)
Cho $f$ là một đa thức nguyên bản trong $R[x]$ có bậc ít nhất là $1$.

1. Nếu $f = GH$ trong $K[x]$ với $\deg G = m$ và $\deg H = n$, thì $f = gh$ trong $R[x]$ với $\deg g = m$ và $\deg h = n$. Thật ra $g = aG$ và $h = a^{-1}H$ với một $a \in K$ nào đó.
2. $f$ bất khả quy trong $R[x]$ khi và chỉ khi nó bất khả quy trong $K[x]$.
:::

::: proof
1. Viết $G = a^{-1} g$ với $a \in K$ và $g$ nguyên bản trong $R[x]$ (@prop:pring-content-fraction). Khi đó $g$ chia hết $f$ trong $K[x]$, nên theo @lem:pring-divides-primitive, $f = gh$ với $h \in R[x]$. Vì $gh = (aG)h = f = GH$, ta được $h = a^{-1}H$, và các bậc là đúng.

2. Các phần tử khả nghịch của $K[x]$ là các hằng số khác không và các phần tử khả nghịch của $R[x]$ là các phần tử khả nghịch của $R$ (@prop:pring-units). Cho $f$ bất khả quy trong $K[x]$, và cho $f = gh$ trong $R[x]$. Trong $K[x]$ một nhân tử là phần tử khả nghịch, nên nó có bậc $0$, chẳng hạn $g = b \in R$. Khi đó $b$ chia hết mọi hệ số của $f$, nên $b$ là một phần tử khả nghịch của $R$, vì $f$ nguyên bản. Vậy $f$ bất khả quy trong $R[x]$. Ngược lại, cho $f$ khả quy trong $K[x]$. Khi đó $f = GH$ với $\deg G, \deg H \geq 1$, vì $f$ không phải phần tử khả nghịch của $K[x]$. Phần 1 cho $f = gh$ trong $R[x]$ với $\deg g, \deg h \geq 1$. Không nhân tử nào khả nghịch, nên $f$ khả quy trong $R[x]$.
:::

::: lean prop:pring-irreducible-over-fraction-field
:::

Từ nguyên bản là cần thiết trong phần 2. Đa thức $2x + 2$ bất khả quy trong $\mathbb{Q}[x]$, vì nó có bậc $1$. Trong $\mathbb{Z}[x]$ nó bằng $2 \cdot (x + 1)$, và không nhân tử nào khả nghịch.

::: example ex:pring-gauss-tests (Các phép kiểm tra trên các số nguyên)
1. $x^3 - 3x + 1$ có bất khả quy trong $\mathbb{Q}[x]$ không? Một phân tích trên $\mathbb{Q}$ sẽ có một nhân tử bậc $1$, nên có một nghiệm hữu tỉ. Theo phần 1 nó sẽ có một nhân tử $bx + a$ trong $\mathbb{Z}[x]$, và so sánh hạng tử cao nhất và hạng tử tự do cho $b = \pm 1$ và $a = \pm 1$. Các giá trị tại $\pm 1$ là $-1$ và $3$, nên không có nghiệm. Đa thức bất khả quy trên $\mathbb{Q}$.
2. Đa thức $x^4 + 1$ không có nghiệm hữu tỉ. Trên $\mathbb{Q}$ nó có thể là tích của hai đa thức bậc hai. Theo phần 1 ta có thể lấy chúng monic trong $\mathbb{Z}[x]$: $(x^2 + ax + b)(x^2 + cx + d)$. Khi đó $bd = 1$, $a + c = 0$ và $b + d + ac = 0$. Vậy $b = d = \pm 1$ và $a^2 = \pm 2$, vốn không có nghiệm nguyên. Vậy $x^4 + 1$ bất khả quy trên $\mathbb{Q}$. @exr:pring-x4-plus-1 điền các bước chi tiết.
:::

Việc tìm kiếm trong phần 2 của ví dụ là hữu hạn vì các nhân tử có hệ số nguyên. Trên $\mathbb{Q}$ sẽ có vô hạn ứng viên. Chương 6 dựng các phép kiểm tra nhanh hơn trên cùng ý tưởng đó.

::: check chk:pring-gauss-lemma
1. Tìm nội dung của $(6x + 4)(15x^2 + 10)$ mà không nhân ra.
2. Phân tích $\tfrac14(8x^2 + 2x - 3)$ trong $\mathbb{Q}[x]$ thành hai nhân tử bậc $1$, rồi điều chỉnh hệ số của chúng để được một phân tích của $8x^2 + 2x - 3$ trong $\mathbb{Z}[x]$.
3. $3x + 6$ có bất khả quy trong $\mathbb{Z}[x]$ không? Trong $\mathbb{Q}[x]$ thì sao?
:::
