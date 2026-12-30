---
title: "Các điều kiện quyết định các mệnh đề"
source: content/F10-topos-theory/09-cohen-topos/01-cotp-opening.md
source_hash: "21699ca0"
translator: agent
reviewed_by: ""
---

Ta muốn có một tập con $X$ của $\mathbb{N}$ là tập mới: nó khác mỗi tập con mà ta đã có. Ta không thể viết $X$ ra. Thay vào đó, ta mô tả nó bằng các mẩu thông tin hữu hạn. Một *điều kiện* là một hàm bộ phận hữu hạn $p$ từ $\mathbb{N}$ vào $\{0, 1\}$. Nó nói rằng $n \in X$ khi $p(n) = 1$, và rằng $n \notin X$ khi $p(n) = 0$. Một điều kiện $q$ *mở rộng* $p$ nếu $q \supseteq p$ như các tập các cặp, vậy $q$ nói mọi điều mà $p$ nói và có thể nói thêm. Ta viết $q \le p$, để một điều kiện nhỏ hơn mang nhiều thông tin hơn. Điều kiện rỗng $\varnothing$ không nói gì, và nó là phần tử lớn nhất của thứ tự.

## Cưỡng bức một mệnh đề

Xét mệnh đề “$7 \in X$”. Điều kiện $\{7 \mapsto 1\}$ cưỡng bức mệnh đề này: mọi mở rộng của điều kiện đó vẫn nói rằng $7 \in X$. Điều kiện $\{7 \mapsto 0\}$ cưỡng bức “$7 \notin X$”. Điều kiện $\{3 \mapsto 1\}$ không quyết định mệnh đề này. Nhưng mỗi mở rộng của nó có thể được mở rộng thêm một lần nữa để quyết định mệnh đề: thêm $7 \mapsto 1$ hoặc $7 \mapsto 0$. @fig:cotp-opening cho thấy ba trường hợp này.

Vậy tập các điều kiện quyết định “$7 \in X$” là *trù mật*: dưới mỗi điều kiện có một điều kiện thuộc tập đó. Nhiều mệnh đề có tính chất này. Cho $A \subseteq \mathbb{N}$ là một tập cũ, được cho trước. Các điều kiện làm cho $X$ khác $A$ tạo thành một tập trù mật. Thật vậy, một điều kiện $q$ là hữu hạn, nên nó bỏ sót một số $n$ nào đó. Khi đó ta thêm $n \mapsto 0$ nếu $n \in A$ và thêm $n \mapsto 1$ nếu $n \notin A$. Mở rộng này nói rằng $n$ thuộc đúng một trong hai tập $X$ và $A$.

## Các giá trị chân lý từ các điều kiện

Phương pháp forcing trong F9 chọn một bộ lọc các điều kiện gặp mọi tập trù mật, và dựng một mô hình từ bộ lọc đó. Chương này đi một con đường khác. Nó giữ mọi điều kiện cùng một lúc và dùng chúng làm các giai đoạn của một topos. Khi đó một mệnh đề $\phi$ có một giá trị chân lý: tập các điều kiện cưỡng bức $\phi$. Một tập dưới các điều kiện là một giá trị chân lý khi nó có tính chất của “không không”. Nếu tập đó trù mật dưới $p$, thì $p$ đã thuộc tập đó. Mục 8.8 đã tìm ra đúng tôpô này trên một tập sắp thứ tự bộ phận.

Trong topos này, $X$ là một vật, vật con generic. Mệnh đề “$7 \in X$” không đúng tại giai đoạn $\varnothing$, và nó cũng không sai tại đó. Nhưng “$7 \in X$ hoặc $7 \notin X$” đúng, vì các điều kiện quyết định mệnh đề là trù mật. “$X$ khác $A$” đúng với mỗi tập cũ $A$. Logic ở đây là logic Boole, và nó là logic của quan hệ cưỡng bức.

## Kế hoạch của chương

Ta không lấy một tập mới mà lấy cả một họ các tập mới, mỗi tập ứng với một phần tử của một tập $B$. Cho $B$ lớn hơn tập các số thực. Khi đó topos có nhiều tập con của $\mathbb{N}$ hơn số phần tử của bản sao $\mathcal{P}(\mathbb{N})$ của chính nó. Mục 9.4 đến Mục 9.6 chứng minh rằng giả thuyết continuum không đúng ở đó, theo dạng nội tại của Mục 9.2. Mục 9.7 dùng một tập sắp thứ tự bộ phận các điều kiện thứ hai để làm cho giả thuyết này đúng. Các topos này không có đủ phần tử toàn cục, nên chúng không phải là các mô hình của ETCS. Mục 9.8 sửa điều này bằng một thương của topos theo bộ lọc, và Mục 9.9 thu được hai mô hình của ETCS, một mô hình có giả thuyết đó và một mô hình không có.

ETCS không có tiên đề thay thế, nên các mô hình này không trực tiếp nói điều gì về ZFC. F9 chứng minh tính độc lập của giả thuyết continuum với ZFC bằng các mô hình đếm được và các tên. Bảng trong Mục 9.9 đặt các công cụ của F9 cạnh các công cụ của chương này.

::: check chk:cotp-opening
Điều kiện nào trong các điều kiện $\{2 \mapsto 1\}$, $\{2 \mapsto 1, 5 \mapsto 0\}$ và $\{5 \mapsto 1\}$ cưỡng bức “$2 \in X$ và $5 \notin X$”? Điều kiện nào cưỡng bức phủ định của mệnh đề đó? Tìm một mở rộng của $\{5 \mapsto 1\}$ cưỡng bức mệnh đề “$2 \in X$ hoặc $5 \notin X$”.
:::
