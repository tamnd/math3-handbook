---
title: "Điều mà định lý không nói"
source: content/N15-several-complex-variables/06-levi-problem/08-lvpb-limits.md
source_hash: "16762e39"
translator: agent
reviewed_by: ""
---

@thm:lvpb-levi cho ta một hàm trên $\Omega$ không thác triển được qua bất kỳ điểm biên nào. Định lý không nói gì về giá trị của hàm này ở gần $\partial\Omega$, và đó là một định lý về các tập con của $\mathbb{C}^n$. Ta phát biểu ba kết quả đi xa hơn. Chứng minh của các kết quả này không có trong cuốn sách này, trừ một phần của kết quả thứ ba.

## Các hàm trơn đến tận biên

Các hàm của @thm:lvpb-levi có thể không bị chặn, như $\frac1q$ trong @ex:lvpb-lucky. Có hay không một hàm không thác triển được mà mọi đạo hàm đều liên tục đến tận biên? Đối với đĩa đơn vị, $\sum_k 2^{-k^2} z^{2^k}$ là một ví dụ. Đối với các miền có biên trơn, câu trả lời là “có” [@catlin1980].

- Cho $\Omega \subset \mathbb{C}^n$ là một miền giả lồi bị chặn có biên thuộc lớp $C^\infty$. Khi đó có $f \in \mathcal{O}(\Omega)$ sao cho mọi đạo hàm của $f$ thác triển liên tục được lên $\overline\Omega$, và $f$ không có thác triển chỉnh hình lên một lân cận của bất kỳ điểm biên nào.

Cũng với các miền đó, gọi $\mathcal{A}$ là đại số gồm mọi $f \in \mathcal{O}(\Omega)$ có tính chính quy này. Hakim và Sibony [@hakimsibony1980] chỉ ra rằng mỗi đồng cấu đại số $\mathcal{A} \to \mathbb{C}$ khác 0 là phép lấy giá trị tại một điểm của $\overline\Omega$. Vậy $\mathcal{A}$ xác định miền đóng.

Ở đây, biên trơn là cần thiết. Đối với tam giác Hartogs $\{ \lvert z \rvert < \lvert w \rvert < 1 \}$ của Mục 3.4, mỗi hàm trơn đến tận biên đều thác triển được lên song đĩa: đó là @exr:dhol-triangle-smooth.

## Hợp tăng của các đa tạp

@cor:lvpb-union là một định lý về các tập con của $\mathbb{C}^n$. Trên các đa tạp phức, các *đa tạp Stein* của Chương 10 thay chỗ cho các miền chỉnh hình. Fornæss [@fornaess1976] đã tìm được một dãy tăng các đa tạp Stein mà hợp không là đa tạp Stein. Trong $\mathbb{C}^n$, hàm $-\log d_\Omega$ kiểm soát giới hạn, còn nói chung một đa tạp không có hàm như vậy.

## Phép chia có cận

Cho $g_1, \ldots, g_m \in \mathcal{O}(\Omega)$. Những hàm $f$ nào có dạng $f = \sum_j h_j g_j$ với $h_j \in \mathcal{O}(\Omega)$? Mỗi không điểm chung của các $g_j$ phải là không điểm của $f$, và điều này chưa đủ. Định lý Skoda [@skoda1972, Định lý 1] cho một điều kiện đủ dưới dạng tích phân. Cho $\Omega$ là miền giả lồi, $\psi \in \operatorname{PSH}(\Omega)$, $\alpha > 1$, $q = \min(n, m - 1)$ và $\lvert g \rvert^2 = \sum_j \lvert g_j \rvert^2$. Nếu vế phải hữu hạn thì có các $h_j$ như vậy với
$$ \int_\Omega \lvert h \rvert^2 \, \lvert g \rvert^{-2\alpha q} e^{-\psi} \, d\lambda \le \frac{\alpha}{\alpha - 1} \int_\Omega \lvert f \rvert^2 \, \lvert g \rvert^{-2\alpha q - 2} e^{-\psi} \, d\lambda . $$ {#eq:lvpb-skoda}

Nếu các $g_j$ không có không điểm chung thì với mỗi $f$, một hàm $\psi$ thích hợp làm cho vế phải hữu hạn. Vậy mỗi $f$ có dạng này. @exr:lvpb-two-functions và @exr:lvpb-more-functions chứng minh trường hợp này bằng các phương pháp của chương này. Với $m = 2$, @exr:lvpb-division còn chứng minh cả cận @eq:lvpb-skoda.

::: check chk:lvpb-limits
1. Vì sao $\sum_k 2^{-k^2} z^{2^k}$ có đạo hàm liên tục mọi cấp trên đĩa đơn vị đóng?
2. Bước nào trong chứng minh của @cor:lvpb-union không có nghĩa trên một đa tạp phức?
3. Cho $m = 1$ trong @eq:lvpb-skoda. Khi đó định lý nói gì?
:::
