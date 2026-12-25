---
title: "Các phần tử khả nghịch trên một đường thẳng"
source: content/T2-algebraic-number-theory/07-unit-theorem/01-unth-opening.md
source_hash: "498d8565"
translator: agent
reviewed_by: ""
---

Một phần tử khả nghịch của $\mathcal{O}_K$ là một phần tử có nghịch đảo trong $\mathcal{O}_K$. Theo @prop:nrmd-units, các phần tử khả nghịch là các phần tử của $\mathcal{O}_K$ có chuẩn $1$ hoặc $-1$. Chúng tạo thành một nhóm $\mathcal{O}_K^{\times}$ đối với phép nhân. Ta đã gặp chúng như một điều phiền toái. Một iđêan $(\alpha)$ chỉ biết phần tử sinh của nó sai khác một phần tử khả nghịch. Nếu một tích của các số nguyên nguyên tố cùng nhau là một lũy thừa bậc $m$ thì các nhân tử của nó chỉ là lũy thừa bậc $m$ sai khác các phần tử khả nghịch (@sec:idfn-dedekind). Để giải các phương trình, ta cần biết các phần tử khả nghịch. Nhóm này có thể lớn đến đâu?

Trong một trường bậc hai ảo, nó nhỏ. Với $a + b\sqrt{-5}$, chuẩn là $a^2 + 5b^2$, và số này chỉ bằng $1$ khi $a = \pm1$ và $b = 0$. Các điểm có chuẩn $1$ nằm trên một elip, và một elip chứa hữu hạn điểm nguyên. Với $\sqrt2$, elip trở thành một cặp hypebol, và ở đó các phần tử khả nghịch không bao giờ dừng lại.

::: example ex:unth-root-two (Các phần tử khả nghịch của $\mathbb{Z}[\sqrt2]$)
Cho $\eta = 1 + \sqrt2$. Chuẩn của nó là $-1$, và nghịch đảo của nó là $\sqrt2 - 1$. Vậy mọi $\pm\eta^k$ với $k \in \mathbb{Z}$ là phần tử khả nghịch. Ta chứng tỏ rằng không có phần tử nào khác.

T1 mô tả các nghiệm của $x^2 - 2y^2 = 1$. Liên phân số của $\sqrt2$ có độ dài chu kỳ $1$, nên nghiệm dương nhỏ nhất của $x^2 - 2y^2 = -1$ là $\eta$, và $\eta^2 = 3 + 2\sqrt2$ là nghiệm cơ bản (@thm:pell-negative). Do đó các phần tử khả nghịch có chuẩn $1$ là $\pm\eta^{2k}$ (@thm:pell-all-solutions). Nếu $u$ là một phần tử khả nghịch có chuẩn $-1$ thì $u\eta$ có chuẩn $1$, nên $u\eta = \pm\eta^{2k}$ và $u = \pm\eta^{2k-1}$.
:::

Vậy các phần tử khả nghịch của $\mathbb{Z}[\sqrt2]$ là một dấu và một số mũ. Giá trị tuyệt đối quên đi dấu, và lôgarit biến tích thành tổng:
$$ \log\lvert\pm\eta^k\rvert = k\log(1 + \sqrt2) = k \cdot 0.881\ldots . $$
Đây là các điểm cách đều của @fig:unth-opening. Liên hợp $\eta' = 1 - \sqrt2$ có $\lvert\eta'\rvert = 1/\eta$, nên lôgarit của $\lvert u'\rvert$ là số đối của lôgarit của $\lvert u\rvert$ và không cho ta biết gì mới.

Điều gì xảy ra trong một trường có bậc cao hơn? Các số ở cột thứ hai của bảng là phần tử khả nghịch, vì tích với số ở cột thứ ba là $1$ hoặc $-1$.

| Trường | Phần tử khả nghịch | Nghịch đảo, sai khác dấu |
| --- | --- | --- |
| $\mathbb{Q}(\sqrt[3]2)$ | $1 + \sqrt[3]2 + \sqrt[3]4$ | $\sqrt[3]2 - 1$ |
| $\mathbb{Q}(\sqrt[3]7)$ | $4 + 2\sqrt[3]7 + \sqrt[3]{49}$ | $2 - \sqrt[3]7$ |
| $\mathbb{Q}(a)$ với $a^3 + a^2 - 2a - 1 = 0$ | $a$ | $a^2 + a - 2$ |
| cùng trường đó | $1 + a$ | $a^2 - 2$ |

Trong hai trường đầu, mọi phần tử khả nghịch có phải là một lũy thừa của phần tử trong bảng, sai khác dấu, hay không? Trong trường thứ ba, $a$ và $1 + a$ có độc lập không, hay một lũy thừa nào đó của phần tử thứ nhất là một lũy thừa của phần tử thứ hai? Và những trường nào có chỗ cho một phần tử khả nghịch độc lập thứ ba? Các câu trả lời đến từ một ý tưởng. Ta lấy lôgarit tại mọi phép nhúng, không chỉ tại một phép nhúng.

::: check chk:unth-opening
1. Những lũy thừa nào của $1 + \sqrt2$ có chuẩn $1$? Viết $(1 + \sqrt2)^3$ dưới dạng $a + b\sqrt2$, và tìm nghịch đảo của nó.
2. Tìm một phần tử khả nghịch $u > 1$ của $\mathbb{Z}[\sqrt3]$, và tìm chuẩn của nó.
3. Chứng tỏ rằng $\sqrt[3]3 - 1$ không phải phần tử khả nghịch của vành các số nguyên của $\mathbb{Q}(\sqrt[3]3)$, và $\sqrt[3]9 - 2$ là một phần tử khả nghịch.
:::
