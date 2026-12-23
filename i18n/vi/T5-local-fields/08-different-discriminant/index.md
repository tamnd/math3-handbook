---
title: "Iđêan sai phân và biệt thức"
source: content/T5-local-fields/08-different-discriminant/index.md
source_hash: "38fc448e"
translator: agent
reviewed_by: ""
---

Biệt thức của một trường số là một số nguyên. Nó cho biết những số nguyên tố nào phân nhánh, và nó đo độ lớn của vành các số nguyên. Với trường $\mathbb{Q}(\sqrt[3]{10})$, biệt thức là $-300 = -2^2 \cdot 3 \cdot 5^2$. Ba lũy thừa nguyên tố trong số này đến từ ba trường địa phương, như trong @fig:ldif-opening. Nếu biết các mở rộng của $\mathbb{Q}_2$, $\mathbb{Q}_3$ và $\mathbb{Q}_5$ gắn với trường này thì ta biết biệt thức, và không cần đến cơ sở nguyên.

::: figure fig:ldif-opening {fig=t5-ldif-opening width=0.95}
Biệt thức $-2700$ của đa thức $x^3 - 10$ và biệt thức $-300$ của trường $\mathbb{Q}(\sqrt[3]{10})$. Mỗi ô là một thừa số nguyên tố. Biệt thức của trường thiếu hai thừa số $3$ vì $x^3 - 10$ khả quy trên $\mathbb{Q}_3$.
:::

Mỗi lũy thừa nguyên tố này được xác định bởi một số địa phương: số mũ của iđêan sai phân. Iđêan sai phân là một iđêan của trường lớn hơn, và nó trả lời câu hỏi: một tập có thể lớn đến đâu nếu mọi vết của nó đều nguyên? Trong T2, nó đã được định nghĩa cho các trường số. Ở đây ta tính nó cho một trường đầy đủ. Khi đó phép tính trở nên dễ dàng: chỉ cần một đạo hàm. Với một mở rộng Galois, số mũ là một tổng lấy theo các nhóm phân nhánh của Chương 7. Đây là một công thức của Hilbert.

Hai mục cuối trở lại với các trường số. Ta tìm biệt thức của $\mathbb{Q}(\sqrt[p]m)$ với mọi số nguyên tố lẻ $p$. Sau đó ta chứng tỏ rằng chỉ có hữu hạn trường số có bậc cho trước và không phân nhánh bên ngoài một tập hữu hạn cho trước các số nguyên tố, và ta liệt kê các trường bậc ba ứng với tập $\{2, 3\}$.

## Mục tiêu

Sau chương này bạn có thể:

- tính iđêan sai phân và biệt thức của một mở rộng của một trường địa phương từ một đạo hàm;
- dùng công thức Hilbert, kể cả cho một mở rộng không phải là mở rộng Galois;
- cho biết những số mũ nào có thể xảy ra với $e$ và $p$ cho trước;
- tìm biệt thức của một trường số theo từng số nguyên tố;
- tính biệt thức của một trường thuần túy có bậc nguyên tố mà không cần biết các số nguyên của trường;
- chứng minh rằng với mỗi bậc, chỉ có hữu hạn trường thỏa mãn một điều kiện cho trước về phân nhánh.

## Kiến thức cần có

Từ T2, bạn cần iđêan sai phân của một trường số và chuẩn của nó (@def:ramk-different, @thm:ramk-different-norm), và định lý Hermite (@thm:geon-hermite). Từ Chương 5, bạn cần cơ sở của $\mathcal{O}_L$ (@thm:lext-ef) và các chỗ của một trường số nằm trên $p$ (@thm:lext-tensor, @cor:lext-local-norm). Từ Chương 6, bạn cần các đa thức Eisenstein (@thm:lunr-eisenstein) và phần không phân nhánh lớn nhất của một mở rộng (@cor:lunr-inertia-field). Mục 4 dùng các nhóm phân nhánh và cách đánh số trên của Chương 7.

Trong các mục 2 đến 5, $K$ là một trường đầy đủ với một định giá rời rạc, $\pi$ là một phần tử đơn trị hóa và $k$ là trường thặng dư. Mở rộng $L/K$ là một mở rộng hữu hạn tách được bậc $n$, với trường thặng dư $\ell$ và một phần tử đơn trị hóa $\Pi$. Ta viết $e = e(L/K)$ và $f = f(L/K)$. Các định giá $v_K$ và $v_L$ có nhóm giá trị $\mathbb{Z}$, và ta dùng $v_L$ cho cả các phần tử của $\bar K$.
