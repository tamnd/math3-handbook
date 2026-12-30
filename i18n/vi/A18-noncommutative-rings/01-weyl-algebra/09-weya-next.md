---
title: "Những điều đã biết"
source: content/A18-noncommutative-rings/01-weyl-algebra/09-weya-next.md
source_hash: "93a792bb"
translator: agent
reviewed_by: ""
---

Mục này phát biểu, không chứng minh, những điều đã biết vượt ra ngoài chương này vào ngày 2026-12-29, và cho biết tập sách đi tiếp về đâu.

Trong mục này, $k$ là một trường có đặc số $0$.

## Các tự đẳng cấu của đại số Weyl thứ nhất

Với $\lambda \in k$ và $m \geq 0$, ta định nghĩa hai ánh xạ trên các phần tử sinh của $A_1(k)$:

$$
\sigma_{m, \lambda} \colon x \mapsto x + \lambda \partial^m, \ \partial \mapsto \partial, \qquad \tau_{m, \lambda} \colon x \mapsto x, \ \partial \mapsto \partial + \lambda x^m .
$$

Mỗi ánh xạ giữ hệ thức $\partial x - x \partial = 1$, vì $[\partial, \partial^m] = 0$ và $[x^m, x] = 0$. Vậy mỗi ánh xạ xác định một tự đồng cấu, như trong @sec:weya-dixmier. Tự đồng cấu $\sigma_{m, -\lambda}$ là nghịch đảo của $\sigma_{m, \lambda}$: hợp của chúng giữ nguyên $\partial$ và biến $x$ thành $x + \lambda \partial^m - \lambda \partial^m = x$. Tương tự, $\tau_{m, -\lambda}$ là nghịch đảo của $\tau_{m, \lambda}$. Vậy mọi ánh xạ này đều là tự đẳng cấu. Dixmier đã chứng minh rằng, sai khác các tích, không có tự đẳng cấu nào khác.

::: proposition prop:weya-automorphisms (Các tự đẳng cấu của $A_1$) {lean="none: Mathlib has no Weyl algebra"}
Cho $k$ là một trường có đặc số $0$. Nhóm các tự đẳng cấu của $A_1(k)$ được sinh bởi các tự đẳng cấu $\sigma_{m, \lambda}$ và $\tau_{m, \lambda}$ với $m \geq 0$ và $\lambda \in k$ [@dixmier1968, Théorème 8.10].
:::

Ta không chứng minh mệnh đề này. Dixmier viết $p, q$ với $[p, q] = 1$ thay cho $\partial, x$ của chúng ta. Chứng minh của ông nghiên cứu các phần tử của $A_1$ mà với chúng $\operatorname{ad} P = [P, \cdot\,]$ là lũy linh địa phương, và chứng minh đó dài. Mệnh đề này không giải quyết giả thuyết Dixmier cho $A_1$. Nó mô tả các tự đẳng cấu, nhưng không nói rằng mọi tự đồng cấu là một trong số chúng.

## Các tự đẳng cấu với n biến

::: remark rem:weya-kontsevich (Một giả thuyết về các tự đẳng cấu)
Giả thuyết Belov-Kanel và Kontsevich phát biểu: với mọi $n \geq 1$, nhóm các tự đẳng cấu của $A_n(\mathbb{C})$ đẳng cấu với nhóm các tự đẳng cấu đa thức của $\mathbb{C}[x_1, \dots, x_{2n}]$ giữ móc $\{x_i, x_{n+i}\} = 1$, $\{x_i, x_j\} = 0$ với $j \neq i \pm n$ [@belovkanelkontsevich2005, Conjecture 1].
:::

Với $n = 1$, giả thuyết này đúng. Jung đã mô tả các ánh xạ đa thức của mặt phẳng có định thức Jacobi bằng $1$, và Dixmier, rồi sau đó Makar-Limanov, đã chỉ ra rằng cùng các công thức đó với các biến không giao hoán mô tả các tự đẳng cấu của $A_1(\mathbb{C})$ [@belovkanelkontsevich2005, Section 1.1]. Một bản thảo của Kanel-Belov, Elishev và Yu (tháng 12 năm 2018, sửa lần cuối vào tháng 12 năm 2020) khẳng định có một chứng minh của giả thuyết này trong đặc số $0$ [@kanelbelovelishevyu2018]. Trang arXiv của bản thảo không ghi tạp chí nào, và vào ngày 2026-12-29, chúng tôi không tìm thấy phiên bản nào đã qua phản biện.

## Tình trạng của các giả thuyết

Chiều ngược lại của @thm:weya-dixmier-jacobian đúng với một sự dịch chuyển chiều: trên một trường có đặc số $0$, giả thuyết Jacobi trong chiều $2n$ kéo theo giả thuyết Dixmier cho $A_n$. Tsuchimoto đã chứng minh điều này [@tsuchimoto2005, Corollary 7.3], và Belov-Kanel và Kontsevich đã đưa ra một chứng minh thứ hai [@belovkanelkontsevich2007]. Cả hai chứng minh đều quy về các trường có đặc số $p$, nơi $A_n$ có một tâm lớn (@prop:weya-centre). Ta chỉ phát biểu chiều ngược lại này và không chứng minh nó. Trước năm 2026, chiều ngược lại này làm cho hai họ giả thuyết, khi xét với mọi $n$, tương đương với nhau.

Vào ngày 2026-12-29, theo hiểu biết của chúng tôi, các câu hỏi của @sec:weya-dixmier có tình trạng như sau.

1. Với $n \geq 3$, giả thuyết Jacobi trong chiều $n$ và giả thuyết Dixmier cho $A_n$ sai trên mọi trường có đặc số $0$ (@thm:weya-dixmier-fails).
2. Với $n = 1$, giả thuyết Jacobi đúng, theo nhận xét sau @def:weya-two-conjectures.
3. Ba câu hỏi còn mở vào ngày 2026-12-29: giả thuyết Jacobi trong chiều $2$, giả thuyết Dixmier cho $A_1$, và giả thuyết Dixmier cho $A_2$. Kanel-Belov và Fedorov nêu đúng ba câu hỏi này vào tháng 11 năm 2026, và họ ghi nhận rằng chưa có phản ví dụ nào cho $A_2$ được thông báo [@kanelbelovfedorov2026, Section 1.1].
4. Ba câu hỏi này liên hệ với nhau. Giả thuyết Dixmier cho $A_2$ kéo theo giả thuyết Jacobi trong chiều $2$ theo @thm:weya-dixmier-jacobian, và giả thuyết Jacobi trong chiều $2$ kéo theo giả thuyết Dixmier cho $A_1$ theo chiều ngược lại. Với $n \geq 2$, giả thiết của chiều ngược lại sai, nên chiều ngược lại không cho biết gì về $A_2$.
5. Một bản thảo của Zheglov (tháng 10 năm 2024, phiên bản 5 của tháng 1 năm 2026) khẳng định có một chứng minh của giả thuyết Dixmier cho $A_1$; vào ngày 2026-12-29, bản thảo này chưa qua phản biện [@zheglov2024].

Vì mọi tự đồng cấu của $A_n(k)$ đều là đơn ánh, giả thuyết Dixmier cho $A_n$ nói rằng $A_n(k)$ không đẳng cấu với một đại số con thực sự của chính nó. Tính Noether không ngăn được điều này: $k[x]$ đẳng cấu với đại số con thực sự $k[x^2]$ của nó. Theo @thm:weya-dixmier-fails, $A_n(k)$ đẳng cấu với một đại số con thực sự của chính nó với mọi $n \geq 3$.

## Tập sách đi tiếp về đâu

Đại số Weyl $A_n(k)$ là một miền Noether (@thm:weya-simple và @thm:weya-noetherian) không giao hoán, nên trường các thương của A4 không áp dụng được. Chương 2 tìm ra điều kiện Ore, điều kiện này cho $A_n(k)$ một vành chia các thương, và Chương 3 và Chương 4 chứng minh định lý Goldie. Chương 10 tìm chiều Gelfand-Kirillov $2n$ của $A_n(k)$ bằng lọc Bernstein của @sec:weya-filtrations, và Chương 11 chứng minh bất đẳng thức Bernstein.

::: check chk:weya-next
1. Kiểm tra rằng $\sigma_{m, \lambda} \circ \sigma_{m, \mu} = \sigma_{m, \lambda + \mu}$.
2. Viết ánh xạ $x \mapsto \partial$, $\partial \mapsto -x$ thành một tích của các ánh xạ $\sigma_{1, \lambda}$ và $\tau_{1, \mu}$.
3. Giải thích vì sao một đại số hữu hạn chiều không đẳng cấu với một đại số con thực sự của chính nó.
:::
