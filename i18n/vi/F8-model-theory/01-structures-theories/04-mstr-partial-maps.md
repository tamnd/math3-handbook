---
title: "Ánh xạ sơ cấp bộ phận"
source: content/F8-model-theory/01-structures-theories/04-mstr-partial-maps.md
source_hash: "97f52a87"
translator: agent
reviewed_by: ""
---

Một phép nhúng sơ cấp được xác định trên cả một cấu trúc. Nhiều khi ta chỉ biết một số phần tử phải được đưa tới đâu. Mục này chỉ ra rằng có thể mở rộng một ánh xạ như thế nếu không công thức nào ngăn cấm điều đó và cấu trúc đích được phép lớn lên.

## Định nghĩa

::: definition def:mstr-partial-elementary (Ánh xạ sơ cấp bộ phận)
Cho $\mathfrak{M}$ và $\mathfrak{N}$ là các $\mathcal{L}$-cấu trúc và $A \subseteq M$. Một ánh xạ $f \colon A \to N$ là một **ánh xạ sơ cấp bộ phận** từ $\mathfrak{M}$ tới $\mathfrak{N}$ nếu
$$ \mathfrak{M} \models \varphi(a) \iff \mathfrak{N} \models \varphi(f(a)) $$
với mỗi $\mathcal{L}$-công thức $\varphi(x)$ và mỗi bộ hữu hạn $a$ trong $A$. Các công thức không có biến tự do, ứng với bộ rỗng, cũng được tính.
:::

::: lean def:mstr-partial-elementary
:::

Công thức $x = y$ cho thấy $f$ là đơn ánh. Với $A = M$, ánh xạ là một phép nhúng sơ cấp. Với $A = \emptyset$, chỉ còn lại các câu, nên ánh xạ rỗng là sơ cấp bộ phận khi và chỉ khi $\mathfrak{M} \equiv \mathfrak{N}$. Nếu giữa hai cấu trúc có một ánh xạ sơ cấp bộ phận nào đó, thì hai cấu trúc ấy tương đương sơ cấp.

::: example ex:mstr-partial-maps (Ba ánh xạ)
1. Trong $(\mathbb{Z}, <)$, ánh xạ với $0 \mapsto 0$ và $1 \mapsto 2$ giữ thứ tự của hai điểm. Nhưng nó không phải là sơ cấp bộ phận, vì $\nu(0, 1)$ đúng còn $\nu(0, 2)$ sai.
2. Nếu $\sigma$ là một tự đẳng cấu của $\mathfrak{M}$, thì hạn chế của $\sigma$ trên một tập $A$ bất kỳ là một ánh xạ sơ cấp bộ phận từ $\mathfrak{M}$ tới $\mathfrak{M}$.
3. Không phải ánh xạ sơ cấp bộ phận nào cũng có được từ một tự đẳng cấu. Trong $(\mathbb{Q}, <)$, gọi $A$ là tập các số $-1/n$ với $n \geq 1$, và chọn các số hữu tỉ $b_1 < b_2 < \cdots$ có giới hạn $\sqrt{2}$. Ánh xạ $-1/n \mapsto b_n$ giữ thứ tự. Theo tính chất khử lượng từ (@thm:dfn-dlo-qe), nó là sơ cấp bộ phận. Một tự đẳng cấu của $(\mathbb{Q}, <)$ mở rộng ánh xạ này sẽ phải đưa $0$, cận trên nhỏ nhất của $A$ trong $\mathbb{Q}$, tới một cận trên nhỏ nhất của các $b_n$ trong $\mathbb{Q}$. Nhưng không có cận trên nhỏ nhất nào như vậy.
:::

## Định lý mở rộng ánh xạ

::: theorem thm:mstr-extend-map (Mở rộng một ánh xạ sơ cấp bộ phận)
Cho $\mathfrak{M}$ và $\mathfrak{N}$ là các $\mathcal{L}$-cấu trúc, cho $A \subseteq M$, và cho $f \colon A \to N$ là một ánh xạ sơ cấp bộ phận từ $\mathfrak{M}$ tới $\mathfrak{N}$. Khi đó có một mở rộng sơ cấp $\mathfrak{N}^*$ của $\mathfrak{N}$ và một phép nhúng sơ cấp $g \colon \mathfrak{M} \to \mathfrak{N}^*$ sao cho $g(a) = f(a)$ với mọi $a \in A$.
:::

::: lean thm:mstr-extend-map
:::

@fig:mstr-extend-map cho thấy tình huống này. Chứng minh có bốn bước, và mỗi chứng minh bằng tính compact trong cuốn sách này đều có bốn bước như vậy.

::: figure fig:mstr-extend-map {fig=f8-mstr-extend-map width=0.95}
Ánh xạ $f$ được cho trên tập nhỏ $A$, và các giá trị của nó nằm trong $N$. Ánh xạ $g$ xác định trên toàn bộ $M$. Nó trùng với $f$ trên $A$, và nó có thể đưa các điểm khác tới phần mới của $N^*$, ở ngoài $N$.
:::

::: proof
*Bước 1, các ký hiệu mới.* Lấy các hằng $c_b$ của $\mathcal{L}(N)$ với $b \in N$. Lấy thêm một hằng $d_m$ cho mỗi $m \in M \setminus A$. Với $m \in A$ ta không cần hằng mới, vì giá trị của $g$ đã biết: gọi $d_m$ là hằng $c_{f(m)}$.

*Bước 2, các câu.* Gọi $\Sigma$ là tập gồm mọi câu trong $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{N})$ và mọi câu $\varphi(d_m)$, trong đó $\varphi(x)$ là một $\mathcal{L}$-công thức, $m$ là một bộ trong $M$, và $\mathfrak{M} \models \varphi(m)$. Ở đây $d_m$ là bộ gồm các hằng ứng với các thành phần của $m$.

*Bước 3, một phần hữu hạn.* Một phần hữu hạn của $\Sigma$ chứa hữu hạn câu $\varphi(d_m)$. Gọi $a$ là một bộ gồm các phần tử của $A$ xuất hiện trong các câu ấy, và gọi $e = (e_1, \dots, e_k)$ là các phần tử khác nhau của $M \setminus A$ xuất hiện trong các câu ấy. Hội của các câu này có dạng $\psi(d_a, d_e)$ với một $\mathcal{L}$-công thức $\psi(x, y)$, và $\mathfrak{M} \models \psi(a, e)$.

*Bước 4, một mô hình của phần hữu hạn.* Ta có $\mathfrak{M} \models \exists y \, \psi(a, y)$. Ánh xạ $f$ là sơ cấp bộ phận, nên $\mathfrak{N} \models \exists y \, \psi(f(a), y)$. Chọn một bộ $b = (b_1, \dots, b_k)$ trong $N$ sao cho $\mathfrak{N} \models \psi(f(a), b)$. Trong $\mathfrak{N}_N$, cho hằng $d_{e_i}$ giá trị $b_i$, và cho mọi hằng mới khác giá trị bất kỳ. Cấu trúc này là một mô hình của $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{N})$ và của $\psi(d_a, d_e)$, nên nó là một mô hình của phần hữu hạn.

Theo tính compact (@thm:lsk-compactness), tập $\Sigma$ có một mô hình $\mathfrak{N}'$. Theo @prop:mstr-diagram, áp dụng cho $\mathfrak{N}$, ta có thể đổi tên các phần tử của $\mathfrak{N}'$ sao cho thu hẹp $\mathfrak{N}^*$ của nó về $\mathcal{L}$ là một mở rộng sơ cấp của $\mathfrak{N}$ và mỗi $c_b$ có giá trị $b$. Gọi $g(m)$ là giá trị của $d_m$ trong $\mathfrak{N}'$. Nếu $\mathfrak{M} \models \varphi(m)$, thì $\varphi(d_m) \in \Sigma$, nên $\mathfrak{N}^* \models \varphi(g(m))$. Nếu $\mathfrak{M} \models \neg \varphi(m)$, lập luận ấy với $\neg \varphi$ cho $\mathfrak{N}^* \models \neg \varphi(g(m))$. Vậy $g$ là một phép nhúng sơ cấp. Với $a \in A$, hằng $d_a$ là $c_{f(a)}$, và giá trị của nó là $f(a)$.
:::

Nói chung cấu trúc đích phải lớn lên. Ánh xạ đồng nhất trên $\mathbb{Q}$ là một ánh xạ sơ cấp bộ phận từ $(\mathbb{R}, <)$ tới $(\mathbb{Q}, <)$, vì $(\mathbb{Q}, <) \preccurlyeq (\mathbb{R}, <)$. Không đơn ánh nào đưa được toàn bộ $\mathbb{R}$ vào $\mathbb{Q}$, nên $\mathfrak{N}^*$ phải lớn hơn $\mathfrak{N} = (\mathbb{Q}, <)$. Chương 7 tìm những cấu trúc $\mathfrak{N}$ đủ phong phú để các ánh xạ như vậy mở rộng được mà không phải thay đổi cấu trúc đích.

::: corollary cor:mstr-common-extension (Mở rộng sơ cấp chung)
Hai $\mathcal{L}$-cấu trúc $\mathfrak{M}$ và $\mathfrak{N}$ tương đương sơ cấp khi và chỉ khi có một mở rộng sơ cấp $\mathfrak{N}^*$ của $\mathfrak{N}$ cùng với một phép nhúng sơ cấp của $\mathfrak{M}$ vào $\mathfrak{N}^*$. Nếu $\mathfrak{M} \equiv \mathfrak{N}$ và $\mathfrak{N}$ hữu hạn, thì $\mathfrak{M}$ và $\mathfrak{N}$ đẳng cấu với nhau.
:::

::: proof
Nếu $\mathfrak{M} \equiv \mathfrak{N}$, thì ánh xạ rỗng là sơ cấp bộ phận, và @thm:mstr-extend-map với $A = \emptyset$ cho $\mathfrak{N}^*$ và $g$. Ngược lại, nếu có $\mathfrak{N}^*$ và phép nhúng ấy, thì $\mathfrak{M} \equiv \mathfrak{N}^* \equiv \mathfrak{N}$. Bây giờ giả sử $\mathfrak{M} \equiv \mathfrak{N}$, và $\mathfrak{N}$ có đúng $n$ phần tử. Có một câu nói lên điều này (@prop:fol-at-least-n), và câu ấy cũng đúng trong $\mathfrak{N}^*$ và trong $\mathfrak{M}$. Vậy $N^* = N$, và $g$ là một đơn ánh giữa hai tập có $n$ phần tử. Do đó $g$ là một phép nhúng sơ cấp lên toàn bộ $\mathfrak{N}$, và đó là một đẳng cấu.
:::

::: lean cor:mstr-common-extension
:::

::: check chk:mstr-partial-maps
1. Ánh xạ với $0 \mapsto 0$ và $2 \mapsto 1$ có phải là một ánh xạ sơ cấp bộ phận từ $(2\mathbb{Z}, <)$ tới $(\mathbb{Z}, <)$ không?
2. Chứng minh của @thm:mstr-extend-map dùng ở chỗ nào việc $f$ giữ nguyên chân trị của các công thức có lượng từ?
3. Cho $\mathfrak{M}$ vô hạn và $\mathfrak{N}$ hữu hạn. Có thể có một ánh xạ sơ cấp bộ phận từ $\mathfrak{M}$ tới $\mathfrak{N}$ không?
:::
