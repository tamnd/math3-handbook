---
title: "Hai cột"
source: content/T5-local-fields/10-positive-characteristic/01-lpos-opening.md
source_hash: "7dbe85ae"
translator: agent
reviewed_by: ""
---

Đây là bảng đối chiếu giữa hai trường toàn cục.

| Số | Đa thức |
| --- | --- |
| vành $\mathbb{Z}$ | vành $A = \mathbb{F}_q[t]$ |
| trường $\mathbb{Q}$ | trường $F = \mathbb{F}_q(t)$ |
| các phần tử khả nghịch $\pm1$ | các phần tử khả nghịch $\mathbb{F}_q^\times$ |
| một số dương | một đa thức monic |
| một số nguyên tố $p$ | một đa thức bất khả quy monic $P$ |
| $\lvert n \rvert$, số phần tử của $\mathbb{Z}/n$ | $\lvert a \rvert = q^{\deg a}$, số phần tử của $A/(a)$ |
| $\mathbb{R}$ | $F_\infty = \mathbb{F}_q((1/t))$ |
| $\mathbb{Q}_p$ | $F_P \cong \mathbb{F}_{q^d}((X))$ với $d = \deg P$ |

**Điều gì giống nhau?** Mỗi phần tử khác không là một phần tử khả nghịch nhân với một tích các phần tử nguyên tố. Các bổ sung đầy đủ đều compact địa phương, và tích của mọi giá trị tuyệt đối chuẩn hóa của một phần tử bằng $1$ (@prop:labs-product-formula). Trong cả hai cột, $\lvert ab \rvert = \lvert a \rvert\lvert b \rvert$.

**Điều gì dễ hơn?** Không có chỗ Archimedes nào. Một đa thức có đạo hàm, và nhờ $\lvert a + b \rvert \leq \max(\lvert a \rvert, \lvert b \rvert)$, các tổng không gây khó khăn gì. Ta cũng có thể đếm mà không có số hạng sai số.

::: example ex:lpos-primes (Đếm các phần tử nguyên tố)
Có đúng $q^n$ đa thức monic $a$ với $\lvert a \rvert = q^n$. Đối với các số từ $x$ đến $2x$, một phép đếm như vậy có sai số làm tròn. Cho $q = 3$. Có chín đa thức monic bậc $2$. Ba trong số đó là bình phương của $t$, $t + 1$ và $t + 2$, và ba đa thức khác là tích của hai đa thức khác nhau trong ba đa thức này. Vậy có ba đa thức bất khả quy:
$$ t^2 + 1 , \qquad t^2 + t + 2 , \qquad t^2 + 2t + 2 . $$
Tổng quát, có $\frac{q^2 - q}2$ đa thức bất khả quy monic bậc $2$. @sec:lpos-zeta đếm chúng với mỗi bậc. Đối với các số nguyên tố, mọi công thức loại này đều có một số hạng sai số hoặc có vô hạn số hạng.
:::

**Điều gì mới?** Trường $F$ có đặc số $p$, và $x \mapsto x^p$ là một đồng cấu. Từ đó có ngay ba sự kiện.

1. Trường $\mathbb{F}_q((t))$ có một phần tử không có căn bậc $p$, và khi thêm căn này ta được một mở rộng không tách được.
2. Phương trình $y^p - y = a$ thay cho phương trình $y^p = a$, và có vô số vế phải cho các trường khác nhau.
3. Chuỗi $\sum \frac{x^n}{n!}$ không có nghĩa, và không có lôgarit. Trong @sec:lcdv-units, ta đã thấy rằng nhóm các phần tử khả nghịch thỏa mãn $u \equiv 1$ lớn hơn một dàn rất nhiều.

::: example ex:lpos-seven-or-more (Bảy mở rộng bậc hai, hay vô số)
Trường $\mathbb{Q}_2$ có bảy mở rộng bậc hai, mỗi mở rộng ứng với một lớp của $\mathbb{Q}_2^\times/\mathbb{Q}_2^{\times2}$ khác lớp của $1$. Các số mũ của iđêan sai phân của chúng là $0, 2, 2, 3, 3, 3, 3$ (@ex:ldif-seven-quadratic). Trường $\mathbb{F}_2((t))$ có cùng trường thặng dư. Các nghiệm của
$$ y^2 + y = t^{-1} , \qquad y^2 + y = t^{-3} , \qquad y^2 + y = t^{-5} , \qquad \dots $$
cho các mở rộng bậc hai với các số mũ $2, 4, 6, \dots$ theo @ex:ldif-characteristic-p. Vậy các mở rộng này đôi một khác nhau, và danh sách không bao giờ kết thúc.
:::

::: check chk:lpos-opening
1. Với $q = 3$, vành $A/(t^3 + t)$ có bao nhiêu phần tử? Trong số đó có bao nhiêu phần tử khả nghịch?
2. Hãy tìm mọi $f \in \mathbb{F}_5(t)^\times$ có giá trị tuyệt đối $1$ tại mọi chỗ, có thể trừ các chỗ $t$ và $\infty$. Đối với $\mathbb{Q}$ và các chỗ $5$ và $\infty$, điều tương tự là gì?
3. Hãy nêu một đa thức $a \in \mathbb{F}_p[t]$ có đạo hàm $0$ mà không phải là hằng số. Những đa thức nào trong $\mathbb{F}_p[t]$ có đạo hàm $0$?
:::
