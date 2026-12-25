---
title: Dãy khớp và biểu đồ
source: content/A6-modules/02-exact-sequences/01-exsq-diagrams.md
source_hash: "d4190ed3"
translator: agent
reviewed_by: ""
---

## Dãy khớp của các môđun

Cho $R$ là một vành, không nhất thiết giao hoán. Một dãy các đồng cấu của các $R$-môđun trái
$$ \cdots \to M_{i-1} \xrightarrow{\ f_{i-1}\ } M_i \xrightarrow{\ f_i\ } M_{i+1} \to \cdots $$
là khớp tại $M_i$ khi $\operatorname{im} f_{i-1} = \ker f_i$, và là một [[exact-sequence|dãy khớp]] khi nó khớp tại mọi số hạng ở bên trong. Đây là định nghĩa của A2 (@def:quo-exact-sequence) và của A4, Chương 8. Định nghĩa chỉ dùng hạt nhân và ảnh, nên nó giữ nguyên từng chữ trên mọi vành. Tính khớp tại $M_i$ gồm hai nửa: $f_i f_{i-1} = 0$ nói rằng ảnh nằm trong hạt nhân, còn nửa kia nói rằng mọi phần tử bị $f_i$ triệt tiêu đều đến từ $M_{i-1}$.

::: example ex:exsq-two (Phép nhân với hai)
Dãy $0 \to \mathbb{Z} \xrightarrow{\ 2\ } \mathbb{Z} \xrightarrow{\ \pi\ } \mathbb{Z}/2 \to 0$, với $\pi$ là phép rút gọn modulo $2$, là khớp. Tại $\mathbb{Z}$ thứ nhất: phép nhân với $2$ là đơn ánh. Tại $\mathbb{Z}$ thứ hai: ảnh của ánh xạ thứ nhất là $2\mathbb{Z}$, tức là các số chẵn, và đó chính là các số rút gọn về $0$. Tại $\mathbb{Z}/2$: $\pi$ là toàn ánh. @fig:exsq-sequence lần theo các phần tử.
:::

::: figure fig:exsq-sequence {fig=a6-exsq-sequence width=0.85}
Dãy $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ trên các số nguyên từ $-2$ đến $2$ và từ $-4$ đến $4$. Mỗi $n$ đi xuống $2n$, và mỗi $m$ đi đến $m$ modulo $2$. Các số chẵn được tô màu là ảnh của ánh xạ thứ nhất và là hạt nhân của ánh xạ thứ hai.
:::

## Hạt nhân và đối hạt nhân

Hạt nhân của $f: M \to N$ đo $f$ cách đơn ánh bao xa. Đối hạt nhân đo nó cách toàn ánh bao xa: $\operatorname{coker} f = N / \operatorname{im} f$. Cả hai đều là $R$-môđun trái, và dãy
$$ 0 \to \ker f \to M \xrightarrow{\ f\ } N \to \operatorname{coker} f \to 0 $$ {#eq:exsq-four-term}
là khớp, với phép nhúng ở bên trái và ánh xạ thương ở bên phải. Vậy $f$ là một đẳng cấu khi và chỉ khi hạt nhân và đối hạt nhân của nó đều bằng không.

Với một ánh xạ tuyến tính $A: V \to V$ của một không gian vectơ hữu hạn chiều, @eq:exsq-four-term trở thành $0 \to \ker A \to V \to V \to \operatorname{coker} A \to 0$. Ta cắt dãy này tại ảnh: $0 \to \ker A \to V \to \operatorname{im} A \to 0$ và $0 \to \operatorname{im} A \to V \to \operatorname{coker} A \to 0$ là các dãy khớp ngắn. Theo A2 (@cor:quo-alternating-sum), $\dim V = \dim \ker A + \dim \operatorname{im} A$ và $\dim V = \dim \operatorname{im} A + \dim \operatorname{coker} A$. Vậy $\dim \ker A = \dim \operatorname{coker} A$. Cách cắt đó dùng được cho mọi dãy khớp $0 \to V_1 \to \cdots \to V_n \to 0$ của các không gian hữu hạn chiều, và cho $\sum_i (-1)^i \dim V_i = 0$ (@exr:exsq-alternating).

## Biểu đồ giao hoán

Một biểu đồ các môđun có các môđun ở các đỉnh và các đồng cấu trên các mũi tên. Đi theo các mũi tên nối tiếp nhau ta được một đường đi, và mỗi đường đi cho một ánh xạ hợp.

::: definition def:exsq-commutative-diagram (Biểu đồ giao hoán)
Một biểu đồ gồm các môđun và các đồng cấu là một *biểu đồ giao hoán* khi hai đường đi bất kỳ có cùng điểm đầu và cùng điểm cuối đều cho cùng một ánh xạ hợp.
:::

::: lean def:exsq-commutative-diagram
:::

Với một hình vuông có $f: A \to B$, $g: C \to D$ ở cạnh trên và cạnh dưới, và $a: A \to C$, $b: B \to D$ ở hai cạnh bên, điều kiện là $bf = ga$. Một ánh xạ giữa các dãy khớp ngắn là một biểu đồ giao hoán
$$ \begin{array}{ccccccccc} 0 & \to & A & \xrightarrow{f} & B & \xrightarrow{g} & C & \to & 0 \\ & & \downarrow a & & \downarrow b & & \downarrow c & & \\ 0 & \to & A' & \xrightarrow{f'} & B' & \xrightarrow{g'} & C' & \to & 0 \end{array} $$ {#eq:exsq-ses-map}
với các hàng khớp. Nó nói rằng $bf = f'a$ và $cg = g'b$.

::: example ex:exsq-multiplication (Phép nhân với một phần tử của tâm)
Cho $z$ thuộc tâm của $R$ (A4, @def:rng-center). Với một môđun trái $M$, phép nhân với $z$ là một đồng cấu $\mu_z: M \to M$, vì $z(rm) = r(zm)$. Với mọi đồng cấu $f: M \to N$, ta có $f(zm) = zf(m)$, nên $f\mu_z = \mu_z f$. Vậy phép nhân với $z$ trên mỗi số hạng của một dãy khớp ngắn cho một ánh xạ giữa các dãy khớp ngắn. Với $R = \mathbb{Z}$ và dãy $0 \to \mathbb{Z} \xrightarrow{m} \mathbb{Z} \to \mathbb{Z}/m \to 0$, phép nhân với $n$ cho biểu đồ của @sec:exsq-snake. Trên $M_2(k)$, phép nhân với một ma trận không phải ma trận vô hướng không là một đồng cấu của các cột, vì nó không giao hoán với mọi phần tử của $M_2(k)$.
:::

## Biểu đồ trong một phạm trù {#sec:exsq-diagrams-link link=F6}

F6 định nghĩa [[commutative-diagram|biểu đồ giao hoán]] trong một phạm trù bất kỳ (@def:cat-commutative-diagram), với các vật ở các đỉnh và các cấu xạ trên các mũi tên. Các $R$-môđun trái cùng các đồng cấu giữa chúng tạo thành một phạm trù, và @def:exsq-commutative-diagram là trường hợp của phạm trù này. Phần còn lại của chương chỉ cần định nghĩa ở trên.

::: check chk:exsq-diagrams
1. Dãy $0 \to \mathbb{Z}/2 \xrightarrow{f} \mathbb{Z}/4 \xrightarrow{g} \mathbb{Z}/4$, với $f(x) = 2x$ và $g(x) = 2x$, có khớp không?
2. Tìm hạt nhân và đối hạt nhân của phép nhân với $6$ trên $\mathbb{Z}/9$.
3. Một hình vuông có $f = g = 2$ trên $\mathbb{Z}$ và $a = 3$. Ánh xạ $b: \mathbb{Z} \to \mathbb{Z}$ nào làm nó giao hoán?
:::
