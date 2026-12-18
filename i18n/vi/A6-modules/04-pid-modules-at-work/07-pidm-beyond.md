---
title: Vượt ra ngoài miền iđêan chính
source: content/A6-modules/04-pid-modules-at-work/07-pidm-beyond.md
source_hash: "52078a67"
translator: agent
reviewed_by: ""
---

## Nơi định lý cấu trúc dừng lại

Định lý cấu trúc (@thm:snf-structure) có hai giả thiết: vành là một miền iđêan chính, và môđun là hữu hạn sinh. Mục này lần lượt bỏ từng giả thiết và chỉ ra một môđun không phải là tổng trực tiếp của các môđun cyclic. Mỗi ví dụ dựa trên cùng một ý: trong một miền nguyên, hai phần tử khác không luôn gặp nhau.

## Hai biến

Cho $k$ là một trường, $R = k[x, y]$ và $\mathfrak{m} = (x, y)$, iđêan gồm các đa thức có hệ số tự do bằng $0$. Nó là một môđun con hữu hạn sinh của môđun tự do $R$, và nó không có xoắn. Trên một miền iđêan chính, một môđun như vậy là tự do (@thm:snf-submodule-free). Trên $R$ thì không.

::: proposition prop:pidm-xy-not-free (Iđêan $(x, y)$)
Cho $R = k[x, y]$ và $\mathfrak{m} = (x, y)$.

1. Hai phần tử bất kỳ của $\mathfrak{m}$ đều phụ thuộc tuyến tính trên $R$, và $\mathfrak{m}$ không tự do.
2. $\mathfrak{m}$ không phân tích được: nếu $\mathfrak{m} = N_1 \oplus N_2$ thì $N_1 = 0$ hoặc $N_2 = 0$.
3. $\mathfrak{m}$ không phải là tổng trực tiếp của các môđun cyclic.
:::

::: proof
1. Với $a, b \in \mathfrak{m}$, ta có $b \cdot a - a \cdot b = 0$, và các hệ số $(b, -a)$ không đồng thời bằng $0$ trừ khi $a = b = 0$. Vậy một cơ sở của $\mathfrak{m}$ có nhiều nhất một phần tử. Cơ sở đó không rỗng, vì $\mathfrak{m} \neq 0$. Một cơ sở $\{c\}$ sẽ cho $\mathfrak{m} = Rc$. Khi đó $c$ chia hết $x$ và $y$, nên $c$ là một hằng số khác không, mà hằng số này không thuộc $\mathfrak{m}$. Vậy $\mathfrak{m}$ không tự do.

2. Cho $\mathfrak{m} = N_1 \oplus N_2$, và giả sử $a \in N_1$ và $b \in N_2$ đều khác không. Tích $ab$ bằng $b \cdot a \in N_1$ và cũng bằng $a \cdot b \in N_2$, nên $ab \in N_1 \cap N_2 = 0$. Nhưng $R$ là một miền nguyên, nên $ab \neq 0$. Vậy $N_1 = 0$ hoặc $N_2 = 0$.

3. Theo phần 2, một tổng trực tiếp các môđun cyclic bằng $\mathfrak{m}$ chỉ có một hạng tử khác không, nên $\mathfrak{m}$ sẽ là cyclic, $\mathfrak{m} = Rc$. Phần 1 đã chỉ ra rằng điều này không xảy ra.
:::

Chứng minh chỉ dùng việc $R$ là một miền nguyên và iđêan không phải là iđêan chính. Vậy mọi iđêan không chính của một miền nguyên đều không phân tích được và không tự do. Iđêan $I = (2, 1 + \sqrt{-5})$ của $\mathbb{Z}[\sqrt{-5}]$ là một ví dụ, và @thm:proj-ideal-not-free đã chỉ ra rằng nó xạ ảnh. Iđêan $\mathfrak{m}$ thậm chí không xạ ảnh (@exr:proj-not-projective-m).

::: figure fig:pidm-xy {fig=a6-pidm-xy width=0.8}
Các đơn thức $x^iy^j$ với $i, j \leq 4$, vẽ thành các điểm. Iđêan $(x, y)$ chứa tất cả chúng trừ $1$. Các bội của $x$ lấp đầy các cột $i \geq 1$, các bội của $y$ lấp đầy các hàng $j \geq 1$, và hai vùng chồng lên nhau ở các bội của $xy$. Phần chồng lên nhau này chính là quan hệ $y \cdot x - x \cdot y = 0$, và nó là lý do hai phần tử sinh không lập thành một cơ sở.
:::

## Các môđun không hữu hạn sinh

Trên $\mathbb{Z}$, giả thiết thứ hai có vai trò. Nhóm các số hữu tỉ không có xoắn, và nó không tự do (@prop:modh-q-not-free). Lập luận của phần 2 ở trên còn cho thấy nhiều hơn: nếu $\mathbb{Q} = N_1 \oplus N_2$ với $a = p/q \in N_1$ và $b = r/s \in N_2$ khác không, thì $qr \cdot a = pr = ps \cdot b$ là một phần tử khác không của $N_1 \cap N_2$. Vậy $\mathbb{Q}$ không phân tích được, và nó không cyclic, nên nó không phải là tổng trực tiếp của các nhóm cyclic.

Tích $\mathbb{Z}^{\mathbb{N}}$ của một họ đếm được các bản sao của $\mathbb{Z}$ là nhóm mọi dãy số nguyên, với phép cộng theo từng số hạng. Nó không có xoắn, và nó chứa tổng trực tiếp $\mathbb{Z}^{(\mathbb{N})}$ gồm các dãy chỉ có hữu hạn số hạng khác không, một nhóm tự do với cơ sở $e_0, e_1, e_2, \dots$ Bản thân tích thì không tự do. Ta phát biểu điều này mà không chứng minh.

::: theorem thm:pidm-baer-specker (Baer và Specker)
1. Nhóm $\mathbb{Z}^{\mathbb{N}}$ không phải là một nhóm abel tự do [@baer1937].
2. Mọi nhóm con đếm được của $\mathbb{Z}^{\mathbb{N}}$ đều tự do [@specker1950].
3. Mọi đồng cấu $\mathbb{Z}^{\mathbb{N}} \to \mathbb{Z}$ đều bằng không trên các dãy bắt đầu bằng $N$ số không, với một $N$ nào đó. Vậy $\operatorname{Hom}(\mathbb{Z}^{\mathbb{N}}, \mathbb{Z}) \cong \mathbb{Z}^{(\mathbb{N})}$, qua phép thu hẹp về các $e_n$ [@specker1950].
:::

Phần 2 cho thấy không phép thử đếm được nào nhìn thấy được sự thất bại trong phần 1: mọi mảnh đếm được của $\mathbb{Z}^{\mathbb{N}}$ đều tự do, nhưng toàn thể thì không. Phần 3 suy ra phần 1. Nếu $\mathbb{Z}^{\mathbb{N}}$ có một cơ sở $B$, thì $B$ sẽ không đếm được, vì $\mathbb{Z}^{\mathbb{N}}$ không đếm được, còn một nhóm abel tự do trên một tập đếm được thì đếm được. Theo @thm:modh-free-universal, các đồng cấu vào $\mathbb{Z}$ sẽ tương ứng với các ánh xạ $B \to \mathbb{Z}$, và có không đếm được các ánh xạ như vậy. Phần 3 nói rằng chỉ có đếm được các đồng cấu như vậy.

## Miền Dedekind

Nằm giữa các miền iđêan chính và $k[x, y]$ là vành các số nguyên của các trường số, như $\mathbb{Z}[\sqrt{-5}]$. Ở đó, các iđêan không nhất thiết là iđêan chính, nhưng mọi iđêan khác không đều xạ ảnh, và định lý Steinitz (@thm:proj-steinitz) mô tả các môđun xạ ảnh hữu hạn sinh: mỗi môđun khác không như vậy là $R^{n-1} \oplus J$ với một iđêan $J$, trong đó $n \geq 1$ là hạng của nó, và $J$ chỉ có ý nghĩa sai khác phép nhân với một phần tử khác không của trường các thương. Trên một vành như vậy, một môđun hữu hạn sinh không có xoắn là tổng trực tiếp của các iđêan, nên nó xạ ảnh [@steinitz1911]. Với một môđun hữu hạn sinh $M$ có môđun con xoắn $T$, thương $M/T$ không có xoắn, nên nó xạ ảnh, và dãy $0 \to T \to M \to M/T \to 0$ chẻ ra theo @thm:proj-equivalent. Vậy $M \cong T \oplus R^{n-1} \oplus J$ khi $M \neq T$, và định lý cấu trúc vẫn đúng với một thay đổi: phần tự do $R^n$ trở thành $R^{n-1} \oplus J$, và lớp của $J$ là một bất biến mới. A7 chứng minh các kết quả này cho mọi miền Dedekind.

::: check chk:pidm-beyond
1. Tìm $r, s \in k[x, y]$, không đồng thời bằng $0$, sao cho $r \cdot x^2 + s \cdot (xy + y^2) = 0$.
2. Iđêan $(2, x)$ của $\mathbb{Z}[x]$ có tự do không? Nó có phải là một môđun không phân tích được không?
3. Chứng minh rằng $\mathbb{Z}[\tfrac12] = \{ a/2^n : a \in \mathbb{Z}, \ n \geq 0 \}$ không phải là tổng trực tiếp của các nhóm cyclic.
:::
