---
title: "Các sơ đồ"
source: content/F8-model-theory/01-structures-theories/03-mstr-diagrams.md
source_hash: "b808ea14"
translator: agent
reviewed_by: ""
---

Bảng cộng của một nhóm hữu hạn là một danh sách hữu hạn các đẳng thức, mỗi ô của bảng cho một đẳng thức. Khi các phần tử có tên, mỗi cấu trúc đều có một danh sách như thế. Mục này so sánh hai danh sách, một danh sách ngắn và một danh sách đầy đủ, và tìm hiểu xem một mô hình của mỗi danh sách trông như thế nào.

## Hai danh sách câu

Một *câu nguyên tử* là một công thức nguyên tử không có biến, chẳng hạn $c_1 + c_2 = c_0$ hoặc $c_1 < c_2$.

::: definition def:mstr-diagrams (Các sơ đồ)
Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc.

1. **Sơ đồ nguyên tử** $\operatorname{Diag}(\mathfrak{M})$ của $\mathfrak{M}$ là tập mọi câu nguyên tử và mọi phủ định của câu nguyên tử của $\mathcal{L}(M)$ đúng trong $\mathfrak{M}_M$.
2. **Sơ đồ sơ cấp** $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{M})$ của $\mathfrak{M}$ là tập $\operatorname{Th}(\mathfrak{M}_M)$ gồm mọi câu của $\mathcal{L}(M)$ đúng trong $\mathfrak{M}_M$.
:::

::: lean def:mstr-diagrams
:::

Dấu bằng là một ký hiệu logic, nên $c_a = c_b$ là một câu nguyên tử. Với $a \neq b$, sơ đồ nguyên tử chứa $\neg (c_a = c_b)$.

::: example ex:mstr-cyclic-three (Nhóm có ba phần tử)
Cho $\mathfrak{M} = (\mathbb{Z}/3, +)$, với các phần tử $0, 1, 2$. @fig:mstr-diagram cho thấy bảng cộng và các câu. Chín ô cho chín đẳng thức, chẳng hạn $c_1 + c_2 = c_0$. Ba cặp phần tử khác nhau cho ba câu “khác nhau” $c_0 \neq c_1$, $c_0 \neq c_2$ và $c_1 \neq c_2$. Mười hai câu này quyết định mọi câu khác trong sơ đồ nguyên tử. Thật vậy, nhờ chín đẳng thức, mỗi hạng thức không có biến bằng một trong các hằng $c_0, c_1, c_2$. Khi đó các câu “khác nhau” quyết định một đẳng thức giữa hai hạng thức là đúng hay sai. Chẳng hạn, $(c_1 + c_1) + c_2 = c_1$ suy ra từ $c_1 + c_1 = c_2$ và $c_2 + c_2 = c_1$.
:::

::: figure fig:mstr-diagram {fig=f8-mstr-diagram width=0.95}
Trái: bảng cộng của nhóm có ba phần tử. Phải: chín đẳng thức mà bảng cho, và ba câu nói rằng các phần tử đôi một khác nhau. Sơ đồ nguyên tử còn chứa vô hạn câu khác với các hạng thức dài hơn, và tất cả đều suy ra từ mười hai câu này.
:::

Mười hai câu này có những mô hình nào? Mỗi nhóm chứa một phần tử cấp 3 cho một mô hình. Nhưng các câu này chỉ nói về ba phần tử. Một cấu trúc có miền gồm mười phần tử, với một phép toán theo đúng bảng trên ba phần tử trong số đó và nhận giá trị bất kỳ ở những chỗ khác, cũng là một mô hình. Cấu trúc ấy không nhất thiết là một nhóm. Sơ đồ sơ cấp mạnh hơn nhiều. Nó chứa các tiên đề của nhóm, và nó chứa câu “có đúng ba phần tử”. Vậy các mô hình của nó có ba phần tử, và chúng là các bản sao của $\mathbb{Z}/3$.

## Các mô hình của một sơ đồ

Một *phép nhúng* của $\mathfrak{M}$ vào $\mathfrak{N}$ là một đẳng cấu từ $\mathfrak{M}$ lên một cấu trúc con của $\mathfrak{N}$. Một phép nhúng sơ cấp là một phép nhúng: hãy áp dụng định nghĩa cho các công thức $x = y$, $R(x)$, $f(x) = y$ và $c = y$.

::: proposition prop:mstr-diagram (Các mô hình của các sơ đồ)
Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc. Cho $\mathfrak{N}'$ là một $\mathcal{L}(M)$-cấu trúc, gọi $\mathfrak{N}$ là thu hẹp của nó về $\mathcal{L}$, và gọi $h \colon M \to N$ là ánh xạ đưa $a$ tới giá trị của $c_a$ trong $\mathfrak{N}'$.

1. Cấu trúc $\mathfrak{N}'$ là một mô hình của $\operatorname{Diag}(\mathfrak{M})$ khi và chỉ khi $h$ là một phép nhúng của $\mathfrak{M}$ vào $\mathfrak{N}$.
2. Cấu trúc $\mathfrak{N}'$ là một mô hình của $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{M})$ khi và chỉ khi $h$ là một phép nhúng sơ cấp của $\mathfrak{M}$ vào $\mathfrak{N}$.
3. Giả sử $h$ là một phép nhúng. Khi đó có một mở rộng $\mathfrak{N}^*$ của $\mathfrak{M}$ và một đẳng cấu $k \colon \mathfrak{N} \to \mathfrak{N}^*$ sao cho $k(h(a)) = a$ với mọi $a \in M$. Nếu $h$ sơ cấp, thì $\mathfrak{M} \preccurlyeq \mathfrak{N}^*$.
:::

::: proof
Với mỗi $\mathcal{L}$-công thức $\varphi(x)$ và mỗi bộ $a$ trong $M$, @thm:fol-substitution cho
$$ \mathfrak{N}' \models \varphi(c_a) \iff \mathfrak{N} \models \varphi(h(a)) . $$

Ta gọi đây là quy tắc về tên.

*Phần 2.* Mỗi câu của $\mathcal{L}(M)$ có dạng $\varphi(c_a)$ với một $\mathcal{L}$-công thức $\varphi$. Sơ đồ sơ cấp chứa $\varphi(c_a)$ nếu $\mathfrak{M} \models \varphi(a)$, và chứa $\neg \varphi(c_a)$ trong trường hợp ngược lại. Vậy theo quy tắc về tên, $\mathfrak{N}'$ là một mô hình của nó khi và chỉ khi $\mathfrak{M} \models \varphi(a)$ và $\mathfrak{N} \models \varphi(h(a))$ tương đương với nhau, với mọi $\varphi$ và $a$.

*Phần 1.* Cũng như vậy, $\mathfrak{N}'$ là một mô hình của sơ đồ nguyên tử khi và chỉ khi sự tương đương này đúng với mọi $\varphi$ nguyên tử. Nếu $h$ là một phép nhúng, sự tương đương đúng với $\varphi$ nguyên tử, theo @prop:fol-substructure-qf và @thm:fol-isomorphism-invariance. Ngược lại, giả sử nó đúng với $\varphi$ nguyên tử. Công thức $x = y$ cho thấy $h$ là đơn ánh. Công thức $f(x) = y$ cho thấy $h(f(a)) = f(h(a))$ với mỗi ký hiệu hàm $f$, và $c = y$ cho thấy $h$ đưa giá trị của mỗi hằng $c$ trong $\mathfrak{M}$ tới giá trị của $c$ trong $\mathfrak{N}$. Vậy $h(M)$ là miền của một cấu trúc con của $\mathfrak{N}$. Các công thức $R(x)$ cho thấy $h$ giữ mỗi quan hệ theo cả hai chiều. Vậy $h$ là một đẳng cấu lên cấu trúc con này.

*Phần 3.* Chọn một tập $N^*$ chứa $M$ và một song ánh $k \colon N \to N^*$ sao cho $k(h(a)) = a$ với $a \in M$. Chẳng hạn, lấy $N^*$ là hợp của $M$ và một bản sao của $N \setminus h(M)$ rời với $M$. Trên $N^*$, ta cho mỗi ký hiệu một nghĩa sao cho $k$ trở thành một đẳng cấu. Khi đó phép bao hàm của $M$ vào $N^*$ là ánh xạ $k \circ h$. Nó là một phép nhúng, và nó sơ cấp nếu $h$ sơ cấp.
:::

::: lean prop:mstr-diagram
:::

Phần 2 bao gồm @lem:lsk-diagram. Phần 3 là ý nghĩa của cụm từ “sai khác một đẳng cấu”. Một mô hình của sơ đồ sơ cấp không chứa chính $M$, nhưng nó chứa một bản sao, và sau khi đổi tên thì bản sao ấy là $M$.

::: example ex:mstr-diagram-order (Hai sơ đồ của một thứ tự)
Sơ đồ nguyên tử của $(\mathbb{Z}, <)$ cho biết, với hai số nguyên khác nhau bất kỳ, số nào nhỏ hơn. Thứ tự $(\mathbb{Q}, <)$ là một mô hình của sơ đồ này, khi $c_a$ có giá trị $a$, vì phép bao hàm là một phép nhúng. Nó không phải là mô hình của sơ đồ sơ cấp, vì sơ đồ sơ cấp chứa $\nu(c_0, c_1)$ của @ex:mstr-even-integers.
:::

Vậy sơ đồ nguyên tử tạo ra các mở rộng, còn sơ đồ sơ cấp tạo ra các mở rộng sơ cấp. Để tìm một mở rộng có một tính chất nào đó, ta thêm các câu vào một sơ đồ và tìm một mô hình của tất cả các câu ấy.

::: check chk:mstr-diagrams
1. Lấy thứ tự có hai phần tử $0 < 1$. Trong các câu có dạng $c_i < c_j$, $c_i = c_j$ và phủ định của chúng, những câu nào thuộc sơ đồ nguyên tử của thứ tự này?
2. Cho $\mathfrak{M}$ hữu hạn. Các mô hình của $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{M})$ là những cấu trúc nào?
3. Sơ đồ nào của trường $\mathbb{Q}$ có trường $\mathbb{R}$ là một mô hình?
:::
