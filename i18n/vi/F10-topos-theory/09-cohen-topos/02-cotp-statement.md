---
title: "Giả thuyết continuum bên trong một topos"
source: content/F10-topos-theory/09-cohen-topos/02-cotp-statement.md
source_hash: "412cf115"
translator: agent
reviewed_by: ""
---

Giả thuyết continuum nói rằng $2^{\aleph_0} = \aleph_1$ (@def:cof-ch). Một topos không có số thứ tự và không có bản số, nên ta phát biểu lại giả thuyết này chỉ bằng các ánh xạ. Trong $\mathsf{Set}$ nó nói rằng mỗi tập các số thực hoặc là đếm được, hoặc là lớn bằng tập tất cả các số thực. Ta viết cả hai trường hợp bằng các ánh xạ trong ngôn ngữ nội tại của Chương 6.

## Phát biểu

Cho $\mathcal{E}$ là một topos có một vật số tự nhiên $N$ (@def:etop-nno). Với một biến $R$ có kiểu $P(Y \times Z)$, ta viết $\mathrm{Sv}(R)$ cho công thức
$$ \forall y \colon Y \; \forall z, z' \colon Z \; \bigl( \langle y, z \rangle \in R \wedge \langle y, z' \rangle \in R \Rightarrow z = z' \bigr) . $$
Công thức này nói rằng $R$ là *đơn trị*, tức là $R$ là đồ thị của một ánh xạ bộ phận từ $Y$ vào $Z$.

::: definition def:cotp-ch (Giả thuyết continuum trong một topos) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một topos có một vật số tự nhiên $N$. Với một biến $X$ có kiểu $PPN$, cho $\mathrm{C}(X)$ và $\mathrm{D}(X)$ là các công thức
$$ \begin{aligned} \mathrm{C}(X) &: \ \exists R \colon P(N \times PN) \; \bigl( \mathrm{Sv}(R) \wedge \forall u \, ( u \in X \Leftrightarrow \exists n \; \langle n, u \rangle \in R ) \bigr) , \\ \mathrm{D}(X) &: \ \exists S \colon P((PN \times N) \times PN) \; \bigl( \mathrm{Sv}(S) \wedge \forall u \, \forall n \, ( u \in X \Rightarrow \exists v \; \langle \langle u, n \rangle, v \rangle \in S ) \\ &\qquad \wedge \forall v \, \exists u \, \exists n \, ( u \in X \wedge \langle \langle u, n \rangle, v \rangle \in S ) \bigr) . \end{aligned} $$
Ở đây $u, v$ có kiểu $PN$ và $n$ có kiểu $N$. **Giả thuyết continuum trong topos** là câu
$$ \mathsf{ICH} : \quad \forall X \colon PPN \; \bigl( \mathrm{C}(X) \vee \mathrm{D}(X) \bigr) . $$
Giả thuyết này *đúng* trong $\mathcal{E}$ nếu câu đó hằng đúng (@def:intl-interpretation).
:::

Công thức $\mathrm{C}(X)$ nói rằng $X$ là ảnh của một ánh xạ bộ phận từ $N$, nên $X$ là đếm được. Công thức $\mathrm{D}(X)$ nói rằng $S$ hạn chế thành một ánh xạ từ $X \times N$ lên $PN$. Trong $\mathsf{Set}$, thừa số $\mathbb{N}$ không làm thay đổi kích thước của một tập vô hạn $X$. Trong một topos, thừa số này làm cho $\mathrm{D}(X)$ yếu hơn. Vậy việc giả thuyết không đúng ở Mục 9.6 là một kết quả mạnh hơn, và Mục 9.7 dùng thừa số này để đạt tới mỗi $\beta$ với một số đếm được các giá trị của $n$. Câu này chỉ dùng các vật tập lũy thừa, các tích và $N$, nên mỗi topos có một vật số tự nhiên đều có thể hỏi câu đó.

## Phát biểu trong các tập hợp

Trong $\mathsf{Set}$, $\Omega = \{0, 1\}$, và nghĩa $[\![ \vec{x} . \phi ]\!]$ của một công thức là tập các bộ thỏa mãn $\phi$ theo nghĩa thông thường. Điều này được chứng minh bằng quy nạp theo $\phi$: các phép giao, các phép hợp, các phép kéo theo, các ảnh và các liên hợp phải $\forall_f$ trên các tập con của một tập là những phép thông thường. Vậy $\mathsf{ICH}$ đúng trong $\mathsf{Set}$ khi và chỉ khi mỗi $X \subseteq \mathcal{P}(\mathbb{N})$ có một trong hai tính chất sau:

1. có một hàm bộ phận từ $\mathbb{N}$ lên $X$;
2. có một hàm từ $X \times \mathbb{N}$ lên $\mathcal{P}(\mathbb{N})$.

Tính chất thứ nhất nói rằng $X$ là đếm được, tức là hữu hạn hoặc vô hạn đếm được. Với $X = \varnothing$, ta lấy hàm bộ phận rỗng.

::: proposition prop:cotp-ch-sets (Phát biểu trong các tập hợp) {lean="none: chương này không có liên kết với Lean"}
Với tiên đề chọn, $\mathsf{ICH}$ đúng trong $\mathsf{Set}$ khi và chỉ khi $2^{\aleph_0} = \aleph_1$.
:::

::: proof
Giả sử $2^{\aleph_0} = \aleph_1$, và cho $X \subseteq \mathcal{P}(\mathbb{N})$ là một tập không đếm được. Theo tiên đề chọn, $X$ có một bản số, và $\aleph_1$ là bản số nhỏ nhất lớn hơn $\aleph_0$. Vậy
$$ \aleph_1 \le \lvert X \rvert \le \lvert \mathcal{P}(\mathbb{N}) \rvert = 2^{\aleph_0} = \aleph_1 . $$
Theo @thm:crd-hessenberg, $\aleph_1 \le \lvert X \times \mathbb{N} \rvert \le \aleph_1 \cdot \aleph_1 = \aleph_1$. Vậy có một song ánh từ $X \times \mathbb{N}$ lên $\mathcal{P}(\mathbb{N})$, và tính chất thứ hai đúng.

Ngược lại, giả sử $\mathsf{ICH}$ đúng trong $\mathsf{Set}$. Theo định lý Cantor, $\lvert \mathcal{P}(\mathbb{N}) \rvert > \aleph_0$, nên $\lvert \mathcal{P}(\mathbb{N}) \rvert \ge \aleph_1$, và có một tập $X \subseteq \mathcal{P}(\mathbb{N})$ với $\lvert X \rvert = \aleph_1$. Tập $X$ này không đếm được, nên tính chất thứ hai cho một hàm $f$ từ $X \times \mathbb{N}$ lên $\mathcal{P}(\mathbb{N})$. Tiên đề chọn cho một hàm $t$ với $f t = 1$, và $t$ là đơn ánh. Vậy $2^{\aleph_0} \le \lvert X \times \mathbb{N} \rvert = \aleph_1$ theo @thm:crd-hessenberg, và $2^{\aleph_0} = \aleph_1$.
:::

## Những gì thay đổi trong một topos

Trong một topos khác $\mathsf{Set}$, có ba điều thay đổi. Thứ nhất, $PN$ là vật tập lũy thừa của topos, và nó có thể lớn hơn nhiều so với một bản sao của $\mathcal{P}(\mathbb{N})$. Mục 9.4 tìm ra các phần tử mới của $PN$ trong topos Cohen. Thứ hai, “hằng đúng” có nghĩa là giá trị chân lý của $\mathsf{ICH}$ là phần tử lớn nhất của $\operatorname{Sub}(1)$. Khi topos không phải là Boole, cả $\mathsf{ICH}$ lẫn phủ định của nó đều không nhất thiết hằng đúng. Thứ ba, chứng minh ở trên đã dùng tiên đề chọn và các bản số trong $\mathsf{Set}$. Bên trong một topos, thay vào đó ta tính toán bằng các mục của quan hệ cưỡng bức.

Định nghĩa cố định một dạng của giả thuyết. Trong $\mathsf{Set}$ với tiên đề chọn, nhiều dạng là tương đương, chẳng hạn “mỗi $X \subseteq \mathcal{P}(\mathbb{N})$ là đếm được hoặc có một song ánh với $\mathcal{P}(\mathbb{N})$”. Trong một topos các dạng này có thể khác nhau, và các kết quả của ta nói về dạng của @def:cotp-ch. Dạng này hợp với các công cụ của Mục 9.5, vốn chặn các ảnh của các ánh xạ bộ phận.

::: check chk:cotp-statement
Chỉ ra rằng trong $\mathsf{Set}$ công thức $\mathrm{C}(X)$ đúng với mỗi tập hữu hạn $X \subseteq \mathcal{P}(\mathbb{N})$, và rằng $\mathrm{D}(X)$ đúng với $X = \mathcal{P}(\mathbb{N})$ mà không cần giả thuyết continuum.
:::
