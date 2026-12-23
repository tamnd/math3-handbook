---
title: Cấu trúc
source: content/F2-logic/05-first-order-languages/04-fol-structures.md
source_hash: "26219f54"
translator: agent
reviewed_by: ""
---

Một ngôn ngữ là một danh sách ký hiệu. Một cấu trúc cho các ký hiệu một nghĩa. Nó có một tập đối tượng để các biến chạy trên đó, và một phần tử, một hàm hoặc một quan hệ cho mỗi ký hiệu. Mục này định nghĩa cấu trúc và cho các ví dụ mà phần còn lại của chương dùng tới.

## Cấu trúc cho một ngôn ngữ

::: definition def:fol-structure (Cấu trúc)
Cho $\mathcal{L}$ là một ngôn ngữ. Một $\mathcal{L}$-**cấu trúc** $\mathfrak{A}$ gồm:

1. một tập khác rỗng $A$, gọi là *miền* của $\mathfrak{A}$;
2. với mỗi ký hiệu hằng $c$ của $\mathcal{L}$, một phần tử $c^{\mathfrak{A}} \in A$;
3. với mỗi ký hiệu hàm $n$ ngôi $f$ của $\mathcal{L}$, một hàm $f^{\mathfrak{A}} \colon A^n \to A$;
4. với mỗi ký hiệu quan hệ $n$ ngôi $R$ của $\mathcal{L}$, một quan hệ $R^{\mathfrak{A}} \subseteq A^n$.

Phần tử $c^{\mathfrak{A}}$, hàm $f^{\mathfrak{A}}$ và quan hệ $R^{\mathfrak{A}}$ là các *diễn giải* của $c$, $f$ và $R$ trong $\mathfrak{A}$.
:::

::: lean def:fol-structure
:::

Ở đây $A^n$ là tích Descartes của $n$ bản sao của $A$ (@def:cartesian-product). Một hàm $A^n \to A$ là một hàm như trong @def:function, và $R^{\mathfrak{A}} \subseteq A^n$ là một quan hệ của F1 (@def:relation) với $n$ vị trí. Ta viết các cấu trúc bằng các chữ Fraktur $\mathfrak{A}$, $\mathfrak{B}$ và $\mathfrak{N}$, và các miền của chúng bằng các chữ Latinh $A$, $B$ và $N$. Khi ngôn ngữ hữu hạn, ta liệt kê cấu trúc thành một bộ, như $\mathfrak{A} = (A, c^{\mathfrak{A}}, f^{\mathfrak{A}}, R^{\mathfrak{A}})$, và ta thường viết tên thông thường của một hàm hay một quan hệ thay cho $f^{\mathfrak{A}}$ hay $R^{\mathfrak{A}}$.

Hai quy tắc trong định nghĩa là các lựa chọn. Thứ nhất, miền không rỗng. Mỗi cấu trúc có một phần tử, nên câu $\exists x \, (x = x)$ sẽ đúng trong mỗi cấu trúc, và @lem:fol-prenex-rules cần điều này. Thứ hai, không có diễn giải nào cho $=$. Ký hiệu bằng là một ký hiệu logic, và trong mỗi cấu trúc nó có nghĩa là sự bằng nhau của các phần tử.

## Ví dụ

::: example ex:fol-structures (Cấu trúc)
1. *Mô hình chuẩn của số học* $\mathfrak{N} = (\mathbb{N}, 0, S, +, \cdot, <)$ là $\mathcal{L}_{\mathrm{ar}}$-cấu trúc có miền $\mathbb{N}$, trong đó $0^{\mathfrak{N}}$ là số $0$, $S^{\mathfrak{N}}(n) = n + 1$, và $+$, $\cdot$ và $<$ có nghĩa thông thường của chúng.
2. Với ngôn ngữ $\{0, 1, +, \cdot\}$, cấu trúc $\mathbb{Z}_5$ có miền $\{0, 1, 2, 3, 4\}$ gồm các số dư theo môđun $5$, với phép cộng và phép nhân theo môđun $5$, như trong F1, Mục 6.5 và Chương 9. Cấu trúc $\mathbb{Z}_6$ giống vậy với môđun $6$.
3. Với ngôn ngữ $\{<\}$, các cấu trúc $(\mathbb{N}, <)$, $(\mathbb{Z}, <)$, $(\mathbb{Q}, <)$, $(\mathbb{R}, <)$ và $(\{0, 1, 2, 3\}, <)$ diễn giải $<$ là thứ tự thông thường. Cấu trúc $(\{1, 2, \dots, 6\}, \mid)$ diễn giải $<$ là quan hệ “chia hết”.
4. Với ngôn ngữ $\{E\}$, một cấu trúc là một tập $G$ cùng một quan hệ $E^{\mathfrak{G}} \subseteq G^2$: một đồ thị có hướng, với một cạnh từ $a$ tới $b$ khi $(a, b) \in E^{\mathfrak{G}}$. Cấu trúc $\mathfrak{G}$ của @fig:fol-digraph-structure có miền $\{a, b, c, d\}$ và các cạnh $(a, b)$, $(b, c)$, $(c, a)$ và $(d, a)$.
5. Với ngôn ngữ $\{c, f, R\}$, cấu trúc $\mathfrak{A}$ của @fig:fol-structure-tables có miền $\{0, 1, 2, 3\}$, với $c^{\mathfrak{A}} = 0$, hàm $f^{\mathfrak{A}}$ với $0 \mapsto 1$, $1 \mapsto 2$, $2 \mapsto 3$ và $3 \mapsto 1$, và
$$
R^{\mathfrak{A}} = \{(0, 1), (0, 3), (1, 2), (2, 2), (2, 3), (3, 1)\} .
$$
:::

::: figure fig:fol-structure-tables {fig=f2-fol-structure-tables width=0.95}
Cấu trúc $\mathfrak{A}$ cho ngôn ngữ $\{c, f, R\}$, được cho bằng bảng. Hằng $c^{\mathfrak{A}}$ là một phần tử, và hàm $f^{\mathfrak{A}}$ là một bảng có một hàng. Quan hệ $R^{\mathfrak{A}}$ là một bảng có số $1$ ở hàng $a$ và cột $b$ khi $(a, b) \in R^{\mathfrak{A}}$. Phần bên phải vẽ cùng dữ liệu thành một hình: các mũi tên cho $R^{\mathfrak{A}}$, và các mũi tên nét đứt cho $f^{\mathfrak{A}}$.
:::

::: figure fig:fol-digraph-structure {fig=f2-fol-digraph-structure width=0.7}
Cấu trúc $\mathfrak{G}$ cho ngôn ngữ $\{E\}$, với miền $\{a, b, c, d\}$ và bốn cạnh. Một cấu trúc cho một ký hiệu quan hệ hai ngôi là một đồ thị có hướng, và một đồ thị có hướng là một cấu trúc cho $\{E\}$.
:::

Một cấu trúc hữu hạn là một lượng dữ liệu hữu hạn. Nếu $A$ có $n$ phần tử, thì một cấu trúc cho $\{c, f, R\}$ với miền $A$ chọn một trong $n$ phần tử cho $c$, một trong $n^n$ hàm cho $f$, và một trong $2^{n^2}$ quan hệ cho $R$. Vậy có $n \cdot n^n \cdot 2^{n^2}$ cấu trúc như vậy, tức là $67\,108\,864$ với $n = 4$. Nhiều cấu trúc trong số này chỉ khác nhau ở tên của các phần tử; @sec:fol-isomorphism đếm chúng sai khác một đẳng cấu.

## Một tập, nhiều cấu trúc

Một cấu trúc nhiều hơn miền của nó. Tập $\{0, 1, 2, 3\}$ mang cấu trúc thứ tự $(\{0, 1, 2, 3\}, <)$, cấu trúc $\mathfrak{A}$ cho $\{c, f, R\}$, và $2^{16}$ cấu trúc cho $\{<\}$, mỗi cấu trúc ứng với một quan hệ trên nó. Và cùng một ngôn ngữ có những cấu trúc thuộc nhiều loại rất khác nhau: ngôn ngữ của thứ tự $\{<\}$ có $(\mathbb{Q}, <)$ và $(\{1, \dots, 6\}, \mid)$, và cả mỗi đồ thị có hướng, được đọc với $<$ thay cho $E$. Một câu của ngôn ngữ nói về mỗi cấu trúc này, và @sec:fol-satisfaction định nghĩa chân lý của nó trong mỗi cấu trúc.

Một cấu trúc cho một ngôn ngữ $\mathcal{L}'$ cho một cấu trúc cho mỗi ngôn ngữ nhỏ hơn $\mathcal{L} \subseteq \mathcal{L}'$: giữ miền và các diễn giải của các ký hiệu của $\mathcal{L}$, và quên phần còn lại. Đây là *thu hẹp* của cấu trúc về $\mathcal{L}$. Chẳng hạn, $(\mathbb{N}, <)$ là thu hẹp của $\mathfrak{N}$ về $\{<\}$. Theo chiều ngược lại, một cấu trúc có thể được mở rộng bằng các diễn giải của các ký hiệu mới. Chương 7 mở rộng các cấu trúc bằng các ký hiệu hằng mới, mỗi ký hiệu cho một phần tử.

Trong gói examples/F2/fol kiểu `Structure` lưu một cấu trúc hữu hạn có miền $\{0, 1, \dots, n - 1\}$. Nó có cỡ $n$ và các ánh xạ từ các ký hiệu hàm và quan hệ tới các hàm Go trên các danh sách phần tử, và một ký hiệu hằng là một ký hiệu hàm không có đối số. Các bài kiểm thử dựng $\mathbb{Z}_5$, cấu trúc $\mathfrak{A}$, đồ thị $\mathfrak{G}$ và thứ tự trên bốn phần tử theo cách này.

::: check chk:fol-structures
1. Trong $\mathfrak{A}$, hãy tính $f^{\mathfrak{A}}(f^{\mathfrak{A}}(c^{\mathfrak{A}}))$, và liệt kê các phần tử $b$ với $(b, 2) \in R^{\mathfrak{A}}$.
2. Có bao nhiêu cấu trúc cho ngôn ngữ $\{<\}$ có miền $\{0, 1, 2\}$? Bao nhiêu trong số đó diễn giải $<$ là một thứ tự toàn phần ngặt?
3. Có cấu trúc nào cho $\{c, f, R\}$ với miền $\varnothing$ không? Với một phần tử thì sao?
:::
